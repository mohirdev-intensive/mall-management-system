"""Mall-wide information.

DEMO DATA: GoodBuy is a made-up mall (docs/decisions.md, demo data). Stage 1b/3 moves
this to the database so the admin can edit it.
"""
from datetime import time

MALL = {
    "name": "GoodBuy",
    "address": "Toshkent sh., Demo ko'chasi, 1",
    "opens_at": time(10, 0),
    "closes_at": time(22, 0),
    "phone": "+998 71 000 00 00",
    "floors": 2,
    "stores": 14,
}
