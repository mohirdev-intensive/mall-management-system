"""Store search (PRD F3, ARCHITECTURE.md §4.1).

A query goes through four steps:
1. normalize(): lower case, one kind of apostrophe, Cyrillic -> Latin, no punctuation.
   "ОБУВЬ" -> "obuv", "Кийим" -> "kiyim", "Oʻyinchoq" -> "o'yinchoq".
2. Categories whose name or synonyms match ("obuv" -> Oyoq kiyim).
3. Stores: name or "what it sells" contains the query, or the store is in a matched category.
4. Only if step 3 finds nothing: typo tolerance. Categories whose synonym is almost the same word
   ("kosmetka" -> Go'zallik), and (PostgreSQL only) stores whose name/sells is similar enough
   ("nova shos" -> Nova Shoes). It is a fallback because on short words similarity also matches unrelated
   words ("kofe" ~ "kolonka").
The query is only ever passed to the ORM as a parameter, never glued into SQL.
"""
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher

from django.core.validators import slug_re
from django.db import connection
from django.db.models import BooleanField, Case, F, FloatField, Q, Value, When
from django.db.models.functions import Greatest

from .models import Category, Store

MAX_QUERY = 60          # longer input is cut: nobody types a store name that long
TRIGRAM_MIN = 0.4       # word similarity needed to count a typo as a match (0..1)
FUZZY_MIN = 0.85        # spelling similarity for a category synonym typo (difflib ratio, 0..1)
MIN_QUERY = 2           # one letter matches almost every store, so it is treated as no query

# Uzbek and Russian Cyrillic -> Uzbek Latin (official 1995 alphabet; ъ and ь dropped).
CYR = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo", "ж": "j", "з": "z", "и": "i",
    "й": "y", "к": "k", "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t",
    "у": "u", "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "sh", "ъ": "", "ы": "i", "ь": "",
    "э": "e", "ю": "yu", "я": "ya", "ў": "o'", "қ": "q", "ғ": "g'", "ҳ": "h",
}
APOSTROPHES = re.compile(r"[ʻʼ‘’`´]")
NOT_WORD = re.compile(r"[^a-z0-9' -]+")


def normalize(text: str) -> str:
    text = APOSTROPHES.sub("'", (text or "")[:MAX_QUERY].lower())
    text = "".join(CYR.get(ch, ch) for ch in text)
    text = NOT_WORD.sub(" ", text)
    return " ".join(text.split())


def _term_matches(query: str, term: str, fuzzy: bool = False) -> bool:
    """"obuv" = "obuv"; "kross" starts "krossovka"; "krossovkalar" starts with "krossovka".
    fuzzy: "kosmetka" ~ "kosmetika" (only words of 5+ letters: short words are too easy to confuse)."""
    if not term:
        return False
    if fuzzy:
        return len(query) >= 5 and SequenceMatcher(None, query, term).ratio() >= FUZZY_MIN
    return query == term or (len(query) >= 3 and term.startswith(query)) or (len(term) >= 4 and query.startswith(term))


def matching_categories(query: str, fuzzy: bool = False) -> list[Category]:
    found = []
    for cat in Category.objects.all():
        terms = [cat.name_uz, cat.name_ru, cat.slug.replace("-", " "), *cat.synonym_list()]
        if any(_term_matches(query, normalize(t), fuzzy) for t in terms):
            found.append(cat)
    return found


@dataclass
class SearchResult:
    query: str                      # normalized
    stores: list = field(default_factory=list)
    categories: list = field(default_factory=list)


def is_slug(value: str) -> bool:
    """False for text that cannot be a slug. PostgreSQL refuses a NUL character (?category=%00) with an error,
    so such text must not reach a query."""
    return bool(slug_re.fullmatch(value))


def floor_number(value: str) -> int | None:
    """The floor number from the address, or None. isdecimal, not isdigit: "²" is a digit, but int("²") fails."""
    return int(value) if value.isdecimal() and len(value) <= 4 else None


def search(raw: str, category: str = "", floor: str = "") -> SearchResult:
    """Stores for a typed query, optionally filtered by category slug and floor number."""
    stores = Store.objects.active().select_related("floor", "category")
    if category:
        stores = stores.filter(category__slug=category) if is_slug(category) else stores.none()
    number = floor_number(floor)
    if number is not None:
        stores = stores.filter(floor__number=number)

    query = normalize(raw)
    if len(query) < MIN_QUERY:
        return SearchResult(query, list(stores))

    cats = matching_categories(query)
    name_hit, sells_hit, cat_hit = Q(name__icontains=query), Q(sells__icontains=query), Q(category__in=cats)

    def flag(condition):
        return Case(When(condition, then=Value(True)), default=Value(False), output_field=BooleanField())

    # rank: the name says it > the store sells it > the store is in a matching category
    stores = stores.annotate(name_hit=flag(name_hit), sells_hit=flag(sells_hit), cat_hit=flag(cat_hit))
    found = list(stores.filter(name_hit | sells_hit | cat_hit).order_by("-name_hit", "-sells_hit", "-cat_hit", "name"))
    if not found:
        cats = matching_categories(query, fuzzy=True)
        found = list(stores.filter(category__in=cats).order_by("name"))
    if not found and connection.vendor == "postgresql":
        from django.contrib.postgres.search import TrigramWordSimilarity
        similar = stores.annotate(sim=Greatest(TrigramWordSimilarity(query, "name"), TrigramWordSimilarity(query, "sells"),
                                               output_field=FloatField()))
        found = list(similar.filter(sim__gte=TRIGRAM_MIN).order_by(F("sim").desc(), "name"))
    return SearchResult(query, found, cats)
