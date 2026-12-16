from django import template
from django.utils import timezone

from goodbuy.i18n import is_ru

register = template.Library()

# Short Uzbek month names. Django's own "uz" date format is not used on purpose: locale output
# changed under us once already (docs/lessons.md), and here we want exactly "31-dek".
MONTHS = ["yan", "fev", "mar", "apr", "may", "iyn", "iyl", "avg", "sen", "okt", "noy", "dek"]
# Full names for a suffix: "31-dekabrgacha". A suffix on a short name ("31-dekgacha") is wrong in Uzbek.
MONTHS_FULL = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul", "avgust", "sentyabr", "oktyabr", "noyabr",
               "dekabr"]


@register.filter
def uzdate(value, style="short"):
    """2026-12-31 23:59 -> "31-dek" (short) or "31-dekabr" (|uzdate:"full"), in Tashkent time."""
    if not value:
        return ""
    local = timezone.localtime(value)
    names = MONTHS_FULL if style == "full" else MONTHS
    return f"{local.day}-{names[local.month - 1]}"


# Russian: short "31 дек", full in the genitive case for "до 31 декабря" (F9).
MONTHS_RU = ["янв", "фев", "мар", "апр", "мая", "июн", "июл", "авг", "сен", "окт", "ноя", "дек"]
MONTHS_RU_FULL = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября",
                  "ноября", "декабря"]


def rudate(value, style="short"):
    """2026-12-31 -> "31 дек" (short) or "31 декабря" (full), in Tashkent time."""
    if not value:
        return ""
    local = timezone.localtime(value)
    names = MONTHS_RU_FULL if style == "full" else MONTHS_RU
    return f"{local.day} {names[local.month - 1]}"


@register.filter
def localdate(value, style="short"):
    """The date in the active language: uzdate for Uzbek, rudate for Russian. Templates and the bot use this."""
    return rudate(value, style) if is_ru() else uzdate(value, style)


@register.filter
def days_left(value, now=None):
    """Whole days until the end, counted by calendar date in Tashkent time (0 = ends today)."""
    if not value:
        return None
    today = timezone.localtime(now or timezone.now()).date()
    return (timezone.localtime(value).date() - today).days
