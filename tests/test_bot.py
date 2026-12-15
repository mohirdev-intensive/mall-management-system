import io
import json
from unittest import mock

from django.core.management import CommandError, call_command
from django.test import SimpleTestCase, override_settings

SECRET = "test-secret-123"
URL = "/bot/webhook/"


def update(text, chat_type="private"):
    return {"update_id": 1, "message": {"message_id": 5, "text": text, "chat": {"id": 42, "type": chat_type}}}


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET, SITE_URL="https://goodbuy.example")
class WebhookSecurityTests(SimpleTestCase):
    """Only Telegram knows the secret; everyone else gets 403 and the bot does nothing."""

    def post(self, body, secret=None):
        headers = {"X-Telegram-Bot-Api-Secret-Token": secret} if secret is not None else {}
        return self.client.post(URL, data=json.dumps(body), content_type="application/json", headers=headers)

    def test_missing_secret_is_forbidden(self):
        self.assertEqual(self.post(update("/start")).status_code, 403)

    def test_wrong_secret_is_forbidden(self):
        self.assertEqual(self.post(update("/start"), secret="guess").status_code, 403)

    @override_settings(TELEGRAM_WEBHOOK_SECRET="")
    def test_no_secret_configured_fails_closed(self):
        self.assertEqual(self.post(update("/start"), secret="").status_code, 403)

    def test_get_is_not_allowed(self):
        self.assertEqual(self.client.get(URL).status_code, 405)

    def test_broken_json_still_gets_200(self):
        """A non-2XX answer makes Telegram resend the same update again and again."""
        response = self.client.post(URL, data="not json", content_type="application/json",
                                    headers={"X-Telegram-Bot-Api-Secret-Token": SECRET})
        self.assertEqual(response.status_code, 200)


@override_settings(TELEGRAM_WEBHOOK_SECRET=SECRET, SITE_URL="https://goodbuy.example")
class WebhookReplyTests(SimpleTestCase):
    def post(self, body):
        return self.client.post(URL, data=json.dumps(body), content_type="application/json",
                                headers={"X-Telegram-Bot-Api-Secret-Token": SECRET})

    def test_start_replies_with_open_app_button(self):
        data = self.post(update("/start")).json()
        self.assertEqual(data["method"], "sendMessage")
        self.assertEqual(data["chat_id"], 42)
        self.assertIn("GoodBuy", data["text"])
        button = data["reply_markup"]["inline_keyboard"][0][0]
        self.assertEqual(button["web_app"]["url"], "https://goodbuy.example/")

    def test_start_with_bot_name_and_payload(self):
        data = self.post(update("/start@GoodBuyBot promo")).json()
        self.assertIn("Assalomu alaykum", data["text"])

    def test_other_text_gets_fallback_with_button(self):
        data = self.post(update("salom")).json()
        self.assertIn("faqat ilovani", data["text"])
        self.assertIn("web_app", data["reply_markup"]["inline_keyboard"][0][0])

    def test_group_messages_are_ignored(self):
        response = self.post(update("/start", chat_type="group"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"")

    def test_update_without_message_is_ignored(self):
        response = self.post({"update_id": 2, "edited_message": {}})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"")


@override_settings(TELEGRAM_BOT_TOKEN="123:abc", TELEGRAM_WEBHOOK_SECRET=SECRET, SITE_URL="https://goodbuy.example")
class SetupBotCommandTests(SimpleTestCase):
    """setup_bot must register the webhook WITH the secret, or the 403 check would block Telegram itself."""

    @mock.patch("bot.management.commands.setup_bot.call")
    def test_sets_webhook_with_secret_and_menu_button(self, call):
        call.return_value = {"url": "https://goodbuy.example/bot/webhook/", "pending_update_count": 0}
        call_command("setup_bot", stdout=io.StringIO())
        methods = [c.args[0] for c in call.call_args_list]
        self.assertEqual(methods, ["setWebhook", "setMyCommands", "setChatMenuButton", "getWebhookInfo"])
        webhook_kwargs = call.call_args_list[0].kwargs
        self.assertEqual(webhook_kwargs["url"], "https://goodbuy.example/bot/webhook/")
        self.assertEqual(webhook_kwargs["secret_token"], SECRET)

    @override_settings(SITE_URL="http://localhost:8000")
    def test_refuses_plain_http(self):
        with self.assertRaises(CommandError):
            call_command("setup_bot")

    @override_settings(SITE_URL="http://localhost:8000")
    @mock.patch("bot.management.commands.setup_bot.call")
    def test_url_option_points_telegram_at_the_deployed_site(self, call):
        """Render free has no shell, so setup_bot runs on the laptop with --url."""
        call.return_value = {"url": "x", "pending_update_count": 0}
        call_command("setup_bot", "--url", "https://goodbuy.onrender.com/", stdout=io.StringIO())
        self.assertEqual(call.call_args_list[0].kwargs["url"], "https://goodbuy.onrender.com/bot/webhook/")
        self.assertEqual(call.call_args_list[2].kwargs["menu_button"]["web_app"]["url"], "https://goodbuy.onrender.com/")

    @override_settings(TELEGRAM_WEBHOOK_SECRET="abc+def/ghi=")
    @mock.patch("bot.management.commands.setup_bot.call")
    def test_rejects_secret_telegram_would_refuse(self, call):
        """A base64 value (+ / =) is not a valid secret_token; fail before touching Telegram."""
        with self.assertRaises(CommandError):
            call_command("setup_bot")
        call.assert_not_called()


class TelegramClientTests(SimpleTestCase):
    """A network error must never show the bot token (requests puts it in the URL of its error text)."""

    @override_settings(TELEGRAM_BOT_TOKEN="123:SECRET-TOKEN")
    @mock.patch("bot.telegram.requests.post")
    def test_network_error_hides_token(self, post):
        import requests
        from bot.telegram import TelegramError, call
        post.side_effect = requests.ConnectTimeout("https://api.telegram.org/bot123:SECRET-TOKEN/getMe timed out")
        with self.assertRaises(TelegramError) as ctx:
            call("getMe")
        self.assertNotIn("SECRET-TOKEN", str(ctx.exception))
        self.assertTrue(ctx.exception.__suppress_context__)  # the original error is not printed in a traceback
        self.assertIsNone(ctx.exception.__cause__)

    @override_settings(TELEGRAM_BOT_TOKEN="123:SECRET-TOKEN")
    @mock.patch("bot.telegram.requests.post")
    def test_setup_bot_reports_network_error_without_traceback(self, post):
        import requests
        post.side_effect = requests.ConnectTimeout("https://api.telegram.org/bot123:SECRET-TOKEN/x timed out")
        with self.assertRaises(CommandError) as ctx:
            call_command("setup_bot", "--info")
        self.assertNotIn("SECRET-TOKEN", str(ctx.exception))
