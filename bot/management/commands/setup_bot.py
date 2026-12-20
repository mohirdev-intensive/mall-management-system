import re

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from bot.telegram import TelegramError, call


class Command(BaseCommand):
    help = "Point the Telegram bot at this site: webhook with secret, /start command, menu button."

    def add_arguments(self, parser):
        parser.add_argument("--info", action="store_true", help="only show getWebhookInfo")
        parser.add_argument("--url", help="public https address of the deployed site, e.g. https://goodbuy.onrender.com "
                                          "(default: SITE_URL). Lets you run this on your laptop: Render free has no shell.")

    def handle(self, *args, **options):
        try:
            if not options["info"]:
                site = (options["url"] or settings.SITE_URL).rstrip("/")
                if not site.startswith("https://"):
                    raise CommandError("The site address must be https (Telegram requires HTTPS); use --url")
                secret = settings.TELEGRAM_WEBHOOK_SECRET
                if not re.fullmatch(r"[A-Za-z0-9_-]{1,256}", secret):
                    raise CommandError("TELEGRAM_WEBHOOK_SECRET must be 1-256 chars of A-Z a-z 0-9 _ - "
                                       "and equal to the value on Render")
                call("setWebhook", url=site + "/bot/webhook/",
                     secret_token=secret,
                     allowed_updates=["message"], drop_pending_updates=True)
                call("setMyCommands", commands=[{"command": "start", "description": "GoodBuy ni ochish"},
                                                {"command": "menu", "description": "Menyuni ko'rsatish"},
                                                {"command": "privacy", "description": "Maxfiylik siyosati"},
                                                {"command": "delete", "description": "Ma'lumotimni o'chirish"}])
                call("setChatMenuButton", menu_button={
                    "type": "web_app", "text": "GoodBuy",
                    "web_app": {"url": site + "/"}})
                self.stdout.write(self.style.SUCCESS("Webhook, commands and menu button set"))
            info = call("getWebhookInfo")
        except TelegramError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(f"url: {info.get('url') or '-'}")
        self.stdout.write(f"pending_update_count: {info.get('pending_update_count')}")
        if info.get("last_error_message"):
            self.stdout.write(self.style.WARNING(f"last error: {info['last_error_message']}"))
