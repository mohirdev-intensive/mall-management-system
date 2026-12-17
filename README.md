<h1 align="center">GoodBuy</h1>

<p align="center">
  Savdo markazi portali: kerakli do'konni toping, aksiyalarni ko'ring va do'konni qavat xaritasida toping — saytda va Telegramda.<br>
  <sub>Versiya 0.2.0 · mobil veb + noutbuk + Telegram Mini App · o'zbek va rus tilida · Django · HTMX · PostgreSQL</sub>
</p>

<p align="center"><a href="https://goodbuy-kzdm.onrender.com"><b>Live demo</b></a> (Render free: 15 daqiqa ishlatilmasa uxlaydi, birinchi ochilish sekin) · Telegram: <a href="https://t.me/GoodBuyMallBot">@GoodBuyMallBot</a> · <a href="#part-2-for-engineers">For engineers</a></p>

> **Holat (2026-12-17):** 0.2.0 — qidiruv, katalog, do'kon sahifasi, qavat xaritasi, aksiyalar, botning to'liq menyusi,
> o'zbek va rus tillari, SEO jonli saytda ishlaydi. Lighthouse mobil: 96–99 / 96–100 / 100 / 100.
> Demo savdo markazi va do'konlar o'ylab topilgan; rasmlar Unsplash ([mualliflar](static/img/CREDITS.md)).

---

# Part 1: the product

## Muammo

Savdo markaziga kelgan xaridor kerakli do'kon qaysi qavatda, hozir ochiqmi va qanday aksiya borligini bilmaydi.
Ma'lumot Instagram, Telegram kanallari va eski saytlar orasida tarqoq; Toshkentdagi ba'zi markazlarning sayti umuman ishlamaydi
([RESEARCH.md](docs/RESEARCH.md) §1).

GoodBuy — bitta ishonchli manba: do'konni nomi yoki "nima sotadi" bo'yicha (ruscha "obuv" ham) topadi, kartochkasini
ko'rsatadi, kirishdan do'kongacha yo'lni qavat xaritasida chizadi va amaldagi aksiyalarni bir joyda yig'adi.
Xuddi shu ilova Telegram bot ichida Mini App bo'lib ochiladi.

<table>
<tr>
<td width="25%"><img src="docs/readme/home.jpg" alt="Bosh sahifa: savdo markazi rasmi, qidiruv va kategoriya plitkalari"></td>
<td width="25%"><img src="docs/readme/search.jpg" alt="Qidiruv: 'obuv' so'zi bo'yicha 2 ta oyoq kiyim do'koni"></td>
<td width="25%"><img src="docs/readme/card.jpg" alt="Nova Shoes sahifasi: aksiya, hozir ochiq, qo'ng'iroq, Telegram, xaritada ko'rish"></td>
<td width="25%"><img src="docs/readme/map.jpg" alt="1-qavat xaritasi: Nova Shoes qizil, kirish, eskalator va hojatxona belgilari, yo'l matni"></td>
</tr>
<tr><td>Bosh sahifa</td><td>Qidiruv</td><td>Do'kon sahifasi</td><td>Xarita</td></tr>
<tr>
<td><img src="docs/readme/promos.jpg" alt="Aksiyalar: savdo markazi yarmarkasi va do'kon aksiyalari, muddati bilan"></td>
<td><img src="docs/readme/card-ru.jpg" alt="Do'kon sahifasi rus tilida: Показать на карте, Позвонить, Акция"></td>
<td colspan="2"><img src="docs/readme/laptop.jpg" alt="Noutbukda bosh sahifa: menyu, qidiruvli katta rasm, hisoblagichli yarmarka lentasi, dumaloq kategoriyalar, aksiya kartalari"></td>
</tr>
<tr><td>Aksiyalar</td><td>Rus tilida</td><td colspan="2">Noutbukda</td></tr>
</table>

## Kategoriya yoki qidiruv bilan toping

Bosh sahifada 8 ta kategoriya rasm bilan turadi: do'kon nomini bilmagan xaridor bitta bosishda kerakli turdagi do'konlarga
o'tadi. Qidiruv yozish paytida natija beradi va ruscha so'zlarni ("obuv", "kosmetika", "detskiy"), kirill yozuvini
("кийим" = "kiyim") va kichik xatolarni tushunadi. Hech narsa topilmasa, kategoriyalar taklif qilinadi.

## Do'kon sahifasi: hozir ochiqmi, qanday bog'lanish

Sahifa do'kon qavatini, ish vaqtini va **hozir ochiq yoki yopiqligini** ko'rsatadi. Bir bosishda qo'ng'iroq qilish,
Telegram'da yozish, havolani ulashish yoki xaritada ko'rish mumkin. Do'konning amaldagi aksiyasi, foto tasmasi
(telefonda suriladi) va noutbukda "O'xshash va yaqin do'konlar" bor.

## Qavat xaritasi: kirishdan do'kongacha

Xarita butun qavatni ko'rsatadi, kerakli do'kon qizil bilan miltillaydi. Kirish, eskalator va hojatxona nomi bilan
belgilangan, ostida yo'l: "Kirish · 1-qavat → Eskalator → 2-qavat → do'kon". Telefonda ikki barmoq bilan
kattalashtiriladi, boshqa do'konni bosish uning sahifasini ochadi. 2 ta qavat, 14 ta do'kon.

## Aksiyalar

Savdo markazi va do'konlar aksiyalari sharti va muddati bilan; tugash sanasi o'tgani saytda ham, botda ham
avtomatik yashiriladi. Noutbukda butun bino aksiyasi tugashigacha qolgan vaqt bilan katta lentada chiqadi.

## Telegram bot va ikki til

[@GoodBuyMallBot](https://t.me/GoodBuyMallBot) menyusi: do'kon topish, qavatlar xaritasi, aksiyalar, biz haqimizda,
manzil va ish vaqti, bog'lanish, til. Tugmalar sayt sahifalarini Telegram ichida ochadi; Mini App foydalanuvchisi
serverda Telegram imzosi bilan tekshiriladi. Sayt va bot o'zbek (lotin) va rus tilida; ruscha sahifalar `/ru/` ostida,
botda tanlangan til eslab qolinadi.

## Qidiruv tizimlari va havola ko'rinishi

`sitemap.xml` (ikki tilda), `robots.txt`, har sahifada canonical va hreflang, do'kon va savdo markazi uchun JSON-LD.
Telegram'da ulashilgan havola rasm bilan chiqadi.

## Keyingi versiyalar

0.3.0 — admin panel (do'kon, qavat, aksiya, rasm yuklash), o'zgarishlar jurnali, analitika, login himoyasi,
maxfiylik siyosati. Reja: [docs/STAGES.md](docs/STAGES.md).

## Dizayn

Ranglar: krem, mis va siyoh (palitra C, 2026-12-17); noutbuk dizayni 3 ta maketdan tanlangan —
[docs/design/desktop-variants/](docs/design/desktop-variants/). Birinchi mockup (telefon ekranlari, logo variantlari):
[docs/design/mockup.html](docs/design/mockup.html).
Logo: [docs/design/logo.svg](docs/design/logo.svg) (`python docs/design/make_logos.py` bilan qayta yasaladi).
Bosh sahifadagi xarita banneri: `python docs/design/make_banners.py`.
Shrift Manrope bilan ko'rish uchun lokal serverda oching: `python -m http.server 8765 --directory docs/design`.

---

# Part 2: for engineers

## How it fits together

- **Django ilova** (`goodbuy/` sozlamalar, SEO, til; `stores/` sahifalar va xarita; `promos/` aksiyalar; `bot/` Telegram webhook, `setup_bot` buyrug'i va Mini App imzosini tekshirish; `analytics/` keyingi bosqichda)
- **PostgreSQL** (Neon): do'konlar, qavatlar, aksiyalar; qidiruv uchun `pg_trgm`
- **Qidiruv** (`stores/search.py`): kirill→lotin, ruscha sinonimlar, `pg_trgm` bilan xatoga chidamli
- **Xarita**: inline SVG + `svg-pan-zoom` + telefon uchun pinch
- **Tillar**: `i18n_patterns` (o'zbekcha prefikssiz, ruscha `/ru/`), tarjimalar `locale/ru/`, `scripts/i18n.py extract|compile|check`
- **Hosting**: Render free + Neon (`render.yaml`, `build.sh`); deploy faqat GitHub Actions testlari o'tgandan keyin; birinchi ochilish kechikishi o'lchanadi

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Run it locally

Needs Python 3.13. On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py seed_demo
.venv\Scripts\python manage.py runserver
```

Open http://127.0.0.1:8000 (health check: `/health/`). Tests: `.venv\Scripts\python manage.py test`.
On macOS/Linux use `.venv/bin/python` and `cp`.

## Deploy

Render free + Neon, `main` ga push → GitHub Actions testlari → o'tsa avtomatik deploy. Qadamlar va rollback: [`docs/DEPLOY.md`](docs/DEPLOY.md).

## Docs

[PRD](docs/PRD.md) · [Research](docs/RESEARCH.md) · [Architecture](docs/ARCHITECTURE.md) · [Stages](docs/STAGES.md) · [Decisions](docs/decisions.md) · [Open questions](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [Plan](PLAN.md)

<sub>Built with the Mohirdev end-to-end template, see <a href="guide/README.md">guide/README.md</a>.</sub>
