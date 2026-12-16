# GoodBuy — loyiha rejasi

> Bir sahifada: loyiha nima, qanday reja, hozirgacha nima qilindi, keyin nima.
> Bu xulosa. Batafsil manbalar: `docs/PRD.md`, `TODOS.md`, `docs/decisions.md`, `docs/OPEN_QUESTIONS.md`.
> Ular o'zgarsa, shu fayl ham yangilanadi. Oxirgi yangilanish: 2026-12-16 (0.1.0 relizi).

**Tanlangan stack** (2026-12-15): Django + HTMX (+ kerak bo'lsa Alpine.js) + PostgreSQL (Neon), bot — Django ichida webhook, xarita — SVG + svg-pan-zoom.
**Hosting:** Render free + Neon (Koyeb bepul tarifi yopilgani uchun almashtirildi, 2026-12-15); deploy dan keyin cold start o'lchanadi — sezilarli bo'lsa, topshirishdan oldin Railway Hobby (~$5/oy).

## Loyiha
**GoodBuy** — o'ylab topilgan savdo markazi uchun mobile-first veb-ilova va Telegram Mini App.
Xaridor do'konni 30 soniyada topib, uni qavat xaritasida qizil bilan ko'radi. Shior: *Find It. Love It. Buy It.*
Asos: `projects/mall-portal/inputs/` (buyurtmachining 3 ta ovozli xabari va TZ).

- **Muddat:** 2026-12-15 — 2026-12-26 (12 kun, kuniga 7–8 soat)
- **Byudjet:** faqat bepul vositalar va hosting
- **Demo:** 1–2 qavat, 10–15 o'ylab topilgan do'kon
- **Dasturchining o'rganish maqsadi:** deploy

## Fazalar
| # | Faza | Natija | Holat | Sana |
|---|---|---|---|---|
| 1 | Brainstorm | `docs/brainstorm/01–03`, `OPEN_QUESTIONS.md`, PRD 0.3 | ✅ tugadi | 15-dek |
| 2 | Research | `docs/RESEARCH.md` (manbalar bilan) | ✅ tugadi | 15-dek |
| 3 | Rejalashtirish | `ARCHITECTURE.md`, `STAGES.md`, decisions, README, HTML mockup | ✅ tasdiqlandi (2026-12-15) | 15-dek |
| 4 | Qurish | v0.0.1 → v0.1.0 → v0.2.0 → v0.3.0 | ⏳ 0.0.1 va 0.1.0 tayyor; keyingisi 0.2.0 | 15–25-dek |
| 5 | Deploy | Har versiya deploy qilinadi; `DEPLOY.md` | ⏳ Render da jonli (0.1.0) | har versiyada |
| 6 | Xulosa | `PORTFOLIO.md`, `PROGRESS.md`, demo video | — | 26-dek |

## Versiyalar (PRD §9)
| Versiya | Nomi | Ichida | Sana |
|---|---|---|---|
| 0.1.0 | Topish va ko'rsatish | Bosh sahifa, katalog, qidiruv (ruscha so'zlar bilan), kartochka, qavat xaritasi (qizil, zoom), bot + Mini App | ✅ 16-dek |
| 0.2.0 | Aksiyalar va Telegram | Aksiyalar, botning to'liq menyusi, 3 til, SEO | 21–22-dek |
| 0.3.0 | Boshqaruv | Admin panel, admin kirishi, audit, sodda analitika, xavfsizlik, maxfiylik | 23–25-dek |

Har versiya: alohida ishlaydi, deploy qilinadi, bot orqali ochiladi, `VERSION` + `CHANGELOG` + git tag.
**Zaxira** (vaqt yetmasa): bot menyusi faqat Mini App sahifalarini ochadi; ruscha interfeys keyinga.
**MVP dan keyin:** ijarachi kabineti, 4 ta rol, 2FA, CSV import, to'lov, marketplace, QR navigatsiya.

## Hozirgacha qilinganlar
| Sana | Nima | Commit |
|---|---|---|
| 2026-12-14 | Repodagi barcha fayllar o'qildi va tahlil qilindi | — |
| 2026-12-15 | Security hook Windows'da ishlamasdi (`python3` yo'q) — tuzatildi | `a5c209b` |
| 2026-12-15 | Brainstorm 01–02, birinchi qarorlar, ochiq savollar | `75afea0` |
| 2026-12-15 | Hook skriptlari stdin ni UTF-8 sifatida o'qiydi (prompt log buzilmasin) | `f0162d3` |
| 2026-12-15 | PRD 0.3: TZ MVP, 3 versiya, 12 kun, 4 ta qisqartirish | `0913844` |
| 2026-12-15 | Mentor buyruqlari AGENTS.md §8 ga yo'naltirildi | `2e4b108` |
| 2026-12-15 | Faza 1 yopildi, PRD tasdiqlandi | `116e6d3` |
| 2026-12-15 | PLAN.md qo'shildi | `5e7c98c` |
| 2026-12-15 | Faza 2: RESEARCH.md — 7 ta o'xshash loyiha, 3 ta stack, bepul hosting limitlari, tavsiya | `86a025d` |
| 2026-12-15 | RESEARCH.md 2-qism: 4 ta Toshkent markazi (TCM da xarita bor — xulosa tuzatildi), Alpine.js, bot jarayoni, always-on hosting, webhook qayta yuborish | `9c155c8` |
| 2026-12-15 | Research tasdiqlandi; stack va hosting qarorlari | `18b82a1` |
| 2026-12-15 | Faza 3: ARCHITECTURE.md, STAGES.md (Stage 1a = 0.0.1 qo'shildi), mockup (2 palitra × yorug'/qorong'i), README | Faza 3 commitlari |
| 2026-12-15 | Palitra B tanlandi; Manrope shrifti loyiha ichida; 3 ta logo varianti, 2-variant (xarita belgisi) tanlandi | Faza 3 commitlari |
| 2026-12-15 | Stage 1a: Django skeleti, Render + Neon deploy, bot → Mini App, 0.0.1 | `v0.0.1` |
| 2026-12-16 | Modellar, demo ma'lumot (2 qavat, 14 do'kon), qidiruv (ruscha, kirill, xatolar) | `659e072`–`0b30393` |
| 2026-12-16 | Katalog + HTMX qidiruv, kartochka amallari, qavat xaritasi (qizil, zoom, pinch) | `af16d49`–`46758af` |
| 2026-12-16 | Bosh sahifa rasmlar va kategoriyalar bilan; Lighthouse mobil 93/100/100/100 | `054f1eb` |
| 2026-12-16 | 0.1.0 relizi: VERSION, CHANGELOG, README skrinshotlari | `v0.1.0` |

## Faza 2 — Research rejasi (bajarildi, natija: `docs/RESEARCH.md`)
**Maqsad:** stack va yechimlarni taklif qilishdan oldin faktlarni yig'ish. Har bir fakt manba havolasi va tekshirilgan sana bilan.
**Vaqt:** ~4–5 soat, 2026-12-15. **Natija:** `docs/RESEARCH.md`.

1. **O'xshash loyihalar (kamida 5 ta):** Toshkentdagi savdo markazlari saytlari va xalqaro portallar (interaktiv xarita, do'kon katalogi, aksiyalar). Har birida: nimasi yaxshi, nimasi yomon, nimani olamiz.
2. **Qavat xaritasi:** SVG + zoom usullari (oddiy SVG, pan-zoom kutubxonalari, Leaflet), telefonda pinch-zoom va bosish, do'konni qizil bilan ajratish.
3. **Qidiruv:** ruscha so'zlar ("obuv"), lotin ↔ kirill, xatoga chidamli qidiruv — tayyor kutubxona yoki o'zimiz yozamizmi.
4. **Telegram:** Mini App talablari (HTTPS, BotFather sozlamasi, ma'lumotni serverda tekshirish), bot uchun webhook va polling farqi.
5. **Stack (2–3 variant):** frontend, backend, database, rasm saqlash; jadvalda afzallik, kamchilik, o'rganish qiyinligi.
6. **Bepul hosting:** sayt, bot va database uchun hozirgi bepul limitlar (uxlab qolish, so'rovlar soni, hajm).
7. **Tavsiya:** faktlardan alohida, AI ning fikri sifatida. Yakuniy tanlovni Faza 3 da dasturchi qiladi.

**Qanday:** web search; asosiy manbalar — rasmiy hujjatlar va narx sahifalari, bloglar faqat qo'shimcha.
AI qaysi manbaga nega ishonganini tushuntiradi; yangi tushunchalar `ai-log/LEARNING.md` ga yoziladi.

**Tayyor mezoni** (`guide/02-research.md`): ≥5 o'xshash loyiha havola bilan, ≥2 stack solishtirilgan,
har faktda manba va sana, tavsiya faktlardan alohida.
