<h1 align="center">GoodBuy</h1>

<p align="center">
  Savdo markazi portali: kerakli do'konni toping, qavat xaritasida ko'ring, aksiyalarni biling — saytda va Telegramda.<br>
  <sub>Versiya 0.0.0 (rejalashtirish) · mobil veb + Telegram Mini App · Django · HTMX · PostgreSQL</sub>
</p>

<p align="center"><b>Live demo:</b> <a href="https://goodbuy-kzdm.onrender.com">goodbuy-kzdm.onrender.com</a> (Render free: 15 daqiqa ishlatilmasa uxlaydi, birinchi ochilish ~1 daqiqa) · Telegram bot: Stage 1a · <a href="#part-2-for-engineers">For engineers</a></p>

> **Holat (2026-12-15):** Faza 4, Stage 1a — Django skeleti, bosh sahifa, `/health/` va bot webhook i lokal ishlaydi; birinchi deploy hali qilinmagan.
> Demo savdo markazi va do'konlar o'ylab topilgan.

---

# Part 1: the product

## Muammo

Savdo markaziga kelgan xaridor kerakli do'kon qaysi qavatda, hozir ochiqmi va qanday aksiya borligini bilmaydi.
Ma'lumot Instagram, Telegram kanallari va eski saytlar orasida tarqoq; Toshkentdagi ba'zi markazlarning sayti umuman ishlamaydi
([RESEARCH.md](docs/RESEARCH.md) §1).

GoodBuy — bitta ishonchli manba: do'konni nomi yoki "nima sotadi" bo'yicha (ruscha "obuv" ham) topadi, kartochkasini
ko'rsatadi va qavat xaritasida qizil bilan belgilaydi. Xuddi shu ilova Telegram bot ichida Mini App bo'lib ochiladi.

## Rejadagi imkoniyatlar

| Versiya | Nima beradi |
|---|---|
| 0.1.0 | Qidiruv, katalog, do'kon kartochkasi, qavat xaritasi (zoom, qizil belgi), Telegram bot → Mini App |
| 0.2.0 | Aksiyalar, botning to'liq menyusi, o'zbek (lotin/kirill) va rus tillari, SEO |
| 0.3.0 | Admin panel, o'zgarishlar jurnali, oddiy analitika, xavfsizlik |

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
- **Xarita**: inline SVG + `svg-pan-zoom`
- **Hosting**: Render free + Neon (`render.yaml`, `build.sh`); birinchi ochilish kechikishi o'lchanadi

Batafsil: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## Run it locally

Needs Python 3.13. On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py runserver
```

Open http://127.0.0.1:8000 (health check: `/health/`). Tests: `.venv\Scripts\python manage.py test`.
On macOS/Linux use `.venv/bin/python` and `cp`.

## Deploy

Render free + Neon, `main` ga push → avtomatik deploy. Qadamlar va rollback: [`docs/DEPLOY.md`](docs/DEPLOY.md).

## Docs

[PRD](docs/PRD.md) · [Research](docs/RESEARCH.md) · [Architecture](docs/ARCHITECTURE.md) · [Stages](docs/STAGES.md) · [Decisions](docs/decisions.md) · [Open questions](docs/OPEN_QUESTIONS.md) · [Changelog](CHANGELOG.md) · [Plan](PLAN.md)

<sub>Built with the Mohirdev end-to-end template, see <a href="guide/README.md">guide/README.md</a>.</sub>
