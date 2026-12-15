"""Small client for the few Bot API calls we make ourselves (not as webhook replies)."""
import requests
from django.conf import settings

API = "https://api.telegram.org/bot{token}/{method}"


class TelegramError(RuntimeError):
    pass


def call(method: str, **params):
    if not settings.TELEGRAM_BOT_TOKEN:
        raise TelegramError("TELEGRAM_BOT_TOKEN is not set (see .env.example)")
    url = API.format(token=settings.TELEGRAM_BOT_TOKEN, method=method)
    try:
        response = requests.post(url, json=params, timeout=10)
        data = response.json()
    except (requests.RequestException, ValueError) as exc:
        # requests puts the full URL (with the token) into its error text, so neither the text
        # nor the original exception may reach the console or a log: `from None` drops the chain.
        raise TelegramError(f"{method} failed: {type(exc).__name__} (network problem, try again)") from None
    if not data.get("ok"):
        # never include the token in the message: the URL is not printed
        raise TelegramError(f"{method} failed: {data.get('description', response.status_code)}")
    return data.get("result")
