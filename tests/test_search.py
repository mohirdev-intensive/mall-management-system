from unittest import skipUnless

from django.db import connection
from django.test import SimpleTestCase, TestCase

from stores.models import Store
from stores.search import MAX_QUERY, normalize, search

POSTGRES = connection.vendor == "postgresql"


def slugs(query, **filters):
    return [s.slug for s in search(query, **filters).stores]


class NormalizeTests(SimpleTestCase):
    """Every way of typing the same word must become one Latin spelling."""

    def test_uzbek_cyrillic(self):
        self.assertEqual(normalize("Кийим"), "kiyim")
        self.assertEqual(normalize("Ўйинчоқ"), "o'yinchoq")
        self.assertEqual(normalize("Ғишт Ҳовли"), "g'isht hovli")

    def test_russian_cyrillic(self):
        self.assertEqual(normalize("ОБУВЬ"), "obuv")
        self.assertEqual(normalize("детский"), "detskiy")

    def test_all_apostrophes_are_one(self):
        for word in ["Oʻyinchoq", "O‘yinchoq", "O’yinchoq", "O`yinchoq", "O'yinchoq"]:
            self.assertEqual(normalize(word), "o'yinchoq", word)

    def test_spaces_and_punctuation(self):
        self.assertEqual(normalize("  Nova,   Shoes! "), "nova shoes")

    def test_long_input_is_cut(self):
        self.assertLessEqual(len(normalize("a" * 10_000)), MAX_QUERY)


class SearchTests(TestCase):
    fixtures = ["demo"]

    def test_russian_word_finds_the_category(self):
        """PRD F3: "obuv" -> shoe stores, also typed in Cyrillic."""
        self.assertEqual(slugs("obuv"), ["nova-shoes", "sport-step"])
        self.assertEqual(slugs("обувь"), ["nova-shoes", "sport-step"])
        self.assertEqual(sorted(slugs("kosmetika")), ["atir-dunyosi", "lola-beauty"])
        self.assertEqual(sorted(slugs("detskiy")), ["kichkintoy", "mini-olam"])

    def test_uzbek_cyrillic_equals_latin(self):
        self.assertEqual(slugs("кийим"), slugs("kiyim"))

    def test_store_name(self):
        """PRD F3 "nike -> Nike", with an invented brand (decisions.md 2026-12-16)."""
        self.assertEqual(slugs("nova"), ["nova-shoes"])

    def test_name_match_comes_first(self):
        self.assertEqual(slugs("atir")[0], "atir-dunyosi")  # name, then the other cosmetics store
        self.assertEqual(slugs("sport")[0], "sport-step")

    def test_what_it_sells(self):
        self.assertEqual(slugs("krossovka"), ["nova-shoes", "sport-step"])
        self.assertEqual(slugs("osh"), ["milliy-taom", "kofe-burchak"])  # sells osh first, then the other cafe

    def test_typo_in_a_category_word(self):
        self.assertEqual(sorted(slugs("kosmetka")), ["atir-dunyosi", "lola-beauty"])

    @skipUnless(POSTGRES, "typos in store names need pg_trgm")
    def test_typo_in_a_store_name(self):
        self.assertEqual(slugs("nova shos"), ["nova-shoes"])
        self.assertEqual(slugs("tecpoint"), ["techpoint"])

    def test_short_words_do_not_match_unrelated_stores(self):
        """Typo matching only runs when nothing else is found: "kofe" must not bring "kolonka" (Gadget Uy)."""
        self.assertEqual(sorted(slugs("кофе")), ["kofe-burchak", "milliy-taom"])

    def test_nothing_found(self):
        result = search("xyzqw")
        self.assertEqual(result.stores, [])
        self.assertEqual(result.categories, [])

    def test_sql_looking_input_is_just_text(self):
        self.assertEqual(slugs("'; DROP TABLE stores_store; --"), [])
        self.assertEqual(Store.objects.count(), 14)

    def test_empty_or_one_letter_returns_all(self):
        self.assertEqual(len(slugs("")), 14)
        self.assertEqual(len(slugs("a")), 14)

    def test_filters(self):
        """PRD F2: "Oyoq kiyim" + "2-qavat" -> only stores that match both."""
        self.assertEqual(slugs("", category="oyoq-kiyim", floor="2"), ["sport-step"])
        self.assertEqual(slugs("kiyim", floor="1"), ["urban-look"])
        self.assertEqual(len(slugs("", floor="x")), 14)  # junk in the URL is ignored

    def test_inactive_store_is_hidden(self):
        Store.objects.filter(slug="nova-shoes").update(is_active=False)
        self.assertEqual(slugs("obuv"), ["sport-step"])
