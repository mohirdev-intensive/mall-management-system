from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from analytics.models import Event

KEEP_DAYS = 90   # developer, 2026-12-20 (docs/decisions.md): enough to compare a month with the one before


class Command(BaseCommand):
    help = "Delete analytics events older than --days (default 90). build.sh runs it on every deploy."

    def add_arguments(self, parser):
        parser.add_argument("--days", type=int, default=KEEP_DAYS)

    def handle(self, *args, days, **options):
        if days < 1:
            self.stderr.write("--days must be at least 1")
            return
        deleted, _ = Event.objects.filter(created_at__lt=timezone.now() - timedelta(days=days)).delete()
        self.stdout.write(f"prune_events: {deleted} events older than {days} days deleted")
