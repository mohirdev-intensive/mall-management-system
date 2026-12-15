from django import template
from django.utils.html import format_html

from stores.icons import ICONS

register = template.Library()


@register.simple_tag
def icon(name, size=22):
    """Inline category icon; colour follows the text (currentColor). Unknown names draw nothing."""
    path = ICONS.get(name)
    if not path:
        return ""
    return format_html('<svg class="ic" width="{}" height="{}" viewBox="-12 -12 24 24" aria-hidden="true">'
                       '<path d="{}" fill="none" stroke="currentColor" stroke-width="1.7" '
                       'stroke-linecap="round" stroke-linejoin="round"/></svg>', size, size, path)


@register.simple_tag
def icon_path(name):
    """Just the <path> of an icon, for use inside another SVG (the floor map)."""
    path = ICONS.get(name)
    return format_html('<path d="{}" fill="none" stroke="currentColor" stroke-width="1.7" '
                       'stroke-linecap="round" stroke-linejoin="round"/>', path) if path else ""
