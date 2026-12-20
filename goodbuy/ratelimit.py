"""A small fixed-window rate limit on top of Django's cache (AGENTS.md §7: every public endpoint).

The cache is a table in PostgreSQL (settings.CACHES), so both gunicorn workers share one count.
Each counter stores (count, window end). The window end is kept in the value because Django's cache.incr()
rewrites the entry with the default 300 s timeout, which silently turned a 15 min window into
"5 min after the last request" (found 2026-12-18, docs/lessons.md).

Privacy (F17): keys hold a keyed hash, never the address itself, and finished counters are deleted. Django's
DatabaseCache alone would keep them until the table has MAX_ENTRIES rows, that is for months on a small site.
"""
import time

from django.core.cache import cache
from django.db import connection
from django.utils import timezone
from django.utils.crypto import salted_hmac

PURGE_EVERY = 60  # seconds


# Render appends the visitor's address and then 2 more of its own proxy hops to X-Forwarded-For.
# Checked on the live site 2026-12-16 (OPEN_QUESTIONS #26): a phone that sent no header got 3 entries
# with its own address first; a request with a faked header got 4 entries, the fake one first.
RENDER_PROXY_HOPS = 2


def client_ip(request):
    """The visitor's address: the X-Forwarded-For entry just before Render's own hops (3rd from the end).

    Entries before it come from the client and can be faked; the first one is NOT safe. If the header has
    fewer entries than Render adds (local runs, tests without the header), use REMOTE_ADDR.
    """
    parts = [p.strip() for p in request.META.get("HTTP_X_FORWARDED_FOR", "").split(",") if p.strip()]
    if len(parts) > RENDER_PROXY_HOPS:
        return parts[-(RENDER_PROXY_HOPS + 1)]
    return request.META.get("REMOTE_ADDR", "")


def _key(scope, key):
    # HMAC with SECRET_KEY: a plain hash of an IPv4 address can be reversed by trying all 4 billion of them
    return f"rl:{scope}:{salted_hmac('goodbuy.ratelimit', str(key), algorithm='sha256').hexdigest()}"


def purge_expired():
    """Delete finished counters, at most once per PURGE_EVERY seconds (called when a new window starts)."""
    table = getattr(cache, "_table", None)  # only the database cache keeps expired rows
    if table and cache.add("rl-purged", 1, PURGE_EVERY):
        with connection.cursor() as cursor:
            cursor.execute(f"DELETE FROM {connection.ops.quote_name(table)} WHERE expires < %s", [timezone.now()])


def _current(cache_key, now):
    """(count, window end) of the running window, or None when there is none."""
    data = cache.get(cache_key)
    if isinstance(data, tuple) and len(data) == 2 and data[1] > now:
        return data
    return None


def hit(scope, key, limit, window):
    """Count one request for (scope, key). True while the count in the current window is within the limit.

    Not atomic (read, then write): two requests at the same instant may count as one. For a limit of a few
    tries per minutes that is harmless; it never lets the count run away.
    """
    cache_key, now = _key(scope, key), time.time()
    running = _current(cache_key, now)
    if running is None:
        purge_expired()
    count, ends = running or (0, now + window)
    count += 1
    cache.set(cache_key, (count, ends), timeout=int(ends - now) + 1)
    return count <= limit


def is_blocked(scope, key, limit):
    """True when (scope, key) already used up its limit in the current window. Counts nothing."""
    data = _current(_key(scope, key), time.time())
    return data is not None and data[0] >= limit


def reset(scope, key):
    cache.delete(_key(scope, key))
