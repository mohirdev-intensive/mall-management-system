# Research

> Faza 2. Har bir fakt manba havolasi va tekshirilgan sana bilan. Faktlar (§1–§4) va fikr (§5) alohida.

- **Sana:** 2026-12-15 (barcha manbalar shu kuni tekshirildi; o'sha kuni 2-qism qo'shildi: Toshkent markazlari, Alpine.js, bot jarayoni, always-on hosting, webhook qayta yuborish)
- **Usul:** web search; rasmiy hujjat va narx sahifalari asosiy manba, bloglar va forumlar faqat qo'shimcha
  (ular "forum" / "3-tomon" deb belgilangan). Telegram Mini App sahifasi alohida o'qildi.
- **Cheklov:** ba'zi faktlar qidiruv natijasidagi parchalardan olingan, sahifa to'liq ochilmagan — ular
  **(tekshirilmagan)** deb belgilangan. Bepul limitlar tez o'zgaradi: Faza 3 da tanlangan xizmatning sahifasini qayta oching.

## 1. O'xshash loyihalar
| Loyiha | Havola | Nimasi yaxshi | Nimasi yomon | Biz nimani olamiz |
|---|---|---|---|---|
| Tashkent City Mall | [tcmall.uz/ru/scheme](https://tcmall.uz/ru/scheme) | **Brauzerda tekshirildi (2026-12-15):** to'liq interaktiv sxema — chapda qidiruvli do'konlar ro'yxati (nomi + qavati), o'ngda qavat tugmalari (−2…4); do'konni bosganda xarita shu qavatga o'tadi, do'kon ajratiladi, kartochka chiqadi (nomi, qavati, kategoriyasi, "Подробнее"); har do'konning o'z havolasi (`?location=s320`); RU/EN/UZ | Aksiyalar bo'limi va Telegram havolasi bosh sahifa HTML ida topilmadi (yordamchi agent, tekshirilmagan) | **Eng yaxshi mahalliy namuna**: ro'yxat + xarita + kartochka bir ekranda; do'kon uchun havola — botdan "Xaritada ko'rish" uchun aynan shu kerak |
| Samarqand Darvoza | [afisha.uz](https://www.afisha.uz/ru/places/samarqand-darvoza) | Ish vaqti, manzil, telefon 3-tomon saytlarida bor | Rasmiy sayt topilmadi; saytlarda ish vaqti bir-biriga zid (08:00 va 10:00) | **Muammo isboti:** xaridor ishonchli ma'lumotni bitta joyda topa olmaydi |
| Riviera Mall | [riviera-mall.uz](https://riviera-mall.uz/) | Menyuda "Карта ТРЦ" bandi bor | **Brauzerda tekshirildi (2026-12-15):** sahifa oq, faqat "Сайт обновляется! / Sayt yangilanmoqda!" yozuvi — sayt ishlamayapti | Sayt ishlamasa, xaridor ma'lumotsiz qoladi → har versiya ishlaydigan holda deploy (PRD §9) |
| Mega Planet | [Yandex ichki xarita](https://yandex.com.tr/maps/org/mega_planet/207923975714/inside/) | Yandex da 1–5 qavat bo'yicha do'konlar ro'yxati | Rasmiy sayt topilmadi (`megaplanet.uz` DNS xatosi); 3-tomon saytlarida ish vaqti zid (22:00 va 23:00) | Ish vaqti bitta ishonchli manbada bo'lishi kerak |
| NEXT | [kupi.com](https://www.kupi.com/en-ae/explore/uzbekistan/tashkent/next-mall) | Kinoteatr 3-qavatda, bolalar o'yingohi yuqori qavatda (sharhlar) | 3-tomon listingdagi `nextmall.uz` ochilmadi (DNS xatosi, 2026-12-15); qavat sxemasi topilmadi | — |
| Compass | [afisha.uz](https://www.afisha.uz/ru/places/trts-compass), [goldenpages.uz](https://www.goldenpages.uz/en/company/?Id=88167) | 160+ do'kon (3-tomon) | Rasmiy sayt topilmadi (`compass.uz` — boshqa kompaniya, konsalting firmasi) | — |
| The Dubai Mall | [thedubaimall.com/en/services](https://thedubaimall.com/en/services), [Emaar](https://www.emaar.com/en/dubai-mall) | Rasmiy sayt va ilovada interaktiv raqamli xarita, do'konga yo'l ko'rsatish | [App Store sharhlari](https://apps.apple.com/ae/app/the-dubai-mall/id430795858): ba'zan qavat xaritasi chiqmaydi, 3D xarita boshiga qaytib ketadi | Xarita ishonchliligi dizayndan muhimroq; 2D SVG yetarli |
| Westfield | [Westfield app](https://www.westfield.com.au/sydney/news/36mZZiUkATaJNqrLFhVOFk/plan-your-journey-with-westfield-plus-app) | Katalogdan do'konni tanlab, xaritada ko'rsatish; aksiyalar alohida bo'lim ([offers](https://www.westfield.com/en/united-states/gardenstateplaza/offers)) | Yo'l ko'rsatish faqat ilovada, mobil qurilmada | "Katalog → xaritada ko'rsatish" yo'li — bizning F4/F5 bilan bir xil |
| Mall of America | [mallofamerica.com](https://mallofamerica.com) ([sensory guide PDF](https://mallofamerica.com/sites/default/files/2026-03/MOA_SensoryGuide2026.pdf)) | Onlayn katalog + qavatlar bo'yicha xarita | Qavat xaritalari PDF ko'rinishida ham beriladi — mobilda noqulay | PDF emas, bosiladigan SVG |
| Yandex Maps "ichki xarita" | [Dubai Mall inside](https://maps.yango.com/org/179980830021/inside/), [Tashkent City Mall](https://yandex.com/maps/org/tashkent_city_mall/18967724419/) | Toshkentliklar allaqachon ishlatadi; ba'zi markazlarda qavat bo'yicha do'konlar | Savdo markazi o'z brendi, aksiyalari va kontentini boshqara olmaydi | Bizning qiymat: brend + aksiyalar + Telegram |
| Mappedin (tijoriy platforma) | [mappedin.com/pricing](https://mappedin.com/pricing) | Savdo markazlari uchun tayyor xarita va katalog | Narx so'rov bo'yicha, bino maydoniga qarab obuna; 3-tomon bahosi ~$165/xarita/oy ([FitGap](https://us.fitgap.com/products/003301/mappedin), tekshirilmagan) | Bepul byudjetga mos emas → xaritani o'zimiz SVG da qilamiz |

Xulosa (fakt asosida, 2026-12-15 da tuzatildi): **Tashkent City Mall da interaktiv xarita bor** — birinchi versiyadagi
"Toshkentda xaritali portal topilmadi" degan xulosa noto'g'ri edi (sayt JavaScript bilan yuklanadi, qidiruv parchalarida ko'rinmagan).
Tekshirilgan 6 ta mahalliy markazdan faqat bittasida ishlaydigan xarita bor; Telegram Mini App hech birida topilmadi.
Xalqaro amaliyotda va TCM da "ro'yxat → do'konni bosish → xaritada ajratish + kartochka" yo'li standart.

### 1.1 Tashkent City Mall sayti: dizayn andozalari (2026-12-17, noutbuk 1366 px, brauzerda ko'rildi)

Manba: [tcmall.uz/ru](https://tcmall.uz/ru), [tcmall.uz/ru/shops/adidas-1](https://tcmall.uz/ru/shops/adidas-1). Dasturchi so'radi: noutbuk dizayni uchun namuna.

**Faktlar (sahifada ko'rilgan):**
- Header ustida aylanib turadigan **ma'lumot qatori**: ish vaqti (ish kunlari / dam olish), yo'qolgan buyumlar, konsyerj telefoni, tashrif buyuruvchilar soni.
- Header: menyu, xarita belgisi, o'rtada logo, qidiruv, manzil, til (RU/EN/UZ).
- Bosh sahifa ketma-ketligi: to'liq kenglikdagi foto → 5 ta bo'lim plitkasi (Shoping, Ovqat, Ko'ngilochar, Xizmatlar, Tashrif soni) → "Yangiliklar" slayderi (bitta katta + kichik kartalar, sana, "Batafsil", strelkalar) → do'konlar to'ri (logo, nom, kategoriya, **qavat belgisi + "Xaritada"**) → kino afishasi → mehmonxona.
- Do'kon sahifasi: to'liq kenglikdagi foto, katta nom, o'ngda logo plitkasi, **qavat belgisi + "Sxemada ko'rsatish"** muqova ichida; ostida tavsif | aloqa (telefon, sayt, kunlar bo'yicha ish vaqti); "Foto va video"; "O'xshash do'konlar" (bir kategoriya, slayder); "Dolzarb" (yangiliklar).
- Footer: avtoturargoh, qanday borish, FAQ, ijara, reklama, vakansiyalar.

**Fikr (AI):** GoodBuy uchun foydali: ma'lumot qatori, har kartada qavat + "Xaritada", muqova ichida xarita tugmasi, "O'xshash do'konlar", ustunli footer. Olinmaydi: ularning ranglari, logosi, 3D belgilari (brend va litsenziya), kino/mehmonxona bloklari (bizda yo'q). Avtoturargoh, qanday borish, ijara matnlari — buyurtmachidan (OPEN_QUESTIONS). Maketlar: `docs/design/desktop-variants/`.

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
  so'ng `hash` bilan solishtirish, `auth_date` eskirmaganini tekshirish. (2026-12-16 da rasmiy sahifadan to'liq o'qib tekshirildi: data-check-string — `hash` dan boshqa barcha maydonlar, alifbo tartibida, `\n` bilan; kalit = HMAC_SHA256(token, "WebAppData"); Stage 2-4 da `bot/webapp.py`.)
- **Dizayn:** Telegram mavzu ranglari CSS o'zgaruvchilari sifatida (`--tg-theme-bg-color`); balandlik uchun
  `viewportStableHeight`; fullscreen da `safeAreaInset`; `BackButton`; past quvvatli Android'da kamroq animatsiya.
- **Hujjatda yo'q:** sahifa oddiy brauzerda ochilganda nima bo'lishi. Xulosa: sahifa Telegramsiz ham ishlashi kerak,
  Telegram imkoniyatlari faqat qo'shimcha — Faza 4 da sinaladi.

### 2.4 Telegram bot: webhook yoki polling ([webhooks](https://core.telegram.org/bots/webhooks), [Bot API](https://core.telegram.org/bots/api))
- Webhook faqat **HTTPS** va 443, 80, 88, 8443 portlarida; webhook o'rnatilsa `getUpdates` (polling) ishlamaydi.
- Polling (`getUpdates`) uchun doim ishlab turadigan jarayon kerak; webhook uchun esa veb-server yetarli.
- Python kutubxonalari: [aiogram 3](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html) — tayyor aiohttp
  webhook integratsiyasi, boshqa framework uchun o'zing yozasan; Django uchun jamoa shabloni
  [djangogram](https://github.com/ummataliyev/djangogram).
- **python-telegram-bot** ning rasmiy misoli [djangobot.py](https://docs.python-telegram-bot.org/en/latest/examples.customwebhookbot.html):
  Django + uvicorn (ASGI), async view update ni navbatga qo'yadi. Django async view larda ORM sinxron — `sync_to_async()` kerak
  ([Django async docs](https://docs.djangoproject.com/en/stable/topics/async/)). Bot obyektini har so'rovda emas, bir marta yaratish
  kerak (jamoa forumi, [latenode](https://community.latenode.com/t/configuring-async-telegram-bot-webhooks-in-django-framework/32335)).

### 2.5 Webhook xato qaytarsa nima bo'ladi ([Bot API](https://core.telegram.org/bots/api))
- Server 2XX dan boshqa javob qaytarsa, Telegram so'rovni **qayta yuboradi** va "oqilona miqdordagi urinish"dan keyin to'xtaydi
  (aniq son aytilmagan). `Retry-After` sarlavhasi bilan qayta urinish vaqtini belgilash mumkin ([changelog](https://core.telegram.org/bots/api-changelog)).
- `getWebhookInfo` → `pending_update_count` (yetkazilmagan xabarlar soni) va oxirgi xato vaqti/matni — nosozlikni topish uchun.
- `drop_pending_updates` — `setWebhook`/`deleteWebhook` da navbatdagi eski xabarlarni tashlab yuborish.
- Xulosa (fikr): server uxlab qolganda xabar darhol yo'qolmaydi — Telegram qayta yuboradi; lekin foydalanuvchi kutadi va
  urinishlar soni cheklangan. Faza 4 da: webhook view tez 200 qaytarsin, og'ir ish keyin bajarilsin.

## 3. Stack va vositalar
Dasturchi: Python, Django, PostgreSQL biladi; HTML/CSS biroz; JavaScript va React'ni deyarli bilmaydi.

| Variant | Afzalligi | Kamchiligi | O'rganish qiyinligi (dasturchi uchun) | Manba |
|---|---|---|---|---|
| **A. Django + HTMX + PostgreSQL** (server sahifalarni yasaydi, JS minimal; xarita uchun bitta JS kutubxona) | Bitta til va bitta kod bazasi (sayt + bot webhook + admin); pg_trgm qidiruv; server-render SEO ga yaxshi; HTMX bilan sahifani qayta yuklamasdan yangilash | Juda "silliq" ilova effektlari qiyinroq; xarita uchun baribir oz JS | **Past** — vaqt deploy va xaritaga ketadi | [django-htmx](https://django-htmx.readthedocs.io/en/stable/tips.html), [htmx patterns](https://github.com/spookylukey/django-htmx-patterns), [pg_trgm](https://docs.djangoproject.com/en/stable/ref/contrib/postgres/lookups/) |
| **A2. Django + Alpine.js + PostgreSQL** (server sahifani yasaydi; brauzerdagi kichik holatlar — ochish/yopish, tab, filtr paneli — Alpine `x-data`/`x-show` atributlari bilan) | Bitta `<script>` bilan ulanadi, build kerak emas; serverga murojaat qilmasdan tezkor UI | Serverdan yangi ma'lumot olish (qidiruv natijalari) uchun baribir `fetch` + JSON yoki HTMX kerak — ya'ni JS ko'proq yoziladi | **Past–o'rta** (JS sintaksisi biroz kerak) | [alpinejs.dev](https://alpinejs.dev/), [Start Here](https://alpinejs.dev/start-here) |
| **B. Next.js (React) + Vercel + Neon/Supabase** | Zamonaviy, SEO kuchli, Vercel da oson deploy | React, JS/TS va Node noldan o'rganiladi — 12 kunda xavfli; Vercel Hobby faqat **notijorat** foydalanish uchun, funksiya 300 s gacha | **Yuqori** | [Vercel Hobby](https://vercel.com/docs/plans/hobby), [fair use](https://vercel.com/docs/limits/fair-use-guidelines) |
| **C. FastAPI + statik HTML/JS** | Python backend, tez API | Admin panel va sahifalar JS bilan qo'lda yoziladi — v0.3.0 uchun ko'p ish | **O'rta** | — |

Muhim fakt A uchun: Django admin tayyor CRUD beradi (Django ning standart qismi; bu sessiyada alohida manba bilan tekshirilmadi).

**HTMX va Alpine.js raqib emas:** HTMX — serverdan HTML bo'lagini olib keladi (qidiruv natijasi, kartochka);
Alpine — faqat brauzerdagi holat (menyu ochiq/yopiq). Ko'p Django loyihalarida ikkalasi birga ishlatiladi. (Fikr.)

### 3.2 Bot: Django ichida webhook yoki alohida aiogram jarayoni
| | **Django ichida webhook** | **Alohida aiogram jarayoni** |
|---|---|---|
| Qanday ishlaydi | Telegram `POST /bot/webhook/` ga yuboradi → Django view javob beradi; sayt bilan bitta kod, bitta deploy | Alohida dastur (polling yoki o'z aiohttp webhook i); database ga alohida ulanadi |
| Hosting | **1 ta servis** — Koyeb bepul (1 servis) ga sig'adi | **2 ta servis** (sayt + bot); polling da bot doim yoqiq bo'lishi kerak — bepul tarifda uxlab qoladi |
| Kod | Django modellari va ORM to'g'ridan-to'g'ri; oddiy menyu bot uchun kutubxonasiz `requests` ham yetadi; PTB bilan — ASGI + `sync_to_async` | aiogram ning router/FSM imkoniyatlari to'liq; Django modellarini ishlatish uchun qo'shimcha sozlash yoki takror SQL |
| Ishonchlilik | Sayt tushsa, bot ham tushadi | Bot sayt xatolaridan ajralgan |
| O'rganish (dasturchi uchun) | Past — Django view | O'rta — async Python, aiogram, ikkinchi deploy |
| Manba | [PTB djangobot](https://docs.python-telegram-bot.org/en/latest/examples.customwebhookbot.html), [Django async](https://docs.djangoproject.com/en/stable/topics/async/) | [aiogram webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html), [djangogram](https://github.com/ummataliyev/djangogram) |

Bizning bot (PRD F6, F8): `/start`, 7 ta menyu tugmasi, kartochka va "Xaritada ko'rish" — murakkab dialog (FSM) yo'q.
Fikr: Django ichidagi webhook yetarli; aiogram ijarachi kabineti (MVP dan keyin, ko'p qadamli dialoglar) paydo bo'lganda foydali.

## 3.1 Bepul hosting va xizmatlar (2026-12-15 holatiga)
| Xizmat | Bepul limit | Muammo | Manba |
|---|---|---|---|
| **Render** (web service) | Bepul web service | 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onish ~1 daqiqa; uxlaganda lokal fayllar o'chadi | [render.com/docs/free](https://render.com/docs/free) |
| **Render Postgres** | 1 GB | **30 kundan keyin muddati tugaydi** (+14 kun), backup yo'q | [render.com/docs/free](https://render.com/docs/free) |
| **Koyeb** ⚠️ eskirgan, §3.4 ga qarang | Tashkilotga 1 web service, 512 MB RAM, 0,1 vCPU, 2 GB SSD | ~1 soat trafik bo'lmasa uxlaydi (forum ma'lumoti); uyg'onish 1–5 s (3-tomon, tekshirilmagan) | [Koyeb pricing FAQ](https://koyeb.com/docs/faq/pricing), [forum](https://community.koyeb.com/t/deployment-keeps-sleeping/3300) |
| **PythonAnywhere** (free) | Django uchun qulay | Tashqi so'rovlar faqat ruxsat ro'yxati orqali; api.telegram.org ro'yxatda, lekin xodimlar Telegram ishlashini **kafolatlamaydi** (forum) | [forum 36851](https://www.pythonanywhere.com/forums/topic/36851/) |
| **Vercel Hobby** | Funksiya 300 s gacha | Faqat notijorat; limitdan oshsa jamoa to'xtatilishi mumkin | [Vercel Hobby](https://vercel.com/docs/plans/hobby) |
| **Neon** (Postgres) | Har loyiha 1 GB, 100 CU-soat/oy | 5 daqiqa ishlatilmasa "uxlaydi" (tez uyg'onadi); eski sahifalarda boshqa raqamlar bor | [Neon plans](https://neon.com/docs/introduction/plans), [FAQ](https://neon.com/faqs/free-plan-limits-and-quotas) |
| **Supabase** (Postgres) | 2 ta faol loyiha, har biri 500 MB | Haftalik faollik bo'lmasa loyiha pauza qilinadi (1 yilgacha tiklasa bo'ladi) | [pricing](https://supabase.com/pricing), [pausing](https://supabase.com/docs/guides/platform/project-pausing) |
| **Cloudinary** (rasm) | 25 kredit/oy (transformatsiya + saqlash + trafik) | Kredit hisobi murakkab | [billing docs](https://cloudinary.com/documentation/billing_and_plans) |

### 3.3 Uxlamaydigan (always-on) arzon variantlar
| Variant | Narx | Nima beradi | Kamchiligi | Manba |
|---|---|---|---|---|
| **Oracle Cloud Always Free** (VM) | $0 | Doim yoqiq VM; Ampere A1: 2026 dan 2 OCPU / 12 GB (oldin 4/24) | Ro'yxatdan o'tishda karta tekshiruvi; Linux serverni o'zing boshqarasan; limitdan oshsa VM o'chiriladi; limitlar 2026 da qisqargan, manbalar sanasi zid | [Oracle docs](https://docs.oracle.com/iaas/Content/FreeTier/resourceref.htm), [InfoQ 2026-07](https://infoq.com/news/2026/07/oracle-cloud-free-tier-limits/) |
| **Railway Hobby** | $5/oy ($5 lik foydalanish ichida) | Doim yoqiq servislar, Postgres ham | Foydalanish $5 dan oshsa farqi to'lanadi | [Railway plans](https://docs.railway.com/pricing/plans) |
| **Hetzner Cloud** (VPS) | ~€4,35–5,49/oy (2026 narx oshishidan keyin, 3-tomon) | Eng arzon to'liq VPS | 2026-sentyabr–oktabrda arzon tariflar buyurtma uchun yopiq bo'lgan (3-tomon); Linux boshqaruvi | [Hetzner narx o'zgarishi](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/), [Better Stack](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/) |
| **Render Starter** | $7/oy (0,5 CPU, 512 MB) | Hech qachon uxlamaydi; hozirgi Render sozlamasi o'zgarmaydi | Postgres alohida (Render misolida jami ~$13/oy) | [Render API hosting](https://render.com/hosting/apis), [Render cost article](https://render.com/articles/how-much-does-cloud-application-hosting-cost-for-small-businesses) |
| **PythonAnywhere Developer** | $10/oy | Django uchun eng oson; tashqi internet cheklanmagan | Hacker ($5) tarifi olib tashlangan; nisbatan qimmat | [PA blog](https://blog.pythonanywhere.com/222/) |
| Koyeb (bepul, solishtirish uchun) | $0 | 1 servis | ~1 soat ishlatilmasa uxlaydi | §3.1 |

Fikr: VPS (Oracle, Hetzner) deploy ni eng chuqur o'rgatadi (Linux, Nginx, HTTPS sertifikati, systemd) — bu dasturchining
o'rganish maqsadi; lekin 12 kunlik muddatda vaqt oladi. PaaS (Railway, Render) — tezroq, kamroq o'rgatadi.

### 3.4 Yangilanish (2026-12-15, 3-qism): Koyeb yopiq, Render free qayta tekshirildi
**Koyeb — fakt va manbalar bir-biriga zid:**
- **Dasturchining o'z kuzatuvi (2026-12-15):** Koyeb da akkaunt ochishda bepul tarif yangi foydalanuvchilar uchun yopiq ekani ko'rindi. Bu — eng yangi va birinchi qo'l dalil.
- 3-tomon saytlari: Koyeb 2026-fevraldan yangi akkauntlar uchun bepul Starter ni yopgan, yangi foydalanuvchi Pro ($29/oy + hisoblash, $10 hisoblash ichida) dan boshlaydi
  ([agentdeals — Koyeb](https://agentdeals.dev/vendor/koyeb), [agentdeals hosting 2026](https://agentdeals.dev/hosting-free-tier-comparison-2026)); boshqalari hali bepul instance ni yozadi, lekin karta va $29 hold bilan ([snapdeploy](https://snapdeploy.dev/blog/free-cloud-deployment-platforms-2026-comparison)).
- **Rasmiy FAQ** hali ham "1 ta bepul web Service" deydi (oxirgi yangilanish 2026-05-27), lekin "fraud ga qarshi karta talab qilamiz" va **$29 pre-authorization hold** ni ham yozadi ([Koyeb pricing FAQ](https://www.koyeb.com/docs/faqs/pricing)); [narxlar sahifasida](https://www.koyeb.com/pricing) bepul web instance qatori yo'q.
- Xulosa: rasmiy FAQ ro'yxatdan o'tish oqimidan orqada qolgan. Har holda Koyeb endi "karta siz, $0" emas → **bizning byudjet qaroriga mos emas**.

**Render free — rasmiy hujjat bo'yicha** ([render.com/docs/free](https://render.com/docs/free), 2026-12-15):
| Savol | Javob |
|---|---|
| Karta kerakmi | Free web service yaratish uchun talab **aytilmagan**; to'lov usuli faqat limitdan oshganda muhim: karta bo'lmasa, trafik tugasa free servislar oy oxirigacha **to'xtatiladi**, build daqiqalari tugasa yangi build lar **o'chiriladi** (eski build ishlashda davom etadi). Render ning hosting sahifalari "No credit card required" deydi ([Python hosting](https://render.com/hosting/python)) |
| Uxlash | 15 daqiqa kiruvchi trafik bo'lmasa uxlaydi; uyg'onish **~1 daqiqa**; lokal fayllar o'chadi |
| Soatlar | Workspace ga oyiga **750 free instance soat**; tugasa barcha free servislar oy boshigacha to'xtatiladi. 1 ta servis 31 kunlik oyda 744 soat — sig'adi |
| Trafik / build limitlari | Raqam sahifada yo'q; "oylik limitga kiradi" deyiladi |
| Yo'q narsalar | **Shell (SSH) yo'q**, one-off job yo'q; pre-deploy buyrug'i free da bor-yo'qligi aytilmagan |
| Python versiyasi | `PYTHON_VERSION` env (to'liq, masalan 3.13.5) yoki `.python-version` fayli (`3.13` yetadi); aks holda sukut 3.14.10 ([python-version](https://render.com/docs/python-version)) |
| Port va env | Sukut port **10000**; Python uchun `GUNICORN_CMD_ARGS=--preload --access-logfile - --bind=0.0.0.0:10000`; avtomatik `RENDER_EXTERNAL_HOSTNAME`, `RENDER_EXTERNAL_URL` ([environment-variables](https://render.com/docs/environment-variables)) |
| Health check | HTTP health check yo'li (`healthCheckPath`) web servislar uchun bor; free da cheklov aytilmagan ([health-checks](https://render.com/docs/health-checks)) |
| Django qo'llanmasi | `build.sh`: `pip install`, `collectstatic`, `migrate`; Build Command `./build.sh`; WhiteNoise + `dj-database-url` ([deploy-django](https://render.com/docs/deploy-django)). Procfile haqida hech narsa yo'q — buyruqlar dashboard yoki `render.yaml` da |
| Render Postgres free | 30 kunda muddati tugaydi (+14 kun), 1 GB, backup yo'q → **Neon** qoladi |

Fikr (AI): Render free + Neon — hozir mavjud bo'lgan eng oson $0 variant. Asosiy narx — **uyg'onish ~1 daqiqa**: bu bizning 5 s chegaramizdan
(decisions.md) ancha katta, ya'ni o'lchov deyarli aniq "Railway ga o'tamiz" natijasini beradi. Shuning uchun Render — o'rganish va
v0.0.1–v0.3.0 davri uchun, topshirishdan oldin Railway Hobby (~$5) yoki boshqa uxlamaydigan variant.

### 3.5 Cold start dan keyin: uxlamaslik variantlari (2026-12-15, 4-qism)
Sabab: 1-o'lchov — Render free uyg'onishi **> 26 s** (chegara 5 s; docs/DEPLOY.md). Rasmiy sahifalar 2026-12-15 da o'qildi.

**Faktlar**
- Render free: 15 daqiqa kiruvchi trafik bo'lmasa uxlaydi, uyg'onish "about one minute"; oyiga 750 bepul soat butun workspace uchun, tugasa **barcha** bepul servislar oy oxirigacha to'xtatiladi ([Render free](https://render.com/docs/free)).
- Render AUP da "ping qilib uyg'oq ushlash" haqida alohida qoida **yo'q**. Lekin 9-band: "Attempt to bypass, circumvent, or defeat any access or usage restrictions"; buzilsa akkaunt Render ning "sole discretion" i bilan to'xtatilishi mumkin ([Render AUP](https://render.com/acceptable-use), 2025-08-22). Terms 1.6: xizmatni ogohlantirishsiz to'xtatishi mumkin ([Render terms](https://render.com/terms), 2026-07-10). Render xodimining forumdagi javobi o'qib bo'lmadi (forum manzili ishlamadi).
- Doim yoqiq servis oyiga 24 × 31 = 744 soat ishlaydi — 750 soatlik limitga 6 soat qoladi.
- Railway Free: oyiga $5 kredit, karta kerak emas, "small apps that can sleep when idle", 0.5 GB RAM. Hobby: $5/oy, $5 foydalanish ichida; RAM $10/GB/oy, CPU $20/vCPU/oy, egress $0.05/GB; karta kerak ("requires the use of a post-paid card") ([Railway plans](https://docs.railway.com/pricing/plans)).
- Railway Serverless (uxlash) — servis sozlamasida yoqiladigan imkoniyat; chiquvchi trafik bo'lmasa 5–10 daqiqada uxlaydi; birinchi so'rov uyg'otadi, 502 qaytarishi mumkin, uyg'onish vaqti aytilmagan ([cost control](https://docs.railway.com/pricing/cost-control), [serverless](https://docs.railway.com/deployments/serverless)).
- Render Starter: $7/oy, hech qachon uxlamaydi (§3.3); Neon ishlatilgani uchun Render Postgres kerak emas → jami $7.

**Solishtirish**

| | A. Render free + ping (har 10–14 daq) | B. Render Starter | C. Railway Hobby | D. Railway Free |
|---|---|---|---|---|
| Narx | $0 | $7/oy | $5/oy (taxminan ichida qoladi*) | $0 |
| Karta | yo'q | kerak | kerak | yo'q |
| Cold start | ping ishlasa yo'q; ping kechiksa yana ~1 daq | yo'q | yo'q | uxlasa bor (vaqti noma'lum) |
| Qoidalar | AUP 9-band bilan "kulrang zona"; risk — topshirish paytida akkaunt to'xtatilishi | toza | toza | toza, lekin uxlashni o'chirib bo'ladimi — hujjatda aniq emas |
| Ko'chirish ishi | ping sozlash (~30 daq) | `render.yaml` da `plan: starter` (~5 daq) | yangi platforma: start buyrug'i, PORT, `RAILWAY_PUBLIC_DOMAIN` → `hosting.py`, webhook qayta (~2–4 soat) | C bilan bir xil |
| Qo'shimcha | 744/750 soat — chegarada | pre-deploy buyrug'i ham ochiladi | Railway ham yangi narsa o'rgatadi | ro'yxatdan o'tishda tekshirish kerak (Koyeb saboqi) |

\* Taxmin (AI hisobi, o'lchanmagan): Django + gunicorn 2 worker ~0.2–0.3 GB RAM → ~$2–3/oy RAM + kam CPU.

**Fikr (AI):** A — eng arzon, lekin "cheklovni chetlab o'tish"ga o'xshaydi va portfolio loyihasida buni yozish yaxshi ko'rinmaydi; risk topshirish kuniga to'g'ri kelishi mumkin. B — eng kam ish (bitta qator), lekin eng qimmat. C — dastlabki rejaga mos (decisions.md), arzonroq, lekin ko'chirish ishi bor. Tavsiya: **B yoki C**, faqat topshirishdan oldingi oyga (keyin free ga qaytarish mumkin). D ni C dan oldin ro'yxatdan o'tish sahifasida 5 daqiqa tekshirish arziydi.

### 3.6 Admin yuklagan rasmlar qayerda tursin (2026-12-20, OPEN_QUESTIONS #30)
**Usul:** qidiruv, keyin faqat rasmiy hujjat sahifalari o'qildi. Qidiruv natijasi Neon uchun 0,5 GB deb so'ralgan edi, rasmiy FAQ esa 1 GB deydi: raqamni har doim rasmiy sahifadan olamiz.

**Faktlar**
- Render free'da fayl tizimi vaqtinchalik: yuklangan rasm har deploy, restart va uyqudan keyin yo'qoladi; doimiy disk faqat pullik ([Render free](https://render.com/docs/free)).
- **Neon Object Storage**: S3 ga o'xshash fayl ombori, bepul tarifda loyihaga 5 GB; Frankfurt hududida bor; `public_read` bucket rasmni to'g'ridan-to'g'ri brauzerga beradi; so'rovlar bazani uyg'otmaydi; CDN yo'q ([overview](https://neon.com/docs/storage/overview), 2026-12-08; [buckets](https://neon.com/docs/storage/buckets)). Bizning baza ham Frankfurt'da (`eu-central-1`).
- Neon free trafigi: loyihaga 5 GB/oy, Postgres va Object Storage uchun **umumiy**; tugasa loyihaning bazasi ham oy oxirigacha to'xtaydi. Limit loyiha bo'yicha, akkauntda 100 tagacha loyiha ([plans](https://neon.com/docs/introduction/plans), [FAQ](https://neon.com/faqs/free-plan-limits-and-quotas)).
- Cloudflare R2: 10 GB bepul ([pricing](https://developers.cloudflare.com/r2/pricing/)), lekin yoqish uchun obuna "checkout flow" dan o'tish kerak ([get started](https://developers.cloudflare.com/r2/get-started/)); `r2.dev` manzili production uchun emas, o'z domen kerak ([public buckets](https://developers.cloudflare.com/r2/buckets/public-buckets/)).
- Supabase: 1 GB fayl, 5 GB trafik; bepul loyiha 1 hafta ishlatilmasa pauza qilinadi ([pricing](https://supabase.com/pricing)).
- ImageKit: 20 GB trafik ([plans](https://imagekit.io/plans)). O'zbekistondan ro'yxatdan o'tish mumkinligi **topilmadi**.

| | A. Neon Object Storage, alohida loyiha | B. Rasm Postgres jadvalida | C. Supabase | D. Cloudflare R2 | E. ImageKit |
|---|---|---|---|---|---|
| Yangi akkaunt | yo'q | yo'q | kerak | kerak | kerak |
| Bepul joy | 5 GB | 1 GB (baza bilan birga) | 1 GB | 10 GB | tekshirilmadi |
| Asosiy xavf | nisbatan yangi xizmat | rasm trafigi bazani to'xtatishi mumkin; har rasm Django orqali | 1 haftada pauza | checkout (karta so'ralishi mumkin), domen | O'zbekiston noma'lum |

**Fikr (AI): A.** Rasmlar uchun **alohida** Neon loyihasi: trafik limiti tugasa faqat yuklangan rasmlar chiqmaydi, sayt bazasi ishlayveradi. S3 standarti bo'lgani uchun keyin R2 yoki boshqasiga o'tish asosan sozlama o'zgarishi. Zaxira: B.
Tekshirilmagan: haqiqiy yuklash va O'zbekistondan ochilish tezligi (birinchi sinovda o'lchanadi); django-storages 1.14.6 Django 6 ni rasman ko'rsatmagan (PyPI), shuning uchun boto3 bilan sinab ko'riladi.

## 4. AI modellar / API lar
Kerak emas: PRD da AI funksiyasi yo'q.

## 5. Tavsiya (AI ning fikri, fakt emas)
1. **Stack: A — Django + HTMX + PostgreSQL; Alpine.js faqat kerak bo'lsa, kichik qo'shimcha sifatida.** Dasturchi Django ni biladi,
   vaqt xarita, qidiruv va deploy ga ketadi. HTMX serverdan natija olib keladi (qidiruv), Alpine esa faqat brauzerdagi
   ochish/yopish uchun. A2 (faqat Alpine) da qidiruv uchun `fetch` + JSON ni qo'lda yozish kerak — ko'proq JS.
   Django admin v0.3.0 dagi admin panelni deyarli tayyor beradi.
2. **Bot: Django ichida webhook** (bitta servis, bitta deploy, Django modellari to'g'ridan-to'g'ri). Bizning bot oddiy menyu —
   aiogram ning kuchli tomonlari (FSM, router) kerak emas, alohida jarayon esa ikkinchi servis talab qiladi. View tez 200 qaytarsin (§2.5).
3. **Xarita:** inline SVG + `svg-pan-zoom` (yoki `panzoom`); har zona `store_id` bilan; **har do'kon uchun havola**
   (`/map?store=12`) — TCM dagi `?location=` kabi; botdagi "Xaritada ko'rish" shu havolani ochadi.
4. **Qidiruv:** pg_trgm + qo'lda yozilgan ruscha sinonimlar + lotin/kirill transliteratsiyasi.
5. ⚠️ **2026-12-15 kechqurun eskirdi — §3.4 ga qarang (Koyeb bepul tarifi yangi akkauntlar uchun ochilmadi).**
   **Hosting (bepul byudjet qarori bo'yicha):** veb-ilova + bot — **Koyeb bepul** (1 servis yetadi, chunki bot ichkarida;
   Render ga qaraganda kamroq uxlaydi), **database — Neon** (Render Postgres 30 kunda o'chadi).
   **Agar dasturchi oyiga ~$5 sarflashga rozi bo'lsa** — Railway Hobby: uxlamaydi, Postgres ham bor, deploy oson.
   **Agar deploy ni chuqur o'rganish ustun bo'lsa** — Oracle Always Free VM ($0, doim yoqiq), lekin Linux sozlashga ~1 kun ketadi.
   Bu tanlov — byudjet qarorini (decisions.md: "faqat bepul") o'zgartirishi mumkin, shuning uchun dasturchi hal qiladi (OPEN_QUESTIONS #17, #18).
6. **Raqobat haqida:** Tashkent City Mall da yaxshi interaktiv xarita bor — GoodBuy ning farqi xarita emas, balki
   **Telegram Mini App + aksiyalar + ruscha/kirill so'zlarni tushunadigan qidiruv + bitta ishonchli ma'lumot manbai**.
   PRD §0 dagi g'oya shunga mos; PRD o'zgarmaydi.

## Manbalar
Barchasi 2026-12-15 da tekshirildi.
- Mahalliy: [voyage.uz — Tashkent City Mall](https://voyage.uz/guides/guide-tashkent-city-mall/), [afisha.uz — Samarqand Darvoza](https://www.afisha.uz/ru/places/samarqand-darvoza), [Yandex Maps — Tashkent City Mall](https://yandex.com/maps/org/tashkent_city_mall/18967724419/)
- Xalqaro: [The Dubai Mall services](https://thedubaimall.com/en/services), [Emaar — Dubai Mall](https://www.emaar.com/en/dubai-mall), [Dubai Mall app](https://apps.apple.com/ae/app/the-dubai-mall/id430795858), [Westfield app](https://www.westfield.com.au/sydney/news/36mZZiUkATaJNqrLFhVOFk/plan-your-journey-with-westfield-plus-app), [Westfield offers](https://www.westfield.com/en/united-states/gardenstateplaza/offers), [Mall of America sensory guide](https://mallofamerica.com/sites/default/files/2026-03/MOA_SensoryGuide2026.pdf), [Yango Maps — Dubai Mall inside](https://maps.yango.com/org/179980830021/inside/), [Mappedin pricing](https://mappedin.com/pricing), [FitGap — Mappedin](https://us.fitgap.com/products/003301/mappedin)
- Xarita: [svg-pan-zoom](https://github.com/bumbu/svg-pan-zoom), [svg-pan-zoom README](https://unpkg.com/svg-pan-zoom@3.6.2/README.md), [anvaka/panzoom](https://www.github.com/anvaka/panzoom), [svg.panzoom.js](https://github.com/svgdotjs/svg.panzoom.js)
- Qidiruv: [Django PostgreSQL lookups](https://docs.djangoproject.com/en/stable/ref/contrib/postgres/lookups/), [UzTransliterator](https://pypi.org/project/UzTransliterator), [arXiv 2205.09578](https://arxiv.org/abs/2205.09578), [alifbo](https://pypi.org/project/alifbo/)
- Telegram: [Mini Apps](https://core.telegram.org/bots/webapps), [Webhooks](https://core.telegram.org/bots/webhooks), [Bot API](https://core.telegram.org/bots/api), [aiogram webhook](https://docs.aiogram.dev/en/v3.33.0/dispatcher/webhook.html), [djangogram](https://github.com/ummataliyev/djangogram)
- Stack: [django-htmx tips](https://django-htmx.readthedocs.io/en/stable/tips.html), [django-htmx-patterns](https://github.com/spookylukey/django-htmx-patterns)
- 3-qism (2026-12-15): [Koyeb pricing FAQ (rasmiy)](https://www.koyeb.com/docs/faqs/pricing), [Koyeb pricing](https://www.koyeb.com/pricing), [agentdeals — Koyeb](https://agentdeals.dev/vendor/koyeb), [agentdeals — hosting 2026](https://agentdeals.dev/hosting-free-tier-comparison-2026), [snapdeploy 2026](https://snapdeploy.dev/blog/free-cloud-deployment-platforms-2026-comparison), [Render free](https://render.com/docs/free), [Render Python version](https://render.com/docs/python-version), [Render Django](https://render.com/docs/deploy-django), [Render env vars](https://render.com/docs/environment-variables), [Render health checks](https://render.com/docs/health-checks), [Render cold starts](https://render.com/articles/do-render-apps-sleep-or-have-cold-starts), [Render Python hosting](https://render.com/hosting/python)
- 4-qism (2026-12-15): [Render terms](https://render.com/terms), [Render AUP](https://render.com/acceptable-use), [Render free](https://render.com/docs/free), [Railway plans](https://docs.railway.com/pricing/plans), [Railway cost control](https://docs.railway.com/pricing/cost-control), [Railway serverless](https://docs.railway.com/deployments/serverless); qo'shimcha (3-tomon): [Render cold starts](https://render.com/articles/do-render-apps-sleep-or-have-cold-starts), [odown — keep Render awake](https://odown.com/blog/how-to-keep-a-render-free-service-from-sleeping/)
- Hosting: [Render free](https://render.com/docs/free), [Koyeb pricing FAQ](https://koyeb.com/docs/faq/pricing), [Koyeb forum](https://community.koyeb.com/t/deployment-keeps-sleeping/3300), [PythonAnywhere forum](https://www.pythonanywhere.com/forums/topic/36851/), [Vercel Hobby](https://vercel.com/docs/plans/hobby), [Vercel fair use](https://vercel.com/docs/limits/fair-use-guidelines), [Neon plans](https://neon.com/docs/introduction/plans), [Neon FAQ](https://neon.com/faqs/free-plan-limits-and-quotas), [Supabase pricing](https://supabase.com/pricing), [Supabase pausing](https://supabase.com/docs/guides/platform/project-pausing), [Cloudinary billing](https://cloudinary.com/documentation/billing_and_plans)
- 2-qism (2026-12-15): [tcmall.uz/ru/scheme](https://tcmall.uz/ru/scheme) (brauzerda ochildi), [riviera-mall.uz](https://riviera-mall.uz/) (brauzerda ochildi), [Mega Planet — Yandex](https://yandex.com.tr/maps/org/mega_planet/207923975714/inside/), [NEXT — kupi.com](https://www.kupi.com/en-ae/explore/uzbekistan/tashkent/next-mall), [Compass — afisha.uz](https://www.afisha.uz/ru/places/trts-compass), [Compass — goldenpages](https://www.goldenpages.uz/en/company/?Id=88167), [alpinejs.dev](https://alpinejs.dev/), [Alpine Start Here](https://alpinejs.dev/start-here), [PTB custom webhook (Django)](https://docs.python-telegram-bot.org/en/latest/examples.customwebhookbot.html), [Django async](https://docs.djangoproject.com/en/stable/topics/async/), [latenode forum](https://community.latenode.com/t/configuring-async-telegram-bot-webhooks-in-django-framework/32335), [Bot API changelog](https://core.telegram.org/bots/api-changelog), [Oracle Always Free](https://docs.oracle.com/iaas/Content/FreeTier/resourceref.htm), [InfoQ — Oracle limits](https://infoq.com/news/2026/07/oracle-cloud-free-tier-limits/), [Railway plans](https://docs.railway.com/pricing/plans), [Hetzner price adjustment](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/), [Better Stack — Hetzner](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/), [Render API hosting](https://render.com/hosting/apis), [Render cost article](https://render.com/articles/how-much-does-cloud-application-hosting-cost-for-small-businesses), [PythonAnywhere blog](https://blog.pythonanywhere.com/222/)
