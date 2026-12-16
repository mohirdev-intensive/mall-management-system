"""Demo promotions for the invented mall. DEMO DATA: texts and discounts are made up (docs/decisions.md).

Fixed dates, Tashkent time. The developer or the admin changes them in /admin/ (no client text yet,
docs/OPEN_QUESTIONS.md). Stores are looked up by slug, so this does not depend on database ids.
"""
from datetime import datetime
from importlib import import_module
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Tashkent")

# store slug (None = whole mall), title uz, title ru, conditions uz, starts, ends
PROMOTIONS = [
    (None, "Yangi yil yarmarkasi", "Новогодняя ярмарка",
     "Barcha qavatlarda bayram chegirmalari va sovg'alar. Har kuni 18:00 da 1-qavatda konsert.",
     "2026-12-15", "2027-01-07"),
    ("nova-shoes", "Krossovkalarga −20%", "Скидка −20% на кроссовки",
     "Barcha sport krossovkalariga 20% chegirma. Boshqa aksiyalar bilan qo'shilmaydi.",
     "2026-12-10", "2027-01-31"),
    ("kofe-burchak", "Ikkinchi kofe — bepul", "Второй кофе — бесплатно",
     "Har kuni 09:00–12:00 oralig'ida ikki kofe olsangiz, ikkinchisi bepul.",
     "2026-12-01", "2027-02-28"),
    ("techpoint", "Naushniklarga −15%", "Наушники −15%",
     "Smartfon xarid qilganlarga simsiz naushniklar 15% arzon.",
     "2026-12-12", "2027-01-15"),
    ("mini-olam", "Uchinchi o'yinchoq — sovg'a", "Третья игрушка — в подарок",
     "Uchta o'yinchoq olsangiz, eng arzoni bepul.",
     "2026-12-15", "2027-01-10"),
    ("lola-beauty", "Kuzgi parvarish to'plami", "Осенний набор ухода",
     "Teri parvarishi to'plamlariga 25% chegirma. Aksiya tugagan — admin uni ko'radi, xaridor ko'rmaydi.",
     "2026-10-01", "2026-11-30"),
]


def _at(day, end=False):
    d = datetime.fromisoformat(day)
    return d.replace(hour=23, minute=59, second=59, tzinfo=TZ) if end else d.replace(tzinfo=TZ)


def load():
    """Create the demo promotions. Returns how many were created."""
    from stores.models import Store

    from .models import Promotion

    # Russian conditions have one source: the data migration that fills them in the live database (F9)
    conditions_ru = import_module("promos.migrations.0002_demo_russian_conditions").CONDITIONS_RU
    stores = {s.slug: s for s in Store.objects.all()}
    created = 0
    for slug, title_uz, title_ru, cond, start, end in PROMOTIONS:
        if slug and slug not in stores:
            continue
        Promotion.objects.create(store=stores.get(slug), title_uz=title_uz, title_ru=title_ru,
                                 conditions_uz=cond, conditions_ru=conditions_ru.get(title_uz, ""), starts_at=_at(start), ends_at=_at(end, end=True))
        created += 1
    return created
