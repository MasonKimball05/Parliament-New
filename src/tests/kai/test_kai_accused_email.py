"""
Naming a case's accused never touches that member's account.

`update_accused` used to save the posted `accused_email` onto the member it
named. That address is the member's login and password-reset email, so anyone
who could edit a case could move any account's recovery address.

    python manage.py test src.tests.kai.test_kai_accused_email
"""
from django.core import mail
from django.urls import reverse

from src.models import KaiReport, ParliamentUser
from src.tests.mobile.sess_helpers import make_user
from src.tests.mobile.test_kai_review_batch6 import _Base


class NamingTheAccusedLeavesTheAccountAloneTests(_Base):

    def setUp(self):
        super().setUp()
        self.target = make_user('kr-target', email='target@example.com')
        self.editor = make_user('kr-editor', email='editor@example.com')
        self.grant(self.editor, can_view_report_list=True, can_view_report_details=True,
                   can_view_accused_identity=True, can_edit_open_cases=True)
        self.report = self.case()

    def email_of(self, user):
        return ParliamentUser.objects.get(pk=user.pk).email

    def on_web(self, who, **fields):
        return self.web(who).post(reverse('manage_kai_report', args=[self.report.id]),
                                  {'action': 'update_accused', **fields})

    def in_app(self, who, **fields):
        return self.post(who, f'kai/review/{self.report.id}/', {'action': 'update_accused', **fields})

    def test_a_posted_email_is_ignored_on_the_web(self):
        for who in (self.editor, self.chair):
            with self.subTest(who=who.pk):
                self.assertEqual(self.on_web(who, accused_id=self.target.pk,
                                             accused_email='elsewhere@example.net').status_code, 302)
                self.assertEqual(self.email_of(self.target), 'target@example.com')
        self.assertEqual(KaiReport.objects.get().targeted_to_id, self.target.pk)

    def test_a_posted_email_is_ignored_in_the_app(self):
        for who in (self.editor, self.chair):
            with self.subTest(who=who.pk):
                r = self.in_app(who, accused_id=self.target.pk, accused_email='elsewhere@example.net')
                self.assertEqual(r.status_code, 200, r.content)
                self.assertEqual(self.email_of(self.target), 'target@example.com')
        self.assertEqual(KaiReport.objects.get().targeted_to_id, self.target.pk)

    def test_not_for_the_current_accused_either(self):
        self.on_web(self.chair, accused_id=self.accused.pk, accused_email='elsewhere@example.net')
        self.in_app(self.chair, accused_id=self.accused.pk, accused_email='elsewhere@example.net')
        self.assertEqual(self.email_of(self.accused), 'accused@example.com')

    def test_a_member_with_no_email_stays_without_one(self):
        blank = make_user('kr-blank', email=None)
        self.on_web(self.chair, accused_id=blank.pk, accused_email='elsewhere@example.net')
        self.in_app(self.chair, accused_id=blank.pk, accused_email='elsewhere@example.net')
        self.assertFalse(self.email_of(blank))

    def test_only_the_email_is_ignored(self):
        self.on_web(self.chair, accused_id=self.target.pk)
        self.assertEqual(KaiReport.objects.get().targeted_to_id, self.target.pk)
        self.in_app(self.chair, accused_id='')
        self.assertIsNone(KaiReport.objects.get().targeted_to_id)

    def test_the_notice_goes_to_the_address_on_file(self):
        self.on_web(self.chair, accused_id=self.target.pk, accused_email='elsewhere@example.net')
        mail.outbox.clear()
        self.post(self.chair, f'kai/review/{self.report.id}/',
                  {'action': 'notify_accused', 'accused_notification_message': 'You were reported.'})
        self.assertEqual([m.to for m in mail.outbox], [['target@example.com']])

    def test_the_page_has_no_email_field_to_post(self):
        page = self.web(self.chair).get(reverse('manage_kai_report', args=[self.report.id])).content.decode()
        self.assertIn('id="accusedSelect"', page)
        self.assertIn('accused@example.com', page)
        self.assertNotIn('name="accused_email"', page)
