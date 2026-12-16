"""A small fixed-window rate limit on top of Django's cache (AGENTS.md §7: every public endpoint).

The cache is a table in PostgreSQL (settings.CACHES), so both gunicorn workers share one count.
"""
from django.core.cache import cache


def client_ip(request):
    """The visitor's address: the LAST X-Forwarded-For entry, the one our own proxy adds; earlier entries
    come from the client and can be faked. ASSUMPTION: Render's docs do not say this, check it after
    deploy (docs/OPEN_QUESTIONS.md #26)."""
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        return forwarded.split(",")[-1].strip()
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
