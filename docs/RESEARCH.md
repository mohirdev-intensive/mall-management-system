# Research

> Faza 2. Har bir fakt manba havolasi va tekshirilgan sana bilan. Faktlar (§1–§4) va fikr (§5) alohida.

- **Sana:** 2026-12-15 (barcha manbalar shu kuni tekshirildi)
- **Usul:** web search; rasmiy hujjat va narx sahifalari asosiy manba, bloglar va forumlar faqat qo'shimcha
  (ular "forum" / "3-tomon" deb belgilangan). Telegram Mini App sahifasi alohida o'qildi.
- **Cheklov:** ba'zi faktlar qidiruv natijasidagi parchalardan olingan, sahifa to'liq ochilmagan — ular
  **(tekshirilmagan)** deb belgilangan. Bepul limitlar tez o'zgaradi: Faza 3 da tanlangan xizmatning sahifasini qayta oching.

## 1. O'xshash loyihalar
| Loyiha | Havola | Nimasi yaxshi | Nimasi yomon | Biz nimani olamiz |
|---|---|---|---|---|
| Tashkent City Mall | [tcmall.uz](https://tcmall.uz) (manzil: [voyage.uz](https://voyage.uz/guides/guide-tashkent-city-mall/)) | Toshkentdagi eng yirik markazlardan, ~160 do'kon va 39 ovqatlanish joyi katalogi bor (voyage.uz, 2026-mart) | Qidiruvda qavat bo'yicha interaktiv xarita topilmadi (tekshirilmagan) | Mahalliy raqobatchi: xarita bilan ajralib chiqish imkoniyati |
| Samarqand Darvoza | [afisha.uz](https://www.afisha.uz/ru/places/samarqand-darvoza) | Ish vaqti, manzil, telefon 3-tomon saytlarida bor | Rasmiy sayt topilmadi; saytlarda ish vaqti bir-biriga zid (08:00 va 10:00) | **Muammo isboti:** xaridor ishonchli ma'lumotni bitta joyda topa olmaydi |
| The Dubai Mall | [thedubaimall.com/en/services](https://thedubaimall.com/en/services), [Emaar](https://www.emaar.com/en/dubai-mall) | Rasmiy sayt va ilovada interaktiv raqamli xarita, do'konga yo'l ko'rsatish | [App Store sharhlari](https://apps.apple.com/ae/app/the-dubai-mall/id430795858): ba'zan qavat xaritasi chiqmaydi, 3D xarita boshiga qaytib ketadi | Xarita ishonchliligi dizayndan muhimroq; 2D SVG yetarli |
| Westfield | [Westfield app](https://www.westfield.com.au/sydney/news/36mZZiUkATaJNqrLFhVOFk/plan-your-journey-with-westfield-plus-app) | Katalogdan do'konni tanlab, xaritada ko'rsatish; aksiyalar alohida bo'lim ([offers](https://www.westfield.com/en/united-states/gardenstateplaza/offers)) | Yo'l ko'rsatish faqat ilovada, mobil qurilmada | "Katalog → xaritada ko'rsatish" yo'li — bizning F4/F5 bilan bir xil |
| Mall of America | [mallofamerica.com](https://mallofamerica.com) ([sensory guide PDF](https://mallofamerica.com/sites/default/files/2026-03/MOA_SensoryGuide2026.pdf)) | Onlayn katalog + qavatlar bo'yicha xarita | Qavat xaritalari PDF ko'rinishida ham beriladi — mobilda noqulay | PDF emas, bosiladigan SVG |
| Yandex Maps "ichki xarita" | [Dubai Mall inside](https://maps.yango.com/org/179980830021/inside/), [Tashkent City Mall](https://yandex.com/maps/org/tashkent_city_mall/18967724419/) | Toshkentliklar allaqachon ishlatadi; ba'zi markazlarda qavat bo'yicha do'konlar | Savdo markazi o'z brendi, aksiyalari va kontentini boshqara olmaydi | Bizning qiymat: brend + aksiyalar + Telegram |
| Mappedin (tijoriy platforma) | [mappedin.com/pricing](https://mappedin.com/pricing) | Savdo markazlari uchun tayyor xarita va katalog | Narx so'rov bo'yicha, bino maydoniga qarab obuna; 3-tomon bahosi ~$165/xarita/oy ([FitGap](https://us.fitgap.com/products/003301/mappedin), tekshirilmagan) | Bepul byudjetga mos emas → xaritani o'zimiz SVG da qilamiz |

Xulosa (fakt asosida): Toshkentda brendli, xaritali va Telegramga ulangan portal topilmadi; xalqaro amaliyotda
"katalog → xaritada do'kon" yo'li standart.

## 2. Qiyin qismlar va ularni hal qilish usullari

### 2.1 Qavat xaritasi (SVG + zoom)
- **svg-pan-zoom** (v3.6.2): sichqoncha, touch va kod orqali pan/zoom; SVG `<img>` orqali yuklansa ishlamaydi —
  inline, `<object>` yoki `<embed>` kerak; qo'shimcha imo-ishoralar (pinch) uchun `customEventsHandler`.
  [GitHub](https://github.com/bumbu/svg-pan-zoom), [README](https://unpkg.com/svg-pan-zoom@3.6.2/README.md)
- **panzoom** (anvaka): DOM va SVG uchun umumiy, mobilga mos. [GitHub](https://www.github.com/anvaka/panzoom)
- **svg.panzoom.js**: `pinchZoom` standart yoqilgan, `oneFingerPan` bor (svg.js kerak). [GitHub](https://github.com/svgdotjs/svg.panzoom.js)
- Do'konni qizil qilish: har bir do'kon zonasi alohida `<path id="store-12">` — CSS klass bilan rang o'zgaradi
  (TZ §6 dagi "har bir zona store_id bilan" talabi shu). Bu usul — umumiy SVG/CSS bilimi, alohida manba yo'q.
- Topilmadi: qavat rejalari uchun maxsus qo'llanma (katta reja, yozuvlar, qatlamlar).

### 2.2 Qidiruv: nom, "nima sotadi", ruscha so'zlar, lotin ↔ kirill
- **PostgreSQL pg_trgm + Django**: `trigram_similar` va `trigram_word_similar` lookup'lari xatoga chidamli
  qidiruv beradi ("Middlesborough" → "Middlesbrough"); `django.contrib.postgres` va `TrigramExtension` migratsiyasi kerak;
  katta jadvalda GIN/GiST indeks kerak. [Django docs](https://docs.djangoproject.com/en/stable/ref/contrib/postgres/lookups/)
- **Lotin ↔ kirill**: [UzTransliterator](https://pypi.org/project/UzTransliterator) (MIT, ilmiy maqola bilan:
  [arXiv 2205.09578](https://arxiv.org/abs/2205.09578)), [alifbo](https://pypi.org/project/alifbo/) (yangi lotin alifbosi ham).
- **Ruscha so'zlar** ("obuv" → oyoq kiyim): tayyor kutubxona topilmadi — kategoriyalarga sinonimlar ro'yxati
  qo'lda yoziladi (10–15 do'kon va ~8 kategoriya uchun kichik ish). Bu xulosa, fakt emas.

### 2.3 Telegram Mini App ([core.telegram.org/bots/webapps](https://core.telegram.org/bots/webapps))
- **Ochish usullari (7 ta):** profil tugmasi (Main Mini App), klaviatura tugmasi, inline tugma, **menyu tugmasi**
  (BotFather `/setmenubutton`), inline rejim, **to'g'ridan-to'g'ri havola** `https://t.me/<bot>/<app>`, attachment menu.
- **Xavfsizlik:** `initData` foydalanuvchi ma'lumotini olib keladi va **serverda tekshirilishi shart**;
  `initDataUnsafe` ga ishonmaslik kerak. Algoritm: bot tokenidan "WebAppData" kaliti bilan HMAC-SHA-256,
  so'ng `hash` bilan solishtirish, `auth_date` eskirmaganini tekshirish (sahifaning bu qismi qisqacha o'qildi — tekshirilmagan).
- **Dizayn:** Telegram mavzu ranglari CSS o'zgaruvchilari sifatida (`--tg-theme-bg-color`); balandlik uchun
  `viewportStableHeight`; fullscreen da `safeAreaInset`; `BackButton`; past quvvatli Android'da kamroq animatsiya.
- **Hujjatda yo'q:** sahifa oddiy brauzerda ochilganda nima bo'lishi. Xulosa: sahifa Telegramsiz ham ishlashi kerak,
  Telegram imkoniyatlari faqat qo'shimcha — Faza 4 da sinaladi.

### 2.4 Telegram bot: webhook yoki polling ([webhooks](https://core.telegram.org/bots/webhooks), [Bot API](https://core.telegram.org/bots/api))
- Webhook faqat **HTTPS** va 443, 80, 88, 8443 portlarida; webhook o'rnatilsa `getUpdates` (polling) ishlamaydi.
- Polling (`getUpdates`) uchun doim ishlab turadigan jarayon kerak; webhook uchun esa veb-server yetarli.
- Python kutubxonalari: [aiogram 3](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html) — tayyor aiohttp
  webhook integratsiyasi, boshqa framework uchun o'zing yozasan; Django uchun jamoa shabloni
  [djangogram](https://github.com/ummataliyev/djangogram). python-telegram-bot ning hozirgi versiyasi tekshirilmadi.

## 3. Stack va vositalar
Dasturchi: Python, Django, PostgreSQL biladi; HTML/CSS biroz; JavaScript va React'ni deyarli bilmaydi.

| Variant | Afzalligi | Kamchiligi | O'rganish qiyinligi (dasturchi uchun) | Manba |
|---|---|---|---|---|
| **A. Django + HTMX + PostgreSQL** (server sahifalarni yasaydi, JS minimal; xarita uchun bitta JS kutubxona) | Bitta til va bitta kod bazasi (sayt + bot webhook + admin); pg_trgm qidiruv; server-render SEO ga yaxshi; HTMX bilan sahifani qayta yuklamasdan yangilash | Juda "silliq" ilova effektlari qiyinroq; xarita uchun baribir oz JS | **Past** — vaqt deploy va xaritaga ketadi | [django-htmx](https://django-htmx.readthedocs.io/en/stable/tips.html), [htmx patterns](https://redirect.github.com/spookylukey/django-htmx-patterns), [pg_trgm](https://docs.djangoproject.com/en/stable/ref/contrib/postgres/lookups/) |
| **B. Next.js (React) + Vercel + Neon/Supabase** | Zamonaviy, SEO kuchli, Vercel da oson deploy | React, JS/TS va Node noldan o'rganiladi — 12 kunda xavfli; Vercel Hobby faqat **notijorat** foydalanish uchun, funksiya 300 s gacha | **Yuqori** | [Vercel Hobby](https://vercel.com/docs/plans/hobby), [fair use](https://vercel.com/docs/limits/fair-use-guidelines) |
| **C. FastAPI + statik HTML/JS** | Python backend, tez API | Admin panel va sahifalar JS bilan qo'lda yoziladi — v0.3.0 uchun ko'p ish | **O'rta** | — |

Muhim fakt A uchun: Django admin tayyor CRUD beradi (Django ning standart qismi; bu sessiyada alohida manba bilan tekshirilmadi).

## 3.1 Bepul hosting va xizmatlar (2026-12-15 holatiga)
| Xizmat | Bepul limit | Muammo | Manba |
|---|---|---|---|
| **Render** (web service) | Bepul web service | 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onish ~1 daqiqa; uxlaganda lokal fayllar o'chadi | [render.com/docs/free](https://render.com/docs/free) |
| **Render Postgres** | 1 GB | **30 kundan keyin muddati tugaydi** (+14 kun), backup yo'q | [render.com/docs/free](https://render.com/docs/free) |
| **Koyeb** | Tashkilotga 1 web service, 512 MB RAM, 0,1 vCPU, 2 GB SSD | ~1 soat trafik bo'lmasa uxlaydi (forum ma'lumoti); uyg'onish 1–5 s (3-tomon, tekshirilmagan) | [Koyeb pricing FAQ](https://koyeb.com/docs/faq/pricing), [forum](https://community.koyeb.com/t/deployment-keeps-sleeping/3300) |
| **PythonAnywhere** (free) | Django uchun qulay | Tashqi so'rovlar faqat ruxsat ro'yxati orqali; api.telegram.org ro'yxatda, lekin xodimlar Telegram ishlashini **kafolatlamaydi** (forum) | [forum 36851](https://www.pythonanywhere.com/forums/topic/36851/) |
| **Vercel Hobby** | Funksiya 300 s gacha | Faqat notijorat; limitdan oshsa jamoa to'xtatilishi mumkin | [Vercel Hobby](https://vercel.com/docs/plans/hobby) |
| **Neon** (Postgres) | Har loyiha 1 GB, 100 CU-soat/oy | 5 daqiqa ishlatilmasa "uxlaydi" (tez uyg'onadi); eski sahifalarda boshqa raqamlar bor | [Neon plans](https://neon.com/docs/introduction/plans), [FAQ](https://neon.com/faqs/free-plan-limits-and-quotas) |
| **Supabase** (Postgres) | 2 ta faol loyiha, har biri 500 MB | Haftalik faollik bo'lmasa loyiha pauza qilinadi (1 yilgacha tiklasa bo'ladi) | [pricing](https://supabase.com/pricing), [pausing](https://supabase.com/docs/guides/platform/project-pausing) |
| **Cloudinary** (rasm) | 25 kredit/oy (transformatsiya + saqlash + trafik) | Kredit hisobi murakkab | [billing docs](https://cloudinary.com/documentation/billing_and_plans) |

## 4. AI modellar / API lar
Kerak emas: PRD da AI funksiyasi yo'q.

## 5. Tavsiya (AI ning fikri, fakt emas)
1. **Stack: A — Django + HTMX + PostgreSQL.** Dasturchi uni allaqachon biladi, shuning uchun 12 kunlik vaqt yangi tilga emas,
   loyihaning o'ziga (xarita, qidiruv, deploy) ketadi. Django admin v0.3.0 dagi admin panelni deyarli tayyor beradi —
   bu 3 kunlik bosqichdagi eng katta tejov. Bot — xuddi shu Django ilovasidagi webhook view. React (B) keyingi
   portfolio loyihasi uchun yaxshi bilim bo'shlig'i, lekin bu muddatga emas.
2. **Xarita:** inline SVG + `svg-pan-zoom` (yoki `panzoom`); har zona `store_id` bilan; telefonda erta sinash.
3. **Qidiruv:** pg_trgm (xatoga chidamli) + qo'lda yozilgan ruscha sinonimlar + lotin/kirill transliteratsiyasi.
4. **Bot:** webhook (polling uchun doimiy jarayon kerak, bepul hostingda bu qiyin). Mini App menyu tugmasi orqali.
   `initData` serverda tekshiriladi.
5. **Hosting:** veb-ilova — Render yoki Koyeb (Faza 3 da birini tanlaymiz); **database — Neon** (Render Postgres 30 kunda
   o'chadi, topshiriq baholanayotganda sayt ishlamay qolishi mumkin). Rasmlar: demo uchun statik fayllar;
   v0.3.0 da admin yuklaydigan rasmlar uchun Cloudinary (Render diski uxlaganda tozalanadi).
6. **Eng katta xavf — "uxlab qolish"**: bepul serverda birinchi ochilish ~1 daqiqa (Render) kutishi mumkin,
   bot ham shu vaqt javob bermaydi. Faza 3 da: uyg'oq saqlash usullari va ularning xizmat qoidalariga zid emasligini tekshirish,
   yoki Koyeb ni tanlash.

## Manbalar
Barchasi 2026-12-15 da tekshirildi.
- Mahalliy: [voyage.uz — Tashkent City Mall](https://voyage.uz/guides/guide-tashkent-city-mall/), [afisha.uz — Samarqand Darvoza](https://www.afisha.uz/ru/places/samarqand-darvoza), [Yandex Maps — Tashkent City Mall](https://yandex.com/maps/org/tashkent_city_mall/18967724419/)
- Xalqaro: [The Dubai Mall services](https://thedubaimall.com/en/services), [Emaar — Dubai Mall](https://www.emaar.com/en/dubai-mall), [Dubai Mall app](https://apps.apple.com/ae/app/the-dubai-mall/id430795858), [Westfield app](https://www.westfield.com.au/sydney/news/36mZZiUkATaJNqrLFhVOFk/plan-your-journey-with-westfield-plus-app), [Westfield offers](https://www.westfield.com/en/united-states/gardenstateplaza/offers), [Mall of America sensory guide](https://mallofamerica.com/sites/default/files/2026-03/MOA_SensoryGuide2026.pdf), [Yango Maps — Dubai Mall inside](https://maps.yango.com/org/179980830021/inside/), [Mappedin pricing](https://mappedin.com/pricing), [FitGap — Mappedin](https://us.fitgap.com/products/003301/mappedin)
- Xarita: [svg-pan-zoom](https://github.com/bumbu/svg-pan-zoom), [svg-pan-zoom README](https://unpkg.com/svg-pan-zoom@3.6.2/README.md), [anvaka/panzoom](https://www.github.com/anvaka/panzoom), [svg.panzoom.js](https://github.com/svgdotjs/svg.panzoom.js)
- Qidiruv: [Django PostgreSQL lookups](https://docs.djangoproject.com/en/stable/ref/contrib/postgres/lookups/), [UzTransliterator](https://pypi.org/project/UzTransliterator), [arXiv 2205.09578](https://arxiv.org/abs/2205.09578), [alifbo](https://pypi.org/project/alifbo/)
- Telegram: [Mini Apps](https://core.telegram.org/bots/webapps), [Webhooks](https://core.telegram.org/bots/webhooks), [Bot API](https://core.telegram.org/bots/api), [aiogram webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html), [djangogram](https://github.com/ummataliyev/djangogram)
- Stack: [django-htmx tips](https://django-htmx.readthedocs.io/en/stable/tips.html), [django-htmx-patterns](https://redirect.github.com/spookylukey/django-htmx-patterns)
- Hosting: [Render free](https://render.com/docs/free), [Koyeb pricing FAQ](https://koyeb.com/docs/faq/pricing), [Koyeb forum](https://community.koyeb.com/t/deployment-keeps-sleeping/3300), [PythonAnywhere forum](https://www.pythonanywhere.com/forums/topic/36851/), [Vercel Hobby](https://vercel.com/docs/plans/hobby), [Vercel fair use](https://vercel.com/docs/limits/fair-use-guidelines), [Neon plans](https://neon.com/docs/introduction/plans), [Neon FAQ](https://neon.com/faqs/free-plan-limits-and-quotas), [Supabase pricing](https://supabase.com/pricing), [Supabase pausing](https://supabase.com/docs/guides/platform/project-pausing), [Cloudinary billing](https://cloudinary.com/documentation/billing_and_plans)
