"""Small helpers for the two interface languages (F9): Uzbek (default) and Russian.

Database content keeps one column per language (name_uz / name_ru). Russian falls back to Uzbek when the
admin has not filled the Russian text yet, so a page never shows an empty name.
"""
from django.utils.translation import get_language


def is_ru():
    return (get_language() or "").startswith("ru")


def pick(uz, ru):
    """The text for the active language: Russian if active and filled, else Uzbek."""
    return ru if is_ru() and ru else uz


def lang_path(path, lang=None):
    """Site path in a language: "/stores/" -> "/ru/stores/" for Russian; Uzbek has no prefix."""
    lang = lang or ("ru" if is_ru() else "uz")
    return f"/ru{path}" if lang == "ru" else path
