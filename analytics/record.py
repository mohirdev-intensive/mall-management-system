"""Writing events (PRD F15). Analytics must never break or slow down a page much:

- a failed write is logged and forgotten, the visitor still gets the page;
- robots (search engines, Telegram's link preview, uptime monitors) are not counted;
- limits, so a script cannot fill the free database (Neon free: 0.5 GB): per address (an IPv6 address counts
  by its /64, which one machine owns whole), and for the whole site per minute and per day. Extra events are
  dropped, the page is still served. The site-wide limits are looked at first, so a flood from many addresses
  stops before it creates a cache row per address (the cache also holds the admin login counters), but they
  count only accepted events: otherwise the refused requests of one address would use up everyone's quota.
  Bot events share the site-wide limits; the per-chat limit is in bot/replies.py.
  Independent reviews 2026-12-19 and 2026-12-20, docs/decisions.md.
"""
import ipaddress
import logging
import re

from django.db import transaction
from django.utils import translation

from goodbuy.ratelimit import client_ip, hit, is_blocked

from .models import Event

log = logging.getLogger(__name__)

# A whole mall Wi-Fi or a mobile carrier's NAT can share one address, so the limit is generous.
RATE_LIMIT, RATE_WINDOW = 120, 60
# The whole site: far above a demo mall's traffic, low enough that a flood adds at most ~2-3 MB a day.
SITE_MINUTE_LIMIT = 300
SITE_DAY_LIMIT = 20_000
# Words that appear in robots' User-Agent ("Googlebot", "TelegramBot (like TwitterBot)", "Chrome-Lighthouse",
# "UptimeRobot", "curl/8.0"). An empty User-Agent is a script too. A robot that pretends to be a browser is
# still counted: this is a filter for honest robots, not a defence.
ROBOT_UA = re.compile(r"bot|crawl|spider|slurp|preview|facebookexternalhit|lighthouse|headless|curl|wget|"
                      r"python|httpclient|java/|go-http|okhttp|monitor", re.IGNORECASE)


def current_lang():
    return "ru" if (translation.get_language() or "").startswith("ru") else "uz"


def is_robot(request):
    agent = request.headers.get("User-Agent", "")
    return not agent or bool(ROBOT_UA.search(agent))


def address_key(ip):
    """IPv4 as is; IPv6 as its /64 network, so rotating addresses inside one /64 shares one counter."""
    try:
        address = ipaddress.ip_address(ip)
    except ValueError:
        return ip
    if address.version == 6:
        return str(ipaddress.ip_network(f"{address}/64", strict=False))
    return ip


def _site_has_room():
    return not (is_blocked("event-site-min", "all", SITE_MINUTE_LIMIT)
                or is_blocked("event-site-day", "all", SITE_DAY_LIMIT))


def _count_for_site():
    return (hit("event-site-min", "all", SITE_MINUTE_LIMIT, 60)
            and hit("event-site-day", "all", SITE_DAY_LIMIT, 24 * 60 * 60))


def allowed(request):
    """True when this request may add an event: a person's browser, within the site's and its address's limits.

    Never raises: if the cache table is unreachable the event is dropped and the page is still served.
    """
    if is_robot(request):
        return False
    try:
        return (_site_has_room()
                and hit("event", address_key(client_ip(request)), RATE_LIMIT, RATE_WINDOW)
                and _count_for_site())
    except Exception:  # noqa: BLE001 - analytics must not turn a page into a 500
        log.exception("analytics: rate limit check failed")
        return False


def record(type, *, store=None, query="", results=None, source=Event.Source.SITE, lang=None):
    """Save one event. Never raises: a broken analytics table must not take the site down."""
    try:
        with transaction.atomic():  # a savepoint, so a failed insert does not spoil the caller's transaction
            Event.objects.create(type=type, store=store, query=query[:60], results=results, source=source,
                                 lang=lang or current_lang())
    except Exception:  # noqa: BLE001 - DatabaseError or anything else: the page still has to be served
        log.exception("analytics: event %s not saved", type)


def record_bot(type, **fields):
    """An event from the Telegram bot, within the same site-wide limits. Never raises."""
    try:
        room = _site_has_room() and _count_for_site()
    except Exception:  # noqa: BLE001 - analytics must not stop the bot's answer
        log.exception("analytics: rate limit check failed")
        return
    if room:
        record(type, source=Event.Source.BOT, **fields)


def record_view(request, type, store=None):
    """A page view counted on the server (store card, promotions, map). HEAD is a monitor, not a visit."""
    if request.method == "GET" and allowed(request):
        record(type, store=store)
