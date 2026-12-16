"""Russian texts for the demo mall (F9): floor names, store descriptions and "what it sells".

The live database got its stores from fixtures/demo.json before these columns were filled, and seed_demo
never reloads a filled table, so this fills them once. Only EMPTY fields are filled: a text the admin has
written is kept. A fresh database gets the same texts from demo.json (stores/fixtures/make_demo.py).
DEMO DATA: invented, like the Uzbek texts.
"""
from django.db import migrations

FLOORS_RU = {1: "1-й этаж", 2: "2-й этаж"}

# slug: (description_ru, sells_ru)
STORES_RU = {
    "nova-shoes": ("Повседневная и спортивная обувь: от кроссовок до классических туфель.",
                   "кроссовки, туфли, сапоги, спортивная обувь, шлёпанцы"),
    "urban-look": ("Современная повседневная одежда для молодёжи.", "футболки, джинсы, куртки, худи, рубашки"),
    "techpoint": ("Смартфоны, ноутбуки и аксессуары; ремонт.", "смартфоны, ноутбуки, наушники, зарядки, чехлы"),
    "kofe-burchak": ("Кофейня у входа в торговый центр.", "кофе, чай, десерты, сэндвичи"),
    "gulzor": ("Живые цветы и готовые подарочные наборы.", "цветы, букеты, подарочные коробки, открытки"),
    "lola-beauty": ("Косметика и парфюмерия, подбор с консультантом.", "парфюм, помада, кремы, уход за кожей"),
    "charm-bags": ("Женские и мужские сумки, рюкзаки, кожаные аксессуары.", "сумки, рюкзаки, кошельки, ремни"),
    "mini-olam": ("Игрушки и одежда для детей от 0 до 12 лет.", "игрушки, конструкторы, детская одежда, коляски"),
    "classic-men": ("Мужская классическая одежда: костюмы, рубашки, пальто.", "костюмы, рубашки, галстуки, пальто"),
    "sport-step": ("Спортивная обувь и одежда: бег, футбол, зал.", "кроссовки, бутсы, спортивная одежда"),
    "gadget-uy": ("Умные устройства и игровая техника.", "умные часы, планшеты, колонки, игровые приставки"),
    "milliy-taom": ("Национальная кухня на фуд-корте.", "плов, самса, лагман, шашлык, чай"),
    "atir-dunyosi": ("Женская и мужская парфюмерия, подарочные наборы.", "парфюм, духи, подарочные наборы"),
    "kichkintoy": ("Детская одежда и школьная форма.", "детская одежда, обувь, школьная форма"),
}


def fill(apps, schema_editor):
    Floor = apps.get_model("stores", "Floor")
    Store = apps.get_model("stores", "Store")
    for number, name in FLOORS_RU.items():
        Floor.objects.filter(number=number, name_ru="").update(name_ru=name)
    for slug, (description, sells) in STORES_RU.items():
        Store.objects.filter(slug=slug, description_ru="").update(description_ru=description)
        Store.objects.filter(slug=slug, sells_ru="").update(sells_ru=sells)


class Migration(migrations.Migration):
    dependencies = [("stores", "0003_floor_name_ru_store_sells_ru")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
