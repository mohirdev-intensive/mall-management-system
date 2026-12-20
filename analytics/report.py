"""PRD F15 report: per-day totals and the top search words, counted in Tashkent time (settings.TIME_ZONE)."""
from datetime import datetime, time, timedelta

from django.db.models import Count
from django.db.models.functions import TruncDate
from django.utils import timezone

from .models import Event

PERIODS = (7, 30, 90)
TOP = 10
# Report columns in this order; "Aloqa" (PRD F15 "contact clicks") is the call and Telegram columns together
COLUMNS = [Event.Type.SEARCH, Event.Type.STORE_VIEW, Event.Type.PROMO_VIEW, Event.Type.MAP_OPEN,
           Event.Type.CALL, Event.Type.TELEGRAM, Event.Type.SHARE]


def period_start(days, today=None):
    """Midnight (Tashkent) of the first day, so "7 days" = today and the 6 days before it."""
    today = today or timezone.localdate()
    first = today - timedelta(days=days - 1)
    return first, timezone.make_aware(datetime.combine(first, time.min))


def daily(days, today=None):
    """One row per day, newest first, every day present (a day with no visits shows zeros), plus totals."""
    today = today or timezone.localdate()
    first, since = period_start(days, today)
    counts = (Event.objects.filter(created_at__gte=since)
              .annotate(day=TruncDate("created_at")).values("day", "type").annotate(n=Count("id")))
    by_day = {}
    for row in counts:
        by_day.setdefault(row["day"], {})[row["type"]] = row["n"]
    rows = []
    for i in range(days):
        day = today - timedelta(days=i)
        found = by_day.get(day, {})
        rows.append({"day": day, "counts": [found.get(c, 0) for c in COLUMNS]})
    totals = [sum(r["counts"][i] for r in rows) for i in range(len(COLUMNS))]
    return rows, totals


def top_queries(days, today=None):
    """The most searched words, with or without results, site and bot together: [(word, count)], most first."""
    _first, since = period_start(days, today)
    return list(Event.objects.filter(type=Event.Type.SEARCH, created_at__gte=since)
                .exclude(query="").values_list("query").annotate(n=Count("id")).order_by("-n", "query")[:TOP])
