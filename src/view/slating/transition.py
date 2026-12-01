"""
Officer Transition View

Allows admin to trigger the officer transition after election results are published.
This transfers roles from outgoing officers to newly elected officers.
Supports both auto-fill from slate results and manual entry/overrides.
Can be executed immediately or scheduled for a future date.
"""

import logging
from collections import defaultdict

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.db.models import F
from django.http import HttpResponseForbidden
from django.utils import timezone
from django.utils.dateparse import parse_datetime
from django.utils.timezone import localtime

from src.models import (
    SlatingPeriod, Slate, ParliamentUser, Role,
    SlatingPosition, SlatingActivity
)
from src.committee_reset import committees_of, leaving, people, reset_committees
from src.decorators import admin_required
from src.models.users import member_defer

logger = logging.getLogger(__name__)


class TransitionError(Exception):
    """A transition request that can't go ahead: ``code`` for the app, the message for people."""

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def _when(dt):
    return localtime(dt).strftime("%B %d, %Y at %I:%M %p %Z")


def transition_refusal(user, period):
    """
    Why ``user`` can't open ``period``'s officer transition, as ``(code,
    message)``, or None. Site admins only, once results are published, and
    only once (shared by the web page and the app, 11-10-26).
    """
    if not user.is_admin:
        return 'forbidden', 'Only site admins can run the officer transition.'
    if period.status != 'results_published':
        return 'not_published', 'Officer transition can only be performed after results are published.'
    if period.officer_transition_completed:
        return 'done', f'Officer transition was already completed on {_when(period.officer_transition_completed_at)}.'
    return None


def transition_rows(period, auto_assignments):
    """
    One row per active position for the transition form: its role, who the
    election chose (``auto_assigned``), who's pre-selected (a scheduled
    transition's pick, else the election's), and who holds the role now.
    11-10-26: a fixed number of queries; it ran two per position.
    """
    positions = list(period.positions.filter(is_active=True).select_related('role').order_by('display_order'))
    pending = period.officer_transition_data or {}
    pending_members = {m.pk: m for m in ParliamentUser.objects.filter(pk__in=list(pending.values()))}
    holders = defaultdict(list)
    role_ids = [p.role_id for p in positions if p.role_id]
    if role_ids:
        for u in (ParliamentUser.objects.filter(roles__id__in=role_ids)
                  .annotate(held_role=F('roles__id')).order_by('name')):
            holders[u.held_role].append(u)
    rows = []
    for position in positions:
        auto = auto_assignments.get(position.id)
        selected = pending_members.get(pending.get(str(position.id))) or auto
        current = holders.get(position.role_id, []) if position.role_id else []
        rows.append({
            'position': position,
            'role': position.role,
            'auto_assigned': auto,
            'selected_member': selected,
            'current_holders': current,
            'current_holder': current[0] if current else None,
            'enabled': selected is not None,
        })
    return rows


def parse_assignments(period, picks, allowed_ids):
    """
    ``{position id: member user id}`` for the positions being filled, from
    ``picks`` (the same keyed by position id, as text; blank means skip).
    Every member must be one the form offered. Raises TransitionError.
    """
    data, unknown = {}, []
    for position in period.positions.filter(is_active=True).order_by('display_order'):
        member_id = str(picks.get(str(position.id)) or '').strip()
        if not member_id:
            continue
        # 11-05-26: a member's id is their user id (ParliamentUser's key, not
        # always a number: int() was a 500), and must be one offered.
        if member_id not in allowed_ids:
            unknown.append(position.title)
            continue
        data[str(position.id)] = member_id
    if unknown:
        raise TransitionError('unknown_member', 'Choose a member for ' + ', '.join(unknown) + '.')
    if not data:
        raise TransitionError('nothing_selected', 'No positions selected for transition.')
    return data


def schedule_or_run(period, user, transition_data, effective_at=None):
    """
    Schedule the transition for ``effective_at`` if that's in the future,
    else run it now. Returns ``{'outcome': 'scheduled', 'at': datetime}`` or
    ``{'outcome': 'done', 'added': [...], 'removed': [...], 'errors': [...]}``.
    Runs at most once: the period row is locked and re-checked first.
    """
    if effective_at is not None and effective_at > timezone.now():
        period.officer_transition_at = effective_at
        period.officer_transition_data = transition_data
        period.save(update_fields=['officer_transition_at', 'officer_transition_data'])
        SlatingActivity.objects.create(
            period=period, user=user, action='transition_scheduled',
            details=f'Officer transition scheduled for {_when(effective_at)}',
            metadata={'transition_data': transition_data})
        return {'outcome': 'scheduled', 'at': effective_at}
    results = run_transition_once(period.pk, transition_data, user)
    if results is None:
        raise TransitionError('done', 'The officer transition has already been completed.')
    return {'outcome': 'done', **results}


def run_transition_once(period_id, transition_data, performed_by=None):
    """
    ``execute_transition`` under a row lock on the period, skipped (None)
    if it's already completed: the page, the app and the scheduled job can't
    run the same transition twice (11-10-26).
    """
    with transaction.atomic():
        period = SlatingPeriod.objects.select_for_update().get(pk=period_id)
        if period.officer_transition_completed:
            return None
        return execute_transition(period, transition_data, performed_by)


def cancel_scheduled_transition(period, user):
    """Drop a scheduled transition (logged)."""
    period.officer_transition_at = None
    period.officer_transition_data = {}
    period.save(update_fields=['officer_transition_at', 'officer_transition_data'])
    SlatingActivity.objects.create(period=period, user=user, action='transition_cancelled',
                                   details='Scheduled officer transition was cancelled')


@login_required
@admin_required
def transition_officers(request, period_id):
    """
    Transition officer roles based on election results.
    This view shows a preview with editable assignments and requires confirmation.
    Supports immediate execution or scheduling for a future date.
    """
    period = get_object_or_404(SlatingPeriod, id=period_id)

    refusal = transition_refusal(request.user, period)
    if refusal:
        code, message = refusal
        (messages.info if code == 'done' else messages.error)(request, message)
        return redirect('slating_results', period_id=period.id)

    # Build the auto-filled assignments from slate
    auto_assignments = build_auto_assignments(period)

    # 11-05-26: who may take a role — active, initiated members (no pledges,
    # alumni or advisors), plus whoever the election chose (a pledge may run).
    all_members = transition_members(auto_assignments)
    allowed_ids = {m.pk for m in all_members}

    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'confirm':
            # Get the effective date
            effective_date_str = request.POST.get('effective_date')
            effective_time_str = request.POST.get('effective_time', '00:00')
            # 11-20-26: editing a scheduled transition prefills the date, and a
            # hidden input still posts. "Execute immediately" means now.
            if request.POST.get('timing') == 'immediate':
                effective_date_str = ''

            picks = {}
            for position in period.positions.filter(is_active=True):
                if request.POST.get(f'enable_{position.id}') == 'on':
                    picks[str(position.id)] = request.POST.get(f'member_{position.id}') or ''
            try:
                transition_data = parse_assignments(period, picks, allowed_ids)
            except TransitionError as e:
                messages.error(request, str(e))
                return redirect('slating_transition', period_id=period.id)

            # 11-05-26: confirm first — a page listing every role change (who
            # gains it, who loses it), with the same values posted again.
            if request.POST.get('reviewed') != '1':
                return render(request, 'slating/transition_review.html', {
                    'period': period,
                    'changes': planned_role_changes(period, transition_data),
                    'posted': [(k, v) for k in request.POST if k not in ('csrfmiddlewaretoken', 'reviewed')
                               for v in request.POST.getlist(k)],
                    'when': effective_date_str and f'{effective_date_str} {effective_time_str or "00:00"}',
                })

            effective_datetime = None
            if effective_date_str:
                # 11-05-26: the form's date and time are local; parse_datetime
                # gives a naive datetime, and comparing it with now() raised a
                # TypeError that was swallowed into "execute now" — so a
                # transition scheduled for next week ran at once. An
                # unreadable date is now an error, not an immediate transition.
                try:
                    effective_datetime = parse_datetime(f"{effective_date_str}T{effective_time_str or '00:00'}")
                except ValueError:
                    effective_datetime = None
                if effective_datetime is None:
                    messages.error(request, 'Enter a valid date and time for the transition.')
                    return redirect('slating_transition', period_id=period.id)
                if timezone.is_naive(effective_datetime):
                    effective_datetime = timezone.make_aware(effective_datetime, timezone.get_current_timezone())

            try:
                outcome = schedule_or_run(period, request.user, transition_data, effective_datetime)
            except TransitionError as e:
                messages.info(request, str(e))
                return redirect('slating_results', period_id=period.id)

            if outcome['outcome'] == 'scheduled':
                messages.success(request, f'Officer transition scheduled for {_when(outcome["at"])}.')
                return redirect('slating_results', period_id=period.id)

            for error in outcome['errors']:
                messages.error(request, error)
            added_count = len(outcome.get('added', []))
            removed_count = len(outcome.get('removed', []))
            if added_count > 0 or removed_count > 0:
                messages.success(
                    request,
                    f'Officer transition complete: {added_count} roles added, {removed_count} removed.'
                )
            if outcome.get('committees'):
                messages.info(request, 'Cleared for their new officers: ' + ', '.join(
                    f'{c["committee"].strip()} ({c["people"]})' for c in outcome['committees']) + '.')
            return redirect('slating_results', period_id=period.id)

        elif action == 'cancel_scheduled':
            cancel_scheduled_transition(period, request.user)
            messages.info(request, 'Scheduled transition cancelled.')
            # 11-20-26: Role Transitions lists scheduled transitions with a Cancel.
            if request.POST.get('return_to') == 'role_transitions':
                return redirect('role_transitions')
            return redirect('slating_transition', period_id=period.id)

    # GET: Build the transition form data
    transition_data = transition_rows(period, auto_assignments)
    committees_by_role = defaultdict(list)
    for c in committees_of({row['role'].pk for row in transition_data if row['role']}):
        committees_by_role[c.role_id].append(c.name.strip())
    for row in transition_data:
        row['committees'] = committees_by_role[row['role'].pk] if row['role'] else []

    context = {
        'period': period,
        'transition_data': transition_data,
        'all_members': all_members,
        'has_auto_assignments': any(d['auto_assigned'] for d in transition_data),
        'has_scheduled': period.officer_transition_at is not None,
        'scheduled_date': period.officer_transition_at,
        # 11-20-26: the form opens on the saved schedule, so re-saving an edit
        # keeps it scheduled (it defaulted to "Execute immediately").
        'scheduled_local': localtime(period.officer_transition_at) if period.officer_transition_at else None,
    }

    return render(request, 'slating/transition_confirm.html', context)


def transition_members(auto_assignments=None):
    """The members the transition's pickers offer: active, initiated members, plus the election's winners."""
    from src.constants import MemberType
    members = {m.pk: m for m in ParliamentUser.objects.filter(
        member_status='Active', member_type__in=MemberType.CAN_VOTE)}
    for m in (auto_assignments or {}).values():
        if m is not None:
            members.setdefault(m.pk, m)
    return sorted(members.values(), key=lambda m: (m.name or '').lower())


def planned_role_changes(period, transition_data):
    """
    [{position, role, new, removed: [names], already, committees: [(name, people
    leaving)]}] — what executing ``transition_data`` would do.
    """
    positions = {str(p.id): p for p in period.positions.filter(is_active=True).select_related('role')}
    out = []
    for pid, member_id in transition_data.items():
        position = positions.get(pid)
        new = ParliamentUser.objects.filter(pk=member_id).first()
        if position is None or new is None:
            continue
        removed = []
        if position.role_id:
            removed = list(ParliamentUser.objects.filter(roles=position.role).exclude(pk=new.pk)
                           .values_list('name', flat=True))
        already = bool(position.role_id and new.roles.filter(pk=position.role_id).exists())
        committees = []
        if position.role_id and (removed or not already):
            counts = [(c.name, people(leaving(c, [new.pk]))) for c in committees_of([position.role_id])]
            committees = [(name, n) for name, n in counts if n]
        out.append({'position': position, 'role': position.role, 'new': new, 'removed': removed,
                    'already': already, 'committees': committees})
    return out


def build_auto_assignments(period):
    """
    Build a dict of position_id -> member from the election's winners.

    10-29-26: read from src/slating_rounds.py — who won each position however
    it was decided (the slate, a pass/fail ballot, a run-off, floor nominations,
    or the chapter's own decision). It used to walk every candidate on a passed
    slate, so a run-off candidate overwrote the primary, and a write-in (who
    has no application) crashed it.
    """
    from src.slating_rounds import winners
    assignments = winners(period)
    if not assignments:
        # A slate passed before 10-29-26, when passing it didn't mark its nominees.
        passed_slate = period.slates.filter(passed=True).first()
        if passed_slate:
            for c in passed_slate.candidates.filter(is_runoff=False).select_related(
                    'application__applicant', 'write_in_member').defer(
                    *member_defer('application__applicant', 'write_in_member')):
                assignments[c.position_id] = c.application.applicant if c.application_id else c.write_in_member
    return assignments


def execute_transition(period, transition_data, performed_by=None):
    """
    Execute the officer transition with the given data.
    transition_data is a dict of position_id (str) -> member_id (int)
    Returns dict with 'added', 'removed', 'errors' lists.
    """
    results = {
        'added': [],
        'removed': [],
        'errors': [],
        'committees': [],
    }
    changed_roles = set()

    positions = {str(p.id): p for p in period.positions.filter(is_active=True).select_related('role')}

    for position_id_str, member_id in transition_data.items():
        position = positions.get(position_id_str)
        if not position:
            results['errors'].append(f'Position ID {position_id_str} not found')
            continue

        try:
            new_officer = ParliamentUser.objects.get(pk=member_id)
        except ParliamentUser.DoesNotExist:
            results['errors'].append(f'Member ID {member_id} not found for {position.title}')
            continue

        role = position.role
        if not role:
            results['errors'].append(f'Position "{position.title}" has no linked role')
            continue

        # Remove role from current holders (except new officer)
        current_holders = ParliamentUser.objects.filter(roles=role).exclude(pk=new_officer.pk)
        for holder in current_holders:
            holder.roles.remove(role)
            changed_roles.add(role.pk)
            results['removed'].append({
                'user': holder.name,
                'user_id': holder.user_id,
                'role': role.name,
                'position': position.title,
            })

        # Add role to new officer (if they don't already have it)
        if not new_officer.roles.filter(pk=role.pk).exists():
            new_officer.roles.add(role)
            changed_roles.add(role.pk)
            results['added'].append({
                'user': new_officer.name,
                'user_id': new_officer.user_id,
                'role': role.name,
                'position': position.title,
            })

    # A role that changed hands: its committees start empty for the new officer.
    # Re-elected officers keep theirs.
    results['committees'] = reset_committees(changed_roles, performed_by, reason=period.name)

    # Mark transition as completed
    period.officer_transition_completed = True
    period.officer_transition_completed_at = timezone.now()
    period.officer_transition_data = transition_data
    period.save(update_fields=['officer_transition_completed', 'officer_transition_completed_at', 'officer_transition_data'])

    # Log the transition
    SlatingActivity.objects.create(
        period=period,
        user=performed_by,
        action='officers_transitioned',
        details=f'Added {len(results["added"])} roles, removed {len(results["removed"])} roles',
        metadata=results,
        ip_address=None
    )

    return results


def check_and_execute_scheduled_transitions():
    """
    Run every scheduled transition that's due. Called each minute by the
    Celery beat task ``tasks.execute_scheduled_slating_transitions``
    (11-10-26; before that only the ``execute_scheduled_transitions``
    command ran them, and only where a cron entry had been set up for it).
    Returns how many ran.
    """
    now = timezone.now()
    pending_ids = list(SlatingPeriod.objects.filter(
        officer_transition_at__lte=now,
        officer_transition_completed=False,
        officer_transition_data__isnull=False
    ).exclude(officer_transition_data={}).values_list('pk', flat=True))

    ran = 0
    for period_id in pending_ids:
        try:
            period = SlatingPeriod.objects.get(pk=period_id)
            results = run_transition_once(period_id, period.officer_transition_data)
            if results is not None:
                ran += 1
                logger.info("Executed scheduled transition for %s: %d added, %d removed",
                            period.name, len(results['added']), len(results['removed']))
        except Exception:
            logger.exception("Error executing scheduled transition for period id=%s", period_id)
    return ran
