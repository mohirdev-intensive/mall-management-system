"""Is a static file named in the admin really there? (independent review 2026-12-20)

Store.photo and Promotion.image are typed by hand. In production {% static %} raises ValueError for a name that
is not in the manifest, so one typing mistake turned the store page, /promos/ or the home page into an error 500.
The admin form now refuses such a name, and the pages fall back to the category photo or the icon.
"""
import posixpath
from functools import lru_cache
from pathlib import Path

from django.contrib.staticfiles import finders
from django.core.exceptions import SuspiciousFileOperation


@lru_cache(maxsize=512)  # the files only change with a deploy
def static_file_exists(path):
    """True for a path {% static %} can serve, e.g. "img/store/nova-shoes.webp"."""
    if "\\" in path or posixpath.normpath(path) != path:  # "img//a.webp" is found on disk but not in the manifest
        return False
    try:
        found = finders.find(path)
    except (SuspiciousFileOperation, ValueError):  # "../secret", "/etc/passwd", a NUL character
        return False
    return bool(found) and Path(found).is_file()


def missing_file_message(path):
    return f"Bunday fayl yo'q: static/{path}. Nomini tekshiring yoki bo'sh qoldiring."
