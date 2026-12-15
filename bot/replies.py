"""What the bot says. Kept apart from the view so it is easy to test and to translate later (F9)."""
from django.conf import settings

OPEN_BUTTON_TEXT = "🛍 GoodBuy ni ochish"

WELCOME = (
    "Assalomu alaykum! 👋 <b>GoodBuy</b> — kerakli do'konni tez toping.\n\n"
    "Pastdagi tugma bilan ilovani oching."
)
FALLBACK = "Hozircha men faqat ilovani ochib bera olaman. Pastdagi tugmani bosing 👇"


def open_app_keyboard():
    return {"inline_keyboard": [[{"text": OPEN_BUTTON_TEXT, "web_app": {"url": settings.SITE_URL + "/"}}]]}


def reply_to(update: dict):
    """Return the Bot API call (as a dict) to send back for this update, or None.

    Only private text messages are answered in Stage 1a.
    """
    message = update.get("message") or {}
    chat = message.get("chat") or {}
    text = (message.get("text") or "").strip()
    if not text or chat.get("type") != "private":
        return None
    return {
        "method": "sendMessage",
        "chat_id": chat["id"],
        "text": WELCOME if text.split()[0].split("@")[0] == "/start" else FALLBACK,
        "parse_mode": "HTML",
        "reply_markup": open_app_keyboard(),
    }
