from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from stores.models import Store
from stores.search import MIN_QUERY, is_slug, search

from .models import Event
from .record import allowed, record

# Only what the server cannot see by itself: the final search word (the live search sends a request every
# 300 ms while typing, so the server sees "ki", "kiy", "kiyim") and clicks on links that leave the site
# (tel:, t.me) or open the share sheet. Page views are counted by the views themselves.
BEACON_TYPES = {Event.Type.SEARCH, Event.Type.CALL, Event.Type.TELEGRAM, Event.Type.SHARE}
MAX_BODY = 1024   # t + q (60) + s + l fit in ~200 bytes
MAX_QUERY = 60    # the search box's maxlength


def same_origin(request):
    """False for a request another website's page made its visitors' browsers send (independent review 2026-12-19).

    A beacon is a "simple" request (no preflight), so CSRF-style checks are ours to do: browsers send
    Sec-Fetch-Site and Origin on such POSTs and a page cannot forge them. A request without them (an old
    browser, a script) is allowed; scripts are limited by the rate limits anyway.
    """
    if request.headers.get("Sec-Fetch-Site", "same-origin") not in ("same-origin", "none"):
        return False
    origin = request.headers.get("Origin")
    return origin is None or origin == f"{request.scheme}://{request.get_host()}"


@csrf_exempt  # sendBeacon cannot add a CSRF token; same_origin() checks where the request came from instead
@require_POST
def beacon(request):
    """POST /e/ from static/js/stats.js: t=type, q=search word, s=store slug, l=language. Answers 204.

    Everything is checked here: the type against a fixed list, the store must exist and be shown on the site,
    the word is normalized and searched on the server (a result count from the browser would not be trusted).
    """
    try:
        if int(request.META.get("CONTENT_LENGTH") or 0) > MAX_BODY:
            return HttpResponse(status=413)
    except ValueError:
        return HttpResponse(status=400)
    if not same_origin(request):
        return HttpResponse(status=403)
    if not allowed(request):
        return HttpResponse(status=204)  # robots and floods: drop silently, the page must not care

    kind = request.POST.get("t", "")
    if kind not in BEACON_TYPES:
        return HttpResponse(status=400)
    lang = request.POST.get("l", "")
    lang = lang if lang in ("uz", "ru") else "uz"

    store = None
    slug = request.POST.get("s", "")
    if slug:
        store = Store.objects.active().filter(slug=slug).first() if is_slug(slug) else None
        if store is None:
            return HttpResponse(status=400)

    query, results = "", None
    if kind == Event.Type.SEARCH:
        result = search(request.POST.get("q", "")[:MAX_QUERY])
        if len(result.query) < MIN_QUERY:
            return HttpResponse(status=400)
        query, results = result.query, len(result.stores)

    record(kind, store=store, query=query, results=results, lang=lang)
    return HttpResponse(status=204)
