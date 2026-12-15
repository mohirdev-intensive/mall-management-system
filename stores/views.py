from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils.cache import patch_vary_headers
from django.views.decorators.http import require_GET

from .hours import is_open
from .mall import MALL
from .models import Category, Floor, Store
from .search import search
from .telegram_frame import telegram_frame


@require_GET
def health(request):
    """Liveness check for the hosting platform and for humans after a deploy.

    It does not touch the database on purpose: the platform calls it every few
    seconds, and a database query would keep the free Neon database awake.
    """
    return JsonResponse({"status": "ok", "version": settings.APP_VERSION})


@require_GET
@telegram_frame
def home(request):
    return render(request, "stores/home.html", {"mall": MALL, "open_now": is_open(MALL["opens_at"], MALL["closes_at"])})


@require_GET
@telegram_frame
def catalog(request):
    """PRD F2 + F3: all stores, a search box and category / floor filters.

    The same URL serves the full page and, for HTMX requests, only the results block, so the list
    updates while typing and the address bar keeps a shareable link (/stores/?q=obuv&floor=2).
    """
    q = request.GET.get("q", "")
    category = request.GET.get("category", "")
    floor = request.GET.get("floor", "")
    result = search(q, category=category, floor=floor)
    context = {"result": result, "q": q[:60], "category": category, "floor": floor,
               "categories": Category.objects.all(), "floors": Floor.objects.all()}
    template = "stores/partials/results.html" if request.headers.get("HX-Request") else "stores/catalog.html"
    response = render(request, template, context)
    # the answer depends on this header: a browser/proxy cache must not give the partial for a full page
    patch_vary_headers(response, ["HX-Request"])
    return response


@require_GET
@telegram_frame
def store_detail(request, slug):
    """PRD F4: store card with call, Telegram and share (the map button comes with the map, Stage 1b-6)."""
    store = get_object_or_404(Store.objects.active().select_related("floor", "category"), slug=slug)
    # the public address, not request.get_host(): a forged Host header must not end up in shared links
    share_url = settings.SITE_URL + store.get_absolute_url()
    return render(request, "stores/detail.html", {"store": store, "open_now": store.is_open(), "share_url": share_url})
