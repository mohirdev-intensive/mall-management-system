"""Writes demo.json: the made-up GoodBuy mall (2 floors, 8 categories, 14 stores).

Run: python stores/fixtures/make_demo.py   Load: python manage.py loaddata demo
DEMO DATA: store names, phones and descriptions are invented (docs/decisions.md). Phone numbers use the
"000" block so they reach no one; the Telegram link of every store opens our own bot.
"""
import importlib.util
import json
from pathlib import Path

# Russian texts have one source: the data migration that fills them in the live database (F9).
_spec = importlib.util.spec_from_file_location(
    "ru_texts", Path(__file__).resolve().parent.parent / "migrations" / "0004_demo_russian_texts.py")
RU = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(RU)

CATEGORIES = [  # slug, uz, ru, icon, synonyms (uz/ru Latin spelling, ru Cyrillic)
    ("kiyim", "Kiyim", "Одежда", "kiyim",
     "kiyim-kechak, odejda, одежда, ko'ylak, shim, kurtka, futbolka, palto, платье, рубашка, джинсы, куртка"),
    ("oyoq-kiyim", "Oyoq kiyim", "Обувь", "poyabzal",
     "poyabzal, obuv, обувь, tufli, туфли, krossovka, krossovki, кроссовки, etik, sapogi, сапоги, shippak"),
    ("texnika", "Texnika", "Техника", "texnika",
     "elektronika, электроника, telefon, телефон, smartfon, noutbuk, ноутбук, naushnik, наушники, gadjet, zaryadka"),
    ("kafe", "Kafe va taomlar", "Кафе и еда", "kafe",
     "kafe, кафе, ovqat, taom, eda, еда, kofe, кофе, choy, чай, restoran, ресторан, fastfud, osh, plov, плов"),
    ("sovga", "Sovg'alar", "Подарки", "sovg'a",
     "sovg'a, podarok, podarki, подарки, подарок, gul, цветы, suvenir, сувенир, otkritka, открытка"),
    ("gozallik", "Go'zallik", "Косметика", "go'zallik",
     "kosmetika, косметика, atir, parfyum, парфюм, duxi, духи, pomada, помада, krem, крем, upa-elik"),
    ("bolalar", "Bolalar uchun", "Детский мир", "bolalar",
     "bolalar, detskiy, detskie, детский, детские, o'yinchoq, igrushki, игрушки, bolalar kiyimi, коляска"),
    ("sumka", "Sumka va aksessuar", "Сумки и аксессуары", "sumka",
     "sumka, сумка, aksessuar, аксессуары, ryukzak, рюкзак, kamar, ремень, hamyon, koshelek, кошелек, soat, часы"),
]

STORES = [  # floor, zone, slug, name, category, sells, opens, closes, description
    (1, "f1-a1", "nova-shoes", "Nova Shoes", "oyoq-kiyim", "krossovka, tufli, etik, sport poyabzal, shippak",
     "10:00", "22:00", "Kundalik va sport poyabzali: krossovkadan klassik tuflilargacha."),
    (1, "f1-a2", "urban-look", "Urban Look", "kiyim", "futbolka, jinsi shim, kurtka, xudi, ko'ylak",
     "10:00", "22:00", "Yoshlar uchun zamonaviy kundalik kiyim."),
    (1, "f1-a3", "techpoint", "TechPoint", "texnika", "smartfon, noutbuk, naushnik, zaryadka, g'ilof",
     "10:00", "22:00", "Smartfonlar, noutbuklar va aksessuarlar; ta'mirlash xizmati."),
    (1, "f1-a4", "kofe-burchak", "Kofe Burchak", "kafe", "kofe, choy, desert, sendvich",
     "09:00", "23:30", "Savdo markazi kirishidagi qahvaxona."),
    (1, "f1-a5", "gulzor", "Gulzor", "sovga", "gul, guldasta, sovg'a qutisi, otkritka",
     "09:00", "22:00", "Tirik gullar va tayyor sovg'a to'plamlari."),
    (1, "f1-a6", "lola-beauty", "Lola Beauty", "gozallik", "atir, pomada, krem, teri parvarishi",
     "10:00", "22:00", "Kosmetika va parfyumeriya, maslahatchi yordamida tanlash."),
    (1, "f1-a7", "charm-bags", "Charm Bags", "sumka", "sumka, ryukzak, hamyon, kamar",
     "10:00", "22:00", "Ayollar va erkaklar sumkalari, ryukzaklar, charm aksessuarlar."),
    (2, "f2-b1", "mini-olam", "Mini Olam", "bolalar", "o'yinchoq, konstruktor, bolalar kiyimi, kolyaska",
     "10:00", "21:00", "O'yinchoqlar va 0–12 yosh uchun kiyim."),
    (2, "f2-b2", "classic-men", "Classic Men", "kiyim", "kostyum, ko'ylak, galstuk, palto",
     "10:00", "22:00", "Erkaklar klassik kiyimi: kostyumlar, ko'ylaklar, paltolar."),
    (2, "f2-b3", "sport-step", "Sport Step", "oyoq-kiyim", "krossovka, futbol butsi, sport kiyim",
     "10:00", "22:00", "Sport poyabzali va kiyimi: yugurish, futbol, zal."),
    (2, "f2-b4", "gadget-uy", "Gadget Uy", "texnika", "aqlli soat, planshet, kolonka, o'yin pristavkasi",
     "10:00", "22:00", "Aqlli qurilmalar va o'yin texnikasi."),
    (2, "f2-b5", "milliy-taom", "Milliy Taom", "kafe", "osh, somsa, lag'mon, shashlik, choy",
     "10:00", "23:00", "Food-court dagi milliy taomlar oshxonasi."),
    (2, "f2-b6", "atir-dunyosi", "Atir Dunyosi", "gozallik", "atir, parfyum, sovg'a to'plami",
     "10:00", "22:00", "Ayollar va erkaklar atirlari, sovg'a to'plamlari."),
    (2, "f2-b7", "kichkintoy", "Kichkintoy", "bolalar", "bolalar kiyimi, poyabzal, maktab formasi",
     "10:00", "21:00", "Bolalar kiyimi va maktab formasi."),
]


# Own demo photo for the second store of a category (and for Gulzor, a flower shop in "gifts"), so two stores of
# one category never show the same picture. The others use their category's photo. Credits: static/img/CREDITS.md
STORE_PHOTOS = {"classic-men", "sport-step", "gadget-uy", "milliy-taom", "atir-dunyosi", "kichkintoy", "gulzor"}


def build():
    out = [{"model": "stores.floor", "pk": n, "fields": {"number": n, "name": f"{n}-qavat", "name_ru": RU.FLOORS_RU[n], "svg": f"floors/floor-{n}.svg"}}
           for n in (1, 2)]
    cat_pk = {}
    for i, (slug, uz, ru, icon, syn) in enumerate(CATEGORIES, 1):
        cat_pk[slug] = i
        out.append({"model": "stores.category", "pk": i, "fields": {
            "slug": slug, "name_uz": uz, "name_ru": ru, "icon": icon, "synonyms": syn, "order": i}})
    for i, (floor, zone, slug, name, cat, sells, op, cl, desc) in enumerate(STORES, 1):
        out.append({"model": "stores.store", "pk": i, "fields": {
            "slug": slug, "name": name, "floor": floor, "category": cat_pk[cat], "description_uz": desc,
            "description_ru": RU.STORES_RU[slug][0], "sells": sells, "sells_ru": RU.STORES_RU[slug][1], "zone_id": zone, "phone": f"+998 71 000 {floor:02d} {i:02d}",
            "telegram": "GoodBuyMallBot", "opens_at": op + ":00", "closes_at": cl + ":00", "photo": f"img/store/{slug}.webp" if slug in STORE_PHOTOS else "",
            "is_active": True, "updated_at": "2026-12-16T00:00:00Z"}})
    return out


if __name__ == "__main__":
    path = Path(__file__).with_name("demo.json")
    path.write_text(json.dumps(build(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{path.name}: {len(build())} objects")
