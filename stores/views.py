from functools import lru_cache

from django.conf import settings
from django.contrib.staticfiles import finders
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.templatetags.static import static
from django.utils.cache import patch_vary_headers
from django.utils.translation import gettext
from django.views.decorators.http import require_safe

from analytics.management.commands.prune_events import KEEP_DAYS as STATS_KEEP_DAYS
from analytics.models import Event
from analytics.record import record_view
from bot.models import BotChat
from goodbuy.seo import mall_jsonld, store_jsonld

from promos.models import Promotion

from .hours import is_open
from . import floormap
from .mall import MALL, mall_info
from .models import Category, Floor, Store
from .rent import free_units
from .search import floor_number, is_slug, search
from .telegram_frame import telegram_frame


@require_safe
def health(request):
    """Liveness check for the hosting platform and for humans after a deploy.

    It does not touch the database on purpose: the platform calls it every few
    seconds, and a database query would keep the free Neon database awake.
    """
    return JsonResponse({"status": "ok", "version": settings.APP_VERSION})


@require_safe
@telegram_frame
def home(request):
    running = list(Promotion.objects.current().select_related("store__category", "store__floor"))
    # laptop (design C): a mall-wide promotion goes into the big band with a countdown, store ones into cards
    featured = next((p for p in running if p.is_mall_wide), None)
    return render(request, "stores/home.html", {
        "mall": mall_info(), "open_now": is_open(MALL["opens_at"], MALL["closes_at"]), "jsonld": mall_jsonld(),
        "categories": Category.objects.all(),
        # F7: three running promotions, the one ending soonest first; the block is hidden when there are none
        "promos": running[:3],
        "featured": featured, "featured_left": featured.time_left() if featured else None,
        "promo_cards": [p for p in running if p is not featured][:4],
    })


@require_safe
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


@require_safe
@telegram_frame
def store_detail(request, slug):
    """PRD F4: store card with "show on map", call, Telegram and share."""
    store = get_object_or_404(Store.objects.active().select_related("floor", "category"), slug=slug)
    record_view(request, Event.Type.STORE_VIEW, store)
    # the public address, not request.get_host(): a forged Host header must not end up in shared links
    share_url = settings.SITE_URL + store.get_absolute_url()
    promos = store.promotions.current().select_related("store__category", "store__floor")
    return render(request, "stores/detail.html", {"store": store, "open_now": store.is_open(), "share_url": share_url,
                                                  "promos": promos, "jsonld": store_jsonld(store),
                                                  "photos": _photos(store), "similar": _similar(store)})


GALLERY = "img/store/gallery/{slug}-{n}.webp"


@lru_cache(maxsize=256)
def _gallery(slug):
    """DEMO gallery: static files img/store/gallery/<slug>-1.webp, -2.webp... (Unsplash, static/img/CREDITS.md).
    Replaced by photos the admin uploads in 0.3.0. finders.find looks in the source static folders, which exist
    both locally and on the server; cached because the files only change with a deploy."""
    out = []
    for n in range(1, 6):
        path = GALLERY.format(slug=slug, n=n)
        if not finders.find(path):
            break
        out.append(path)
    return tuple(out)


def _photos(store):
    """Pictures for the store page strip: the cover first, then the gallery, without repeats."""
    out = []
    for url in (store.cover_url, *map(static, _gallery(store.slug))):
        if url and url not in out:
            out.append(url)
    return out


def _similar(store, limit=4):
    """Same category first, then the same floor (like big mall sites' "similar stores")."""
    others = Store.objects.active().exclude(pk=store.pk).select_related("category", "floor")
    same_cat = list(others.filter(category=store.category)[:limit])
    rest = others.filter(floor=store.floor).exclude(pk__in=[s.pk for s in same_cat])
    return same_cat + list(rest[:limit - len(same_cat)])


def _num(value):
    """SVG numbers need a dot. Django's Uzbek/Russian locale would print 20,5 in a template, so format here."""
    return f"{value:g}"


def _label_lines(name, width):
    """Store name on one line, or two when the zone is narrow (about 6.2 px per letter at 11 px)."""
    if len(name) * 6.2 <= width - 10 or " " not in name:
        return [name]
    first, _, rest = name.partition(" ")
    return [first, rest]


def _landmark_labels(plan):
    """Names on the entrance, escalator and toilet, so people see where they come in and go up (developer
    report 2026-12-17). Drawn by the page, not stored in the plan, so they follow the language."""
    names = {"entrance": gettext("Kirish"), "esc": gettext("Eskalator"), "wc": gettext("Hojatxona")}
    out = []
    for kind, box in plan.landmarks.items():
        if kind == "entrance":  # small door strip on the outer wall: the name goes above its arrow
            x, y = box.cx, box.y - 22
        else:                   # service box: the name goes under its icon
            x, y = box.cx, box.y + box.h - 5
        out.append({"kind": kind, "name": names.get(kind, kind), "x": _num(x), "y": _num(y)})
    return out


def _route(floors, floor, name):
    """Steps from the mall entrance to the store or free unit called `name`,
    e.g. Kirish · 1-qavat → Eskalator → 2-qavat → Atir Dunyosi.

    Not "you are here": indoors the phone does not know where the person stands (QR navigation is
    TZ §9, phase 2), so the route starts at the entrance. Floors without an entrance are reached by escalator."""
    if not name:
        return []
    entry = next((f for f in floors if "entrance" in floormap.load(f.svg).landmarks), floors[0])
    steps = [f"{gettext('Kirish')} · {entry.label}"]
    if floor.pk != entry.pk:
        steps += [gettext("Eskalator"), floor.label]
    return steps + [name]


@require_safe
@telegram_frame
def privacy(request):
    """PRD F17: what is stored, why and for how long. The numbers come from the code that deletes the data."""
    return render(request, "stores/privacy.html", {"stats_days": STATS_KEEP_DAYS,
                                                    "chat_months": BotChat.KEEP_DAYS * 12 // 365})


@require_safe
@telegram_frame
def rent(request):
    """F18: free units and how to reach the administration. No form on purpose: a form would collect phone
    numbers (consent, storage, spam); here the person calls or writes, and we store nothing."""
    return render(request, "stores/rent.html", {"units": free_units()})


@require_safe
@telegram_frame
def floor_map(request):
    """PRD F5: /map/?store=<slug> opens that store's floor with its zone in red; /map/?floor=2 a floor;
    /map/?unit=<zone id> a free unit in red (F18).

    Every zone is a link to the store card, so the map also works without JavaScript; map.js adds zoom.
    """
    floors = list(Floor.objects.all())
    target = None
    if is_slug(request.GET.get("store", "")):
        target = Store.objects.active().select_related("floor").filter(slug=request.GET["store"]).first()
    number = floor_number(request.GET.get("floor", ""))
    floor = next((f for f in floors if f.number == number), None)
    unit = None  # a free unit opened from the rent page; a taken or unknown one is ignored
    if request.GET.get("unit") and not target:
        unit = next((u for u in free_units(floors) if u.id == request.GET["unit"]), None)
    marked = target or unit
    floor = floor or (marked.floor if marked else None) or (floors[0] if floors else None)
    if floor is None:
        raise Http404("No floors")
    if target and target.floor_id != floor.id:
        target = None  # the user switched to another floor
    if unit and unit.floor.pk != floor.pk:
        unit = None
    if "floor" not in request.GET:  # an open, not a switch between floor tabs (independent review 2026-12-19)
        record_view(request, Event.Type.MAP_OPEN, target)

    plan = floormap.load(floor.svg)
    labels = []
    for store in floor.stores.active().select_related("category"):
        zone = plan.zones.get(store.zone_id)
        if zone:  # a store without a zone on the plan is simply not drawn (tests keep this from happening)
            labels.append({
                "store": store, "lines": _label_lines(store.name, zone.w),
                "hit": target is not None and store.pk == target.pk,
                "x": _num(zone.x), "y": _num(zone.y), "w": _num(zone.w), "h": _num(zone.h),
                "cx": _num(zone.cx), "icon_y": _num(zone.cy - 22), "text_y": _num(zone.cy + 12),
            })
    # a unit no store is bound to (not even a hidden one) is for rent: say so instead of an empty box
    vacant = [{"id": z.id, "hit": unit is not None and z.id == unit.id,
               "x": _num(z.x), "y": _num(z.y), "w": _num(z.w), "h": _num(z.h), "cx": _num(z.cx), "cy": _num(z.cy + 4)}
              for z in (u.zone for u in free_units([floor]))]
    name = target.name if target else unit.label if unit else ""
    svg_open, _, svg_rest = plan.markup.partition(">")
    return render(request, "stores/map.html", {
        "floors": floors, "floor": floor, "target": target, "labels": labels, "vacant": vacant,
        "landmarks": _landmark_labels(plan), "route": _route(floors, floor, name), "unit": unit,
        "svg_open": svg_open + ">", "svg_body": svg_rest.rsplit("</svg>", 1)[0],
    })
