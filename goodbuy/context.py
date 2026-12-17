from django.conf import settings
from django.urls import translate_url
from django.utils.translation import get_language


def site(request):
    """Values every template may use."""
    return {"APP_VERSION": settings.APP_VERSION}


def languages(request):
    """The language switcher (F9): the same page and query in every language, e.g. /stores/?q=obuv ->
    /ru/stores/?q=obuv. Only pages under i18n_patterns change; others (admin) link to themselves."""
    current = get_language()
    path = request.get_full_path()
    return {"lang_links": [{"code": code, "label": code.upper(), "name": name, "url": translate_url(path, code),
                            "on": code == current} for code, name in settings.LANGUAGES]}


def seo(request):
    """Canonical, hreflang and preview-image addresses for <head> (F10, goodbuy/seo.py)."""
    from goodbuy.seo import head_links  # late import: seo.py imports models, settings load this module first
    return head_links(request)
