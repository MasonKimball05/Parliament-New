"""
Empty the committees of roles that have a new officer, or undo one.

    python manage.py committee_reset --role VPR --role VPE            # shows what would change
    python manage.py committee_reset --role VPR --role VPE --apply
    python manage.py committee_reset --undo 1234                      # the audit-log id --apply printed

The officer transition does this by itself (src/committee_reset.py). This is
for a transition that ran before it did, or a handover done another way.
Anyone the new officer has already added is removed too, so look first.
"""
from django.core.management.base import BaseCommand, CommandError

from src.committee_reset import people, planned, reset_committees, undo
from src.models import ActivityLog, ParliamentUser, Role


class Command(BaseCommand):
    help = 'Empty the committees of the given roles (shows what would change unless --apply), or --undo one.'

    def add_arguments(self, parser):
        parser.add_argument('--role', action='append', default=[], metavar='CODE', help="a role's code; repeatable")
        parser.add_argument('--apply', action='store_true', help='make the change')
        parser.add_argument('--undo', type=int, metavar='LOG_ID', help='put back who a reset removed')

    def handle(self, *args, **o):
        if o['undo'] is not None:
            log = ActivityLog.objects.filter(pk=o['undo']).first()
            if log is None:
                raise CommandError(f'There is no audit-log entry {o["undo"]}.')
            try:
                committee, n = undo(log)
            except ValueError as e:
                raise CommandError(str(e))
            self.stdout.write(f'{committee.name}: {n} put back.')
            return
        if not o['role']:
            raise CommandError('Give at least one --role CODE (or --undo LOG_ID).')
        roles = list(Role.objects.filter(code__in=o['role']))
        missing = sorted(set(o['role']) - {r.code for r in roles})
        if missing:
            raise CommandError('No role with code: ' + ', '.join(missing))
        ids = [r.pk for r in roles]
        plan = planned(ids)
        if not plan:
            self.stdout.write('Nothing to remove.')
            return
        for committee, gone in plan:
            names = ParliamentUser.objects.filter(pk__in=set().union(*gone.values())).order_by('name')
            self.stdout.write(f'{committee.name}: {people(gone)} to remove')
            for name in names.values_list('name', flat=True):
                self.stdout.write(f'  {name}')
        if not o['apply']:
            self.stdout.write('Nothing was changed. Add --apply to do it.')
            return
        for row in reset_committees(ids, reason='committee_reset command'):
            self.stdout.write(f'{row["committee"]}: {row["people"]} removed. Undo: committee_reset --undo {row["log_id"]}')
