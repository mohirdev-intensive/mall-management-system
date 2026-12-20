"""PRD F15: simple analytics. One row per thing a visitor did; the report counts rows per day.

No personal data is stored (docs/ARCHITECTURE.md): no IP address, no Telegram id, no user agent, no cookie id.
So the report can say "120 card views today" but never "who" or "how many different people".
"""
from django.db import models
from django.utils import timezone


class Event(models.Model):
    class Type(models.TextChoices):
        SEARCH = "search", "Qidiruv"
        STORE_VIEW = "store_view", "Kartochka ko'rish"
        PROMO_VIEW = "promo_view", "Aksiyalar sahifasi"
        MAP_OPEN = "map_open", "Xarita ochildi"
        CALL = "call", "Qo'ng'iroq bosildi"
        TELEGRAM = "telegram", "Telegram bosildi"
        SHARE = "share", "Ulashish bosildi"

    class Source(models.TextChoices):
        SITE = "site", "Sayt"   # a browser or the Mini App: a page request cannot tell them apart
        BOT = "bot", "Bot"      # a message in the Telegram chat

    type = models.CharField("Tur", max_length=16, choices=Type.choices)
    # SET_NULL: deleting a store keeps the day's totals right; the row just loses its store
    store = models.ForeignKey("stores.Store", verbose_name="Do'kon", null=True, blank=True,
                              on_delete=models.SET_NULL, related_name="+")
    query = models.CharField("Qidiruv so'zi", max_length=60, blank=True)  # normalized, searches only
    # Searches only: how many stores the visitor got (0 = nothing found). Not shown in the report yet; kept for
    # the TZ's "share of successful searches" and a future "words with no result" list.
    results = models.PositiveSmallIntegerField("Natijalar soni", null=True, blank=True)
    source = models.CharField("Manba", max_length=8, choices=Source.choices, default=Source.SITE)
    lang = models.CharField("Til", max_length=2, default="uz")
    created_at = models.DateTimeField("Vaqt", default=timezone.now)

    class Meta:
        verbose_name = "Statistika"
        verbose_name_plural = "Statistika"
        indexes = [models.Index(fields=["created_at", "type"])]  # every report query filters by date first

    def __str__(self):
        return f"{self.get_type_display()} · {self.created_at:%Y-%m-%d %H:%M}"
