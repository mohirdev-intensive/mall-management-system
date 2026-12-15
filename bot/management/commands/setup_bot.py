from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from bot.replies import OPEN_BUTTON_TEXT
from bot.telegram import TelegramError, call


class Command(BaseCommand):
    help = "Point the Telegram bot at this site: webhook with secret, /start command, menu button."

    def add_arguments(self, parser):
        parser.add_argument("--info", action="store_true", help="only show getWebhookInfo")

    def handle(self, *args, **options):
        try:
            if not options["info"]:
                if not settings.SITE_URL.startswith("https://"):
                    raise CommandError("SITE_URL must be the public https address (Telegram requires HTTPS)")
                if not settings.TELEGRAM_WEBHOOK_SECRET:
                    raise CommandError("TELEGRAM_WEBHOOK_SECRET is not set")
                call("setWebhook", url=settings.SITE_URL + "/bot/webhook/",
                     secret_token=settings.TELEGRAM_WEBHOOK_SECRET,
                     allowed_updates=["message"], drop_pending_updates=True)
                call("setMyCommands", commands=[{"command": "start", "description": "GoodBuy ni ochish"}])
                call("setChatMenuButton", menu_button={
                    "type": "web_app", "text": "GoodBuy",
                    "web_app": {"url": settings.SITE_URL + "/"}})
                self.stdout.write(self.style.SUCCESS(f"Webhook, /start and menu button set ({OPEN_BUTTON_TEXT})"))
            info = call("getWebhookInfo")
        except TelegramError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(f"url: {info.get('url') or '-'}")
        self.stdout.write(f"pending_update_count: {info.get('pending_update_count')}")
        if info.get("last_error_message"):
            self.stdout.write(self.style.WARNING(f"last error: {info['last_error_message']}"))
