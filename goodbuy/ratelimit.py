"""A small fixed-window rate limit on top of Django's cache (AGENTS.md §7: every public endpoint).

The cache is a table in PostgreSQL (settings.CACHES), so both gunicorn workers share one count.
"""
from django.core.cache import cache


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


def hit(scope, key, limit, window):
    """Count one request for (scope, key). True while the count in the current window is within the limit."""
    cache_key = f"rl:{scope}:{key}"
    if cache.add(cache_key, 1, timeout=window):  # first request of a new window
        return True
    try:
        count = cache.incr(cache_key)
    except ValueError:  # the key expired between add and incr
        cache.add(cache_key, 1, timeout=window)
        return True
    return count <= limit
