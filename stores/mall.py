"""Mall-wide information.

DEMO DATA: GoodBuy is a made-up mall (docs/decisions.md, demo data). Stage 1b/3 moves
this to the database so the admin can edit it.
"""
from datetime import time

from goodbuy.i18n import pick

MALL = {
    "name": "GoodBuy",
    "address": "Toshkent sh., Demo ko'chasi, 1",
    "address_ru": "г. Ташкент, ул. Демо, 1",
    "opens_at": time(10, 0),
    "closes_at": time(22, 0),
    "phone": "+998 71 000 00 00",
    "bot": "GoodBuyMallBot",  # Telegram bot username, for the footer link
    "admin_telegram": "eshmurod0va",  # username without @ for rent questions (F18); empty = the button is hidden
    "floors": 2,
    "stores": 14,
}


def mall_info():
    """MALL with "address" in the active language (F9)."""
    return {**MALL, "address": pick(MALL["address"], MALL["address_ru"])}
