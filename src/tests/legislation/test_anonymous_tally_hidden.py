"""
12-02-26: an anonymous chapter vote's per-choice counts stay hidden until
voting closes, everywhere they're shown.

Officers see who hasn't voted yet (the vote page's turnout panel and the
app's manage list). With a live per-choice count beside that list, the author
could pair each name that leaves it with the choice that went up. So while an
anonymous vote is open, the vote page, its tally poll, the app's manage list,
the Legislation Tracker (web and app) and the app's history feed carry the
number of ballots cast and nothing per choice. Ordinary votes are unchanged,
and the counts appear as soon as an anonymous vote closes.

    python manage.py test src.tests.legislation.test_anonymous_tally_hidden
"""
from django.urls import reverse
from django.utils import timezone

from src import chapter_votes
from src.models import Vote
from src.tests.mobile.sess_helpers import make_user
from src.tests.mobile.test_legislation_batch6 import _Base


class AnonymousTallyTests(_Base):

    def setUp(self):
        super().setUp()
        self.anon = self.bill('Secret', anonymous_vote=True)
        self.open = self.bill('Open')
        for i, choice in enumerate(['yes', 'yes', 'no']):
            voter = make_user(f'anon-v{i}')
            Vote.objects.create(legislation=self.anon, user=voter, vote_choice=choice)
            Vote.objects.create(legislation=self.open, user=voter, vote_choice=choice)

    def close(self, leg):
        leg.voting_closed = True
        leg.voting_ended_at = timezone.now()
        leg.status = 'passed'
        leg.passed = True
        leg.save()

    # ── the shared rule ──

    def test_owner_tally_is_the_ballot_count_while_open(self):
        self.assertEqual(chapter_votes.owner_tally(self.anon), {'total': 3, 'hidden': True})
        self.assertEqual(chapter_votes.owner_tally(self.open),
                         {'yes': 2, 'no': 1, 'abstain': 0, 'total': 3})

    def test_owner_tally_counts_once_closed(self):
        self.close(self.anon)
        self.assertEqual(chapter_votes.owner_tally(self.anon),
                         {'yes': 2, 'no': 1, 'abstain': 0, 'total': 3})

    def test_plurality_is_hidden_too(self):
        leg = self.bill('Pick one', anonymous_vote=True, vote_mode='plurality',
                        plurality_options=['A', 'B'])
        Vote.objects.create(legislation=leg, user=self.member, vote_choice='A')
        self.assertEqual(chapter_votes.owner_tally(leg), {'total': 1, 'hidden': True})

    # ── the vote page ──

    def test_vote_page_shows_the_ballot_count_only(self):
        self.web.force_login(self.chair)
        r = self.web.get(reverse('vote'))
        self.assertEqual(r.context['vote_data'][self.anon.id], {'total': 3, 'hidden': True})
        self.assertEqual(r.context['vote_data'][self.open.id]['yes'], 2)
        self.assertContains(r, 'The counts for each choice appear when voting closes.', count=1)

    def test_tally_poll_sends_the_ballot_count_only(self):
        self.web.force_login(self.chair)
        tallies = self.web.get(reverse('vote_tally')).json()['tallies']
        self.assertEqual(tallies[str(self.anon.id)], {'total': 3, 'hidden': True, 'closed': False})
        self.assertEqual(tallies[str(self.open.id)]['yes'], 2)

    # ── the app's manage list ──

    def test_app_manage_list_hides_the_choices(self):
        bills = {b['id']: b for b in self.get('votes/manage/').json()['bills']}
        anon = bills[self.anon.id]
        self.assertIsNone(anon['tally'])
        self.assertTrue(anon['tally_hidden'])
        self.assertEqual(anon['total_votes'], 3)
        self.assertFalse(bills[self.open.id]['tally_hidden'])
        self.assertEqual({r['option']: r['count'] for r in bills[self.open.id]['tally']},
                         {'yes': 2, 'no': 1, 'abstain': 0})

    # ── the Legislation Tracker ──

    def tracker_rows(self):
        self.web.force_login(self.member)
        r = self.web.get(reverse('passed_legislation'), {'status': 'active'})
        self.assertEqual(r.status_code, 200)
        return r, {row['legislation'].id: row for row in r.context['passed_legislation']}

    def test_tracker_hides_an_open_anonymous_vote(self):
        r, rows = self.tracker_rows()
        anon = rows[self.anon.id]
        self.assertTrue(anon['counts_hidden'])
        self.assertEqual((anon['yes'], anon['no'], anon['abstain'], anon['yes_pct']), (0, 0, 0, 0))
        self.assertEqual(anon['vote_breakdown'], {'yes': 0, 'no': 0, 'abstain': 0})
        self.assertEqual(anon['ballots_cast'], 3)
        self.assertContains(r, '3 ballots cast so far.')
        self.assertFalse(rows[self.open.id]['counts_hidden'])
        self.assertEqual(rows[self.open.id]['yes'], 2)

    def test_tracker_hides_plurality_winner(self):
        leg = self.bill('Pick one', anonymous_vote=True, vote_mode='plurality',
                        plurality_options=['A', 'B'])
        Vote.objects.create(legislation=leg, user=self.member, vote_choice='B')
        _, rows = self.tracker_rows()
        self.assertEqual(rows[leg.id]['vote_breakdown'], {'A': 0, 'B': 0})
        self.assertIsNone(rows[leg.id]['winner'])

    def test_app_tracker_hides_an_open_anonymous_vote(self):
        bills = {b['id']: b for b in
                 self.get('legislation/passed/?status=active', user=self.member).json()['bills']}
        self.assertTrue(bills[self.anon.id]['counts_hidden'])
        self.assertEqual(bills[self.anon.id]['tally']['yes'], 0)
        self.assertEqual(bills[self.open.id]['tally']['yes'], 2)

    def test_tracker_counts_once_closed(self):
        self.close(self.anon)
        self.web.force_login(self.member)
        r = self.web.get(reverse('passed_legislation'), {'status': 'passed'})
        row = next(x for x in r.context['passed_legislation'] if x['legislation'].id == self.anon.id)
        self.assertFalse(row['counts_hidden'])
        self.assertEqual((row['yes'], row['no']), (2, 1))

    # ── the app's history feed (the author's own bills) ──

    def test_app_history_hides_an_open_anonymous_vote(self):
        bills = {b['id']: b for b in self.get('legislation/history/').json()['bills']}
        anon = bills[self.anon.id]
        self.assertTrue(anon['counts_hidden'])
        self.assertEqual((anon['tally']['yes'], anon['tally']['no'], anon['tally']['total']), (0, 0, 3))
        self.assertEqual(bills[self.open.id]['tally']['yes'], 2)
