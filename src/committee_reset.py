"""
New officers start with an empty committee.

When the officer transition hands a role to someone new, the committees that
role runs lose their members, chairs and voting members, so the incoming
officer picks their own. Whoever holds the role now, and the committee's
advisors, stay. The Executive Board (kept in step with the roles by
src/signals.py), the Slating Committee, and ad-hoc or archived committees are
left alone.

Only the officer transition does this by itself. Editing a member's roles, or
Role Transitions (a mid-semester replacement), doesn't. `committee_reset`, the
management command, does it by hand and undoes one.
"""
from django.db import transaction

LISTS = ('members', 'chairs', 'voting_members')


def committees_of(role_ids):
    """The committees a change of these roles empties."""
    from src.models import Committee
    return (Committee.objects.filter(role_id__in=list(role_ids), is_exec_board=False, is_slating_committee=False,
                                     is_ad_hoc=False, is_archived=False).order_by('name'))


def leaving(committee, staying_ids):
    """{list: [user ids]} who would come off ``committee``."""
    stay = set(staying_ids)
    return {name: sorted(pk for pk in getattr(committee, name).values_list('pk', flat=True) if pk not in stay)
            for name in LISTS}


def _holders(role_id):
    from src.models import ParliamentUser
    return list(ParliamentUser.objects.filter(roles=role_id).values_list('pk', flat=True))


def people(gone):
    """How many different people a ``leaving`` result names."""
    return len(set().union(*gone.values()))


def planned(role_ids):
    """[(committee, {list: ids})] for the roles' current holders; nothing is changed."""
    out = [(c, leaving(c, _holders(c.role_id))) for c in committees_of(role_ids)]
    return [(c, gone) for c, gone in out if people(gone)]


def reset_committees(role_ids, performed_by=None, reason=''):
    """
    Empty the roles' committees (after the roles have moved). Each committee
    emptied gets one audit-log row holding everyone who was on it, by id,
    which is what ``undo`` puts back. Returns
    ``[{committee_id, committee, people, log_id}]``.
    """
    from src.models import ActivityLog, RecruitmentMemberPermission
    done = []
    with transaction.atomic():
        for committee, gone in planned(role_ids):
            for name, ids in gone.items():
                getattr(committee, name).remove(*ids)
            out = set().union(*gone.values())
            # Kai's and Education's switches are cleared when the role moves
            # (src/signals.py). Recruitment's apply whether or not the person is
            # still on the committee, so they go with them.
            RecruitmentMemberPermission.objects.filter(committee=committee, user_id__in=out).delete()
            log = ActivityLog.log_activity(
                action_type='other', user=performed_by,
                description=f'{committee.name}: {len(out)} removed for the new officer'
                            + (f' ({reason})' if reason else ''),
                object_type='Committee', object_id=committee.pk, object_repr=committee.name,
                metadata={'action': 'committee_reset', 'committee_id': committee.pk, 'removed': gone})
            done.append({'committee_id': committee.pk, 'committee': committee.name, 'people': len(out),
                         'log_id': getattr(log, 'pk', None)})
    return done


def undo(log):
    """
    Put back who a reset took off, leaving anyone added since. Members who have
    been deleted or are no longer active are skipped. Returns (committee, how many).
    """
    from src.models import Committee, ParliamentUser
    data = log.metadata or {}
    if data.get('action') != 'committee_reset':
        raise ValueError('That log entry is not a committee reset.')
    committee = Committee.objects.get(pk=data['committee_id'])
    back = set()
    with transaction.atomic():
        for name in LISTS:
            ids = list(ParliamentUser.objects.filter(pk__in=data['removed'].get(name, []), member_status='Active')
                       .values_list('pk', flat=True))
            getattr(committee, name).add(*ids)
            back.update(ids)
    return committee, len(back)
