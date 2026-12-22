# Rivojlanish bosqichlari (Stages)

> Faza 3 da tuzildi (2026-12-15). Asos: `PRD.md` 0.3 §9, `ARCHITECTURE.md`. Muddat: 2026-12-26, kuniga 7–8 soat.
> Har bosqich oxirida: deploy → bot orqali ochib tekshirish → `VERSION` + `CHANGELOG` + `docs_check.py` + git tag.
> Har kichik qadamdan keyin commit (AGENTS.md §7).

| Stage | Versiya | Nomi | Sana | PRD |
|---|---|---|---|---|
| 1a | 0.0.1 | Skelet, birinchi deploy, bot + Mini App | 17-dek | F6 |
| 1b | 0.1.0 | Topish va ko'rsatish | 18–20-dek | F1–F5 |
| 2 | 0.2.0 | Aksiyalar va Telegram | 21–22-dek | F7–F10 |
| 3 | 0.3.0 | Boshqaruv | 23–25-dek | F11, F12, F14–F17 |
| — | — | Yakun: README, DEPLOY, PORTFOLIO, video | 26-dek | — |

Nega 1a alohida: PRD dagi v0.1.0 4 kunlik, AGENTS.md esa bosqichni 1–3 kun deydi. Eng xavfli qism (birinchi deploy,
webhook, cold start o'lchovi) birinchi kuniyoq tekshiriladi. 0.0.1 — SemVer da 0.x davri, PRD dagi 3 ta versiya raqamlari o'zgarmaydi.

## Stage 1a — Skelet, birinchi deploy, bot · 0.0.1
**Maqsad:** bo'sh, lekin internetda ishlaydigan GoodBuy: sayt ochiladi, bot `/start` ga javob beradi va Mini App ni ochadi.
**Vazifalar:**
- [x] Django 6.1 loyiha, `stores` va `bot` ilovalari, `requirements.txt`, `.env.example`
- [x] Settings `.env` dan; `DEBUG=False` productionda; WhiteNoise
- [x] `base.html` + bosh sahifa skeleti (GoodBuy, shior, manzil, ish vaqti) — tanlangan palitra bilan
- [x] `/health/` → `200` va versiya
- [x] Neon da database, lokal Postgres yoki Neon branch bilan ishlash
- [x] Render ga deploy (GitHub dan, `render.yaml` Blueprint) — `docs/DEPLOY.md`
- [x] BotFather da bot; `setWebhook` + `secret_token`; `/start` → salom + "GoodBuy ni ochish" (web_app tugma); menyu tugmasi
- [x] `docs/DEPLOY.md` 1-versiya: qadamlar va rollback (oldingi deploy ga qaytish)
- [x] Cold start o'lchovi boshlanadi: sayt va bot `/start`, ≥1 soat kutib, 3 marta
**Testlar:** `/health/` 200; webhook noto'g'ri `secret_token` bilan → 403; to'g'ri bilan → 200.
**Tayyor (Definition of Done):**
- [x] Jonli havola ochiladi; bot Telegramda GoodBuy ni ochadi
- [x] Testlar o'tadi; repoda sir yo'q
- [x] VERSION = 0.0.1, CHANGELOG, `git tag -a v0.0.1`

## Stage 1b — Topish va ko'rsatish · 0.1.0
**Maqsad:** xaridor do'konni topadi, kartochkasini ko'radi va xaritada qizil bilan ko'radi.
**Vazifalar:**
- [x] Modellar: Floor, Category (sinonimlar), Store (`zone_id`, ish vaqti); migratsiya + `pg_trgm`
- [x] Demo ma'lumot: 2 qavat, 10–15 o'ylab topilgan do'kon (`fixtures/demo.json`)
- [x] Katalog: kategoriya va qavat filtri (F2)
- [x] Qidiruv: normalize + ruscha sinonimlar + kirill→lotin + pg_trgm; HTMX bilan natija (F3)
- [x] Kartochka: "hozir ochiq/yopiq", qo'ng'iroq, Telegram, ulashish, "Xaritada ko'rish" (F4)
- [x] Qavat SVG lari (2 ta), `map.js`: svg-pan-zoom, qavat almashtirish, zona qizil, zonani bosish → kartochka (F5)
- [x] Bosh sahifa to'liq: hero, qidiruv, kategoriyalar (F1)
- [x] Mockup dagi dizayn tizimi (palitra, yorug'/qorong'i, Telegram ranglari)
**Testlar:** "obuv" → oyoq kiyim do'konlari; "кийим" = "kiyim"; noto'g'ri yozilgan nom topiladi; topilmadi holati;
filtr; ish vaqti chegaralari (yopilishdan 1 daqiqa oldin/keyin); har do'konning `zone_id` si SVG da bor.
**Tayyor:**
- [x] PRD F1–F5 qabul mezonlari bajarildi; telefonda (360 px) va Telegram ichida tekshirildi
- [x] Lighthouse mobil o'lchandi (maqsad ≥80)
- [x] VERSION = 0.1.0, CHANGELOG, README skrinshotlari, `git tag -a v0.1.0`

## Stage 2 — Aksiyalar va Telegram · 0.2.0
**Maqsad:** aksiyalar, botning to'liq menyusi, 3 til, SEO.
**Vazifalar:**
- [x] Promotion modeli, aksiyalar sahifasi, bosh sahifa bloki, muddati o'tgani ko'rinmaydi (F7) — 2-1 (model, admin, demo) va 2-2 (sahifa, bosh sahifa bloki, kartochka) bajarildi
- [x] Bot menyusi: Do'kon topish, Qavatlar xaritasi, Aksiyalar, Biz haqimizda, Manzil/ish vaqti, Bog'lanish, Til (F8) — **zaxira:** tugmalar Mini App sahifalarini ochadi
- [x] Tillar: o'zbek lotin (asosiy, prefikssiz) va rus (`/ru/`), sayt va bot; kirill faqat qidiruvda (TZ §6, PRD 0.4 F9)
- [x] SEO: `sitemap.xml`, meta, structured data (F10) — 2-6: robots.txt, sitemap (uz+ru, hreflang, x-default), canonical, og:image, JSON-LD ShoppingCenter + Store
- [x] Mini App `initData` serverda tekshirish (F16 qismi)
**Testlar:** muddati o'tgan aksiya chiqmaydi (sayt va bot); `initData` soxta/eski hash bilan rad etiladi; til almashtirish saqlanadi.
**Tayyor:** PRD F7–F10 mezonlari; VERSION = 0.2.0, CHANGELOG, `git tag -a v0.2.0`. — **bajarildi 2026-12-17** (jonli tekshiruv va Lighthouse: TODOS.md 2-7).

## Stage 3 — Boshqaruv · 0.3.0 ✅ 2026-12-21
**Maqsad:** admin ma'lumotni o'zi yangilaydi; minimal analitika va xavfsizlik.
**Vazifalar:**
- [x] Django admin: do'konlar, qavatlar (zona ↔ do'kon), kategoriyalar, aksiyalar (F11); faqat staff (F12) — 3-1: zona bo'sh zonalar ro'yxatidan, `Store.clean()` zonani qavat rejasida tekshiradi. har qavatda bitta bo'sh joy (f1-a8, f2-b8), xaritada "Ijaraga"
- [x] Admin rasmlari — 3-6: do'kon va aksiyada "Rasm yuklash", WebP ga kichraytiriladi, Neon Object Storage'da (Cloudinary O'zbekistonda ishlamaydi; RESEARCH.md §3.6)
- [x] Audit: `LogEntry` admin da ko'rinadi (F14) — 3-3: "Jurnal yozuvlari" sahifasi, faqat o'qish, faqat superuser
- [x] Event yozish (qidiruv, kartochka, aksiya, aloqa) + kunlik hisobot sahifasi (F15) — 3-4: `analytics` ilovasi, beacon `/e/`, admin'da "Statistika" (kunlar, top-10)
- [x] Login rate limiting (F16); maxfiylik siyosati sahifasi (F17) — 3-2: login rate limit bajarildi (manzil+login 5, manzil 20, 15 daq., 429); F17 bajarildi: /privacy/, bot /delete, chat ID 12 oy
- [x] Ijara bo'limi (F18, dasturchi so'rovi): /rent/, xaritada bosiladigan bo'sh joylar, botda "🏢 Ijara"
- [x] Mustaqil review: auth, webhook, initData (AGENTS.md §7) — 2026-12-20: 0 jiddiy, 2 o'rta, 7 past; 7 tasi tuzatildi
- [ ] F13a (oxirgi, zaxira) — 0.3.0 ga kirmadi (2026-12-21), Yakun'dan oldin vaqt qolsa: ijarachi Telegram ID ↔ do'kon; botda aksiya yuborish → "kutilmoqda" → admin tasdiqlaydi
**Testlar:** bog'lanmagan foydalanuvchi aksiya yubora olmaydi; tasdiqlanmagan aksiya ko'rinmaydi; staff bo'lmagan foydalanuvchi admin ga kira olmaydi; ko'p urinish bloklanadi; event yoziladi; hisobot to'g'ri sanaydi.
**Tayyor:** PRD F11–F17 (+ F13a, agar vaqt yetsa) mezonlari; VERSION = 0.3.0, CHANGELOG, `git tag -a v0.3.0`.

## Yakun — 26-dek
- [x] Cold start natijasi bo'yicha qaror — Render free qoladi (2026-12-20); README da "birinchi ochilish ~40 s" yozildi (0.3.0)
- [x] README (jonli havola, skrinshotlar), `docs/DEPLOY.md` (rollback bilan)
- [x] `PORTFOLIO.md` (dasturchi o'zi), `ai-log/PROGRESS.md`, demo video (2026-12-22)
- [x] Repo public, SUBMISSION.md tekshiruv ro'yxati
