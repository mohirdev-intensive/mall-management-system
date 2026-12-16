<h1 align="center">GoodBuy</h1>

<p align="center">
  Savdo markazi portali: kerakli do'konni toping va qavat xaritasida ko'ring — saytda va Telegramda.<br>
  <sub>Versiya 0.1.0 · mobil veb + Telegram Mini App · Django · HTMX · PostgreSQL</sub>
</p>

<p align="center"><a href="https://goodbuy-kzdm.onrender.com"><b>Live demo</b></a> (Render free: 15 daqiqa ishlatilmasa uxlaydi, birinchi ochilish sekin) · Telegram: <a href="https://t.me/GoodBuyMallBot">@GoodBuyMallBot</a> · <a href="#part-2-for-engineers">For engineers</a></p>

> **Holat (2026-12-16):** 0.1.0 — qidiruv, katalog, kartochka va qavat xaritasi jonli saytda ishlaydi.
> Demo savdo markazi va do'konlar o'ylab topilgan; rasmlar Unsplash ([mualliflar](static/img/CREDITS.md)).

---

# Part 1: the product

## Muammo

Savdo markaziga kelgan xaridor kerakli do'kon qaysi qavatda, hozir ochiqmi va qanday aksiya borligini bilmaydi.
Ma'lumot Instagram, Telegram kanallari va eski saytlar orasida tarqoq; Toshkentdagi ba'zi markazlarning sayti umuman ishlamaydi
([RESEARCH.md](docs/RESEARCH.md) §1).

GoodBuy — bitta ishonchli manba: do'konni nomi yoki "nima sotadi" bo'yicha (ruscha "obuv" ham) topadi, kartochkasini
ko'rsatadi va qavat xaritasida qizil bilan belgilaydi. Xuddi shu ilova Telegram bot ichida Mini App bo'lib ochiladi.

<table>
<tr>
<td width="25%"><img src="docs/readme/home.jpg" alt="Bosh sahifa: savdo markazi rasmi, qidiruv va kategoriya plitkalari"></td>
<td width="25%"><img src="docs/readme/search.jpg" alt="Qidiruv: 'obuv' so'zi bo'yicha 2 ta oyoq kiyim do'koni"></td>
<td width="25%"><img src="docs/readme/card.jpg" alt="Nova Shoes kartochkasi: hozir ochiq, qo'ng'iroq, Telegram, xaritada ko'rish"></td>
<td width="25%"><img src="docs/readme/map.jpg" alt="1-qavat xaritasi: Nova Shoes qizil bilan belgilangan"></td>
</tr>
<tr><td>Bosh sahifa</td><td>Qidiruv</td><td>Kartochka</td><td>Xarita</td></tr>
</table>

## Kategoriya yoki qidiruv bilan toping

Bosh sahifada 8 ta kategoriya rasm bilan turadi: do'kon nomini bilmagan xaridor bitta bosishda kerakli turdagi do'konlarga
o'tadi. Qidiruv yozish paytida natija beradi va ruscha so'zlarni ("obuv", "kosmetika", "detskiy"), kirill yozuvini
va kichik xatolarni tushunadi. Hech narsa topilmasa, kategoriyalar taklif qilinadi.

## Kartochka: hozir ochiqmi, qanday bog'lanish

Kartochka do'kon qavatini, ish vaqtini va **hozir ochiq yoki yopiqligini** ko'rsatadi. Bir bosishda qo'ng'iroq qilish,
Telegram'da yozish, havolani ulashish yoki xaritada ko'rish mumkin.

## Qavat xaritasida qizil belgi

Xarita do'konni qizil bilan belgilaydi va unga yaqinlashtiradi. Telefonda ikki barmoq bilan kattalashtiriladi,
boshqa do'konni bosish uning kartochkasini ochadi. 2 ta qavat, 14 ta do'kon.

## Keyingi versiyalar

0.2.0 — aksiyalar, botning to'liq menyusi, o'zbek (lotin/kirill) va rus tillari, SEO.
0.3.0 — admin panel, o'zgarishlar jurnali, analitika, xavfsizlik. Reja: [docs/STAGES.md](docs/STAGES.md).

## Dizayn

Mockup: [docs/design/mockup.html](docs/design/mockup.html) — 6 ta ekran (bosh sahifa, qidiruv, kartochka, xarita,
aksiyalar, bot), to'q ko'k palitra, Telegram yorug' va qorong'i rejimi, 3 ta logo varianti.
Logo: [docs/design/logo.svg](docs/design/logo.svg) (`python docs/design/make_logos.py` bilan qayta yasaladi).
Bosh sahifa banneri: 3 variant [docs/design/banners.html](docs/design/banners.html) da, tanlangani — 1 «Xarita» (`python docs/design/make_banners.py`).
Shrift Manrope bilan ko'rish uchun lokal serverda oching: `python -m http.server 8765 --directory docs/design`.

---

# Part 2: for engineers

## How it fits together

- **Django ilova** (`goodbuy/` sozlamalar, `stores/` sahifalar, `bot/` Telegram webhook va `setup_bot` buyrug'i; `promos/`, `analytics/` keyingi bosqichlarda)
- **PostgreSQL** (Neon): do'konlar, qavatlar, aksiyalar; qidiruv uchun `pg_trgm`
- **Qidiruv** (`stores/search.py`): kirill→lotin, ruscha sinonimlar, `pg_trgm` bilan xatoga chidamli
- **Xarita**: inline SVG + `svg-pan-zoom` + telefon uchun pinch
- **Hosting**: Render free + Neon (`render.yaml`, `build.sh`); birinchi ochilish kechikishi o'lchanadi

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

Render free + Neon, `main` ga push → avtomatik deploy. Qadamlar va rollback: [`docs/DEPLOY.md`](docs/DEPLOY.md).

## Docs

[PRD](docs/PRD.md) · [Research](docs/RESEARCH.md) · [Architecture](docs/ARCHITECTURE.md) · [Stages](docs/STAGES.md) · [Decisions](docs/decisions.md) · [Open questions](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [Plan](PLAN.md)

<sub>Built with the Mohirdev end-to-end template, see <a href="guide/README.md">guide/README.md</a>.</sub>
