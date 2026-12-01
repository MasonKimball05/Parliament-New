"""
Removing a write-in never deletes votes (12-01-26).

    python manage.py test src.tests.slating.test_write_in_removal
"""
from django.urls import reverse

from src.models import SlateCandidate, SlatingPaperBallots, SlatingPeriod, SlatingRound, SlatingVote
from src.tests.slating.test_saturday_fixes import _Fix
from src.view.slating.slate_builder import SlateError, delete_write_in


class WriteInRemovalTests(_Fix):

    def set(self, **fields):
        SlatingPeriod.objects.filter(pk=self.period.pk).update(**fields)

    def cast(self, attempt=1):
        return SlatingVote.objects.create(
            period=self.period, slate_candidate=self.c_vp, position=self.vp, voting_attempt=attempt,
            vote_choice='approve', vote_hash=f'wr-{attempt}')

    def refused(self, code):
        with self.assertRaises(SlateError) as e:
            delete_write_in(self.fresh(), self.c_vp.id)
        self.assertEqual((e.exception.code, e.exception.status), (code, 409))
        self.assertTrue(SlateCandidate.objects.filter(pk=self.c_vp.pk).exists())

    def test_votes_survive_while_paused(self):
        self.set(status='deliberation')
        self.cast()
        self.refused('has_votes')
        self.assertEqual(SlatingVote.objects.count(), 1)

    def test_votes_from_an_earlier_round_count(self):
        self.set(status='deliberation', current_voting_attempt=2)
        self.cast(attempt=1)
        self.refused('has_votes')

    def test_paper_ballots_count(self):
        self.set(status='deliberation')
        SlatingPaperBallots.objects.create(
            period=self.period, voting_attempt=1, slate_candidate=self.c_vp, ballots=1, approve=1)
        self.refused('has_votes')

    def test_not_after_voting(self):
        for status in ('voting_closed', 'results_published', 'archived'):
            self.set(status=status)
            self.refused('not_allowed')

    def test_not_while_the_full_slate_is_being_voted_on(self):
        self.set(vote_type='slate')
        self.refused('round_open')

    def test_position_rounds_only_hold_the_positions_on_the_ballot(self):
        self.set(vote_type='individual')
        SlatingRound.objects.create(period=self.period, attempt=1, vote_type='individual',
                                    ballot={'positions': [self.vp.id]})
        self.refused('round_open')
        SlatingRound.objects.update(ballot={'positions': [self.pres.id]})
        delete_write_in(self.fresh(), self.c_vp.id)
        self.assertFalse(SlateCandidate.objects.filter(pk=self.c_vp.pk).exists())

    def test_a_stale_period_is_rechecked_under_the_lock(self):
        self.set(status='deliberation')
        stale = self.fresh()
        self.set(status='results_published')
        with self.assertRaises(SlateError) as e:
            delete_write_in(stale, self.c_vp.id)
        self.assertEqual(e.exception.code, 'not_allowed')

    def test_removed_when_nobody_has_voted(self):
        self.set(status='deliberation')
        delete_write_in(self.fresh(), self.c_vp.id)
        self.assertFalse(SlateCandidate.objects.filter(pk=self.c_vp.pk).exists())

    def test_web_and_app_say_why(self):
        self.set(status='deliberation')
        self.cast()
        self.as_manager()
        r = self.client.post(reverse('slating_remove_write_in', args=[self.period.id]),
                             {'candidate_id': self.c_vp.id}, follow=True)
        self.assertContains(r, 'votes have been cast on them')
        r = self.api(self.manager, 'post', f'slating/periods/{self.period.id}/slate/write-ins/remove/',
                     {'candidate_id': self.c_vp.id})
        self.assertEqual((r.status_code, r.json()['error']), (409, 'has_votes'))
        self.assertEqual(SlatingVote.objects.count(), 1)
