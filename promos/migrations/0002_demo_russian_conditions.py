"""Russian conditions for the demo promotions (F9). Matched by the Uzbek title; only empty fields are filled,
so a text the admin has written is kept. A fresh database gets them from promos/demo.py. DEMO DATA."""
from django.db import migrations

CONDITIONS_RU = {
    "Yangi yil yarmarkasi": "Праздничные скидки и подарки на всех этажах. Каждый день в 18:00 — концерт на 1-м этаже.",
    "Krossovkalarga −20%": "Скидка 20% на все спортивные кроссовки. Не суммируется с другими акциями.",
    "Ikkinchi kofe — bepul": "Каждый день с 09:00 до 12:00: при покупке двух кофе второй — бесплатно.",
    "Naushniklarga −15%": "Покупателям смартфона — беспроводные наушники на 15% дешевле.",
    "Uchinchi o'yinchoq — sovg'a": "При покупке трёх игрушек самая дешёвая — бесплатно.",
    "Kuzgi parvarish to'plami": "Скидка 25% на наборы для ухода за кожей. Акция завершена — её видит администратор, "
                                "но не покупатель.",
}


def fill(apps, schema_editor):
    Promotion = apps.get_model("promos", "Promotion")
    for title, conditions in CONDITIONS_RU.items():
        Promotion.objects.filter(title_uz=title, conditions_ru="").update(conditions_ru=conditions)


class Migration(migrations.Migration):
    dependencies = [("promos", "0001_initial")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
