"""
The officer transition empties the committees of roles that changed hands
(src/committee_reset.py), and only those.

    python manage.py test src.tests.slating.test_transition_committee_reset
"""
from io import StringIO

from django.core.management import call_command
from django.core.management.base import CommandError
from django.urls import reverse

from src.committee_reset import reset_committees, undo
from src.models import ActivityLog, Committee, RecruitmentMemberPermission, Role
from src.tests.mobile.test_slating_transition import _TransitionBase
from src.tests.slating.test_slating_review_fixes import member
from src.view.slating.transition import execute_transition, planned_role_changes


class _Base(_TransitionBase):

    def setUp(self):
        super().setUp()
        self.brother, self.chair, self.adviser = member('cr-brother'), member('cr-chair'), member('cr-adviser')
        self.committee = self.make('Sim Committee', self.role)

    def make(self, name, role, **kw):
        c = Committee.objects.create(name=name, code=name.replace(' ', '')[:20].upper(), role=role, **kw)
        c.members.add(self.brother, self.chair, self.holder)
        c.chairs.add(self.chair)
        c.voting_members.add(self.brother)
        c.advisors.add(self.adviser)
        return c

    def sizes(self, c):
        return tuple(getattr(c, n).count() for n in ('members', 'chairs', 'voting_members', 'advisors'))

    def run_it(self, who=None):
        return execute_transition(self.fresh(), self.picks(who), self.admin)


class TransitionTests(_Base):

    def test_a_new_officer_gets_an_empty_committee(self):
        out = self.run_it()
        self.assertEqual(self.sizes(self.committee), (0, 0, 0, 1))
        self.assertEqual([(c['committee'], c['people']) for c in out['committees']], [('Sim Committee', 3)])

    def test_the_new_officer_keeps_their_own_place(self):
        self.committee.members.add(self.newbie)
        self.committee.voting_members.add(self.newbie)
        self.run_it()
        self.assertEqual(list(self.committee.members.all()), [self.newbie])
        self.assertEqual(list(self.committee.voting_members.all()), [self.newbie])

    def test_a_reelected_officer_keeps_their_committee(self):
        out = self.run_it(self.holder)
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))
        self.assertEqual(out['committees'], [])

    def test_filling_a_vacant_role_counts_as_new(self):
        self.holder.roles.remove(self.role)
        self.run_it()
        self.assertEqual(self.sizes(self.committee), (0, 0, 0, 1))

    def test_other_committees_are_left_alone(self):
        other = self.make('Other', Role.objects.create(name='Other role', code='OTH'))
        none = self.make('No role', None)
        kinds = [self.make('Ad hoc', self.role, is_ad_hoc=True), self.make('Archived', self.role, is_archived=True),
                 self.make('Exec', self.role, is_exec_board=True)]
        self.run_it()
        for c in (other, none, *kinds):
            self.assertEqual(self.sizes(c), (3, 1, 1, 1), c.name)

    def test_the_slating_committee_is_left_alone(self):
        slating = self.make('Slating copy', self.role, is_slating_committee=True)
        self.run_it()
        self.assertEqual(self.sizes(slating), (3, 1, 1, 1))

    def test_recruitment_switches_go_with_the_person(self):
        for who in (self.brother, self.newbie):
            RecruitmentMemberPermission.objects.create(committee=self.committee, user=who, can_view_private=True)
        self.committee.members.add(self.newbie)
        self.run_it()
        self.assertEqual(list(RecruitmentMemberPermission.objects.values_list('user_id', flat=True)), [self.newbie.pk])

    def test_editing_a_members_roles_does_not_empty_anything(self):
        self.holder.roles.remove(self.role)
        self.newbie.roles.add(self.role)
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))

    def test_a_failed_reset_rolls_the_whole_transition_back(self):
        from unittest import mock

        from src.view.slating.transition import run_transition_once
        with mock.patch('src.committee_reset.leaving', side_effect=RuntimeError('boom')):
            with self.assertRaises(RuntimeError):
                run_transition_once(self.period.pk, self.picks(), self.admin)
        self.assertFalse(self.fresh().officer_transition_completed)
        self.assertTrue(self.holder.roles.filter(pk=self.role.pk).exists())
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))


class PreviewTests(_Base):

    def test_the_plan_says_who_leaves_and_changes_nothing(self):
        plan = planned_role_changes(self.fresh(), self.picks())
        self.assertEqual(plan[0]['committees'], [('Sim Committee', 3)])
        self.assertEqual(planned_role_changes(self.fresh(), self.picks(self.holder))[0]['committees'], [])
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))

    def test_app_preview_and_run(self):
        body = {'action': 'preview', 'assignments': self.picks()}
        r = self.call('post', self.path, body, user=self.admin)
        self.assertEqual(r.json()['changes'][0]['committees'], [{'name': 'Sim Committee', 'leaving': 3}])
        r = self.call('post', self.path, {**body, 'action': 'confirm'}, user=self.admin)
        self.assertEqual(r.json()['committees'][0]['people'], 3)
        self.assertEqual(self.sizes(self.committee), (0, 0, 0, 1))

    def test_the_page_names_the_committee(self):
        self.client.force_login(self.admin)
        r = self.client.get(reverse('slating_transition', kwargs={'period_id': self.period.id}))
        self.assertContains(r, 'Cleared for a new officer: Sim Committee')


class UndoTests(_Base):

    def reset(self):
        self.run_it()
        return ActivityLog.objects.get(metadata__action='committee_reset')

    def test_everyone_goes_back(self):
        log = self.reset()
        self.assertEqual(log.user, self.admin)
        self.assertNotIn(self.brother.name, log.description)
        committee, n = undo(log)
        self.assertEqual((committee, n, self.sizes(committee)), (self.committee, 3, (3, 1, 1, 1)))

    def test_people_added_since_stay_and_departed_ones_dont_return(self):
        log = self.reset()
        self.committee.members.add(self.newbie)
        type(self.brother).objects.filter(pk=self.brother.pk).update(member_status='Inactive')
        undo(log)
        self.assertEqual(set(self.committee.members.all()), {self.newbie, self.chair, self.holder})

    def test_only_a_reset_can_be_undone(self):
        log = ActivityLog.log_activity(action_type='other', user=self.admin, description='x', metadata={'action': 'y'})
        with self.assertRaises(ValueError):
            undo(log)


class CommandTests(_Base):

    def command(self, *args):
        out = StringIO()
        call_command('committee_reset', *args, stdout=out)
        return out.getvalue()

    def test_shows_then_applies_then_undoes(self):
        self.holder.roles.remove(self.role)
        self.newbie.roles.add(self.role)
        text = self.command('--role', 'SIMP')
        self.assertIn('Sim Committee: 3 to remove', text)
        self.assertIn('Nothing was changed', text)
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))
        self.command('--role', 'SIMP', '--apply')
        self.assertEqual(self.sizes(self.committee), (0, 0, 0, 1))
        self.assertIn('Nothing to remove', self.command('--role', 'SIMP', '--apply'))
        log = ActivityLog.objects.get(metadata__action='committee_reset')
        self.assertIn('3 put back', self.command('--undo', str(log.pk)))
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))

    def test_bad_input_changes_nothing(self):
        for args in ([], ['--role', 'NOPE', '--apply'], ['--role', 'SIMP', '--role', 'NOPE', '--apply'], ['--undo', '999999']):
            with self.subTest(args=args), self.assertRaises(CommandError):
                self.command(*args)
        self.assertEqual(self.sizes(self.committee), (3, 1, 1, 1))

    def test_nothing_twice(self):
        self.assertEqual(len(reset_committees([self.role.pk])), 1)
        self.assertEqual(reset_committees([self.role.pk]), [])
