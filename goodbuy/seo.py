"""Search engines and link previews (PRD F10): robots.txt, sitemap.xml, canonical/hreflang, JSON-LD.

Every absolute address is built from settings.SITE_URL, never from the request's Host header: a forged Host
must not end up in the sitemap or in a canonical link (same rule as the store card's share link).
"""
import json
from urllib.parse import urlsplit

from django.conf import settings
from django.contrib.sitemaps import Sitemap
from django.http import HttpResponse
from django.templatetags.static import static
from django.urls import reverse, translate_url
from django.utils.html import _json_script_escapes
from django.utils.safestring import mark_safe
from django.views.decorators.http import require_safe

from stores.mall import MALL, mall_info
from stores.models import Store

OG_IMAGE = "img/og-default.jpg"  # 1200x630 JPEG: Telegram and other previews read JPEG everywhere, WebP not


def absolute(path):
    """'/stores/' -> 'https://<site>/stores/'."""
    return settings.SITE_URL + path


# --- robots.txt ---------------------------------------------------------------------------------------------

@require_safe
def robots_txt(request):
    """Pages for people are open; the admin and the machine endpoints are not worth crawling."""
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Disallow: /bot/",
        "Disallow: /tg/",
        "",
        f"Sitemap: {absolute('/sitemap.xml')}",
    ]
    return HttpResponse("\n".join(lines) + "\n", content_type="text/plain; charset=utf-8")


# --- sitemap.xml --------------------------------------------------------------------------------------------

class _SiteSitemap(Sitemap):
    """Every page in both languages (i18n), each entry linking its other-language twin (hreflang)."""
    i18n = True
    alternates = True
    x_default = True  # x-default = the Uzbek page (no prefix): for people whose language is neither

    def get_domain(self, site=None):
        return urlsplit(settings.SITE_URL).netloc

    def get_protocol(self, protocol=None):
        return urlsplit(settings.SITE_URL).scheme


class PagesSitemap(_SiteSitemap):
    changefreq = "weekly"

    def items(self):
        return ["home", "catalog", "map", "promos", "rent", "privacy"]

    def location(self, item):
        return reverse(item)


class StoresSitemap(_SiteSitemap):
    changefreq = "weekly"

    def items(self):
        return Store.objects.active().order_by("slug")

    def lastmod(self, store):
        return store.updated_at


SITEMAPS = {"pages": PagesSitemap, "stores": StoresSitemap}


# --- <head>: canonical and hreflang -------------------------------------------------------------------------

def head_links(request):
    """Canonical address of this page (no query: /stores/?q=obuv is a view of /stores/) and its twin
    in every language. The search engine then shows one address per page and language."""
    path = request.path
    return {
        "canonical_url": absolute(path),
        "alternate_urls": [{"code": code, "url": absolute(translate_url(path, code))}
                           for code, _ in settings.LANGUAGES],
        "x_default_url": absolute(translate_url(path, settings.LANGUAGE_CODE)),
        "og_image_url": absolute(static(OG_IMAGE)),
    }


# --- JSON-LD (schema.org) -----------------------------------------------------------------------------------

def ld_json(data):
    """<script type="application/ld+json"> with the same escaping as Django's json_script:
    a "</script>" inside a store description cannot close the tag."""
    text = json.dumps(data, ensure_ascii=False).translate(_json_script_escapes)
    return mark_safe(f'<script type="application/ld+json">{text}</script>')


def _hours(opens, closes):
    return [{
        "@type": "OpeningHoursSpecification",
        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
        "opens": opens.strftime("%H:%M"),
        "closes": closes.strftime("%H:%M"),
    }]


def _mall_ref():
    return {"@type": "ShoppingCenter", "name": MALL["name"], "url": absolute(reverse("home"))}


def mall_jsonld():
    """The mall for the home page. DEMO DATA: address and phone come from stores/mall.py."""
    info = mall_info()
    return ld_json({
        "@context": "https://schema.org",
        **_mall_ref(),
        "image": absolute(static(OG_IMAGE)),
        "telephone": info["phone"],
        "address": {"@type": "PostalAddress", "streetAddress": info["address"], "addressCountry": "UZ"},
        "openingHoursSpecification": _hours(info["opens_at"], info["closes_at"]),
    })


def store_jsonld(store):
    """A store card: what it is, where (inside the mall) and when it is open."""
    data = {
        "@context": "https://schema.org",
        "@type": "Store",
        "name": store.name,
        "url": absolute(store.get_absolute_url()),
        "containedInPlace": _mall_ref(),
        "openingHoursSpecification": _hours(store.opens_at, store.closes_at),
    }
    if store.description:
        data["description"] = store.description
    if store.cover_url:  # an uploaded picture already has a full address
        url = store.cover_url
        data["image"] = url if url.startswith("https://") else absolute(url)
    if store.phone:
        data["telephone"] = store.phone
    return ld_json(data)
