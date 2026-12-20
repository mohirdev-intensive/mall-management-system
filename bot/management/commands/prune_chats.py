from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from bot.models import BotChat


class Command(BaseCommand):
    help = "Delete chat languages chosen more than BotChat.KEEP_DAYS ago (F17). build.sh runs it on every deploy."

    def handle(self, *args, **options):
        limit = timezone.now() - timedelta(days=BotChat.KEEP_DAYS)
        deleted, _ = BotChat.objects.filter(updated_at__lt=limit).delete()
        self.stdout.write(f"prune_chats: {deleted} chats older than {BotChat.KEEP_DAYS} days deleted")
