# Arxitektura — GoodBuy

> Faza 3. Asos: `PRD.md` 0.3, `RESEARCH.md`, `decisions.md`. Har bir muhim tanlov `decisions.md` da.
> Holat: draft, 2026-12-15. "Tekshirilmagan" deb belgilangan joylar Stage 1a da sinab ko'riladi.

## 1. Umumiy ko'rinish
```mermaid
flowchart LR
  Shopper[Xaridor<br/>telefon / noutbuk] -->|HTTPS| App
  TG[Telegram ilovasi] -->|Mini App ochadi| App
  TGAPI[Telegram Bot API] -->|webhook POST| App
  App -->|sendMessage| TGAPI
  Admin[Admin] -->|/admin| App
  subgraph Render [Render — 1 ta bepul web servis]
    App[Django ilova<br/>sahifalar + HTMX + bot webhook + admin]
  end
  App --> DB[(Neon PostgreSQL<br/>pg_trgm)]
  App -.->|v0.3.0, admin rasmlari| CDN[Neon Object Storage]
```

Bitta Django ilova hammasini qiladi: xaridor sahifalari, Mini App (xuddi shu sahifalar Telegram ichida), bot webhook i va admin panel.
Sababi: bitta servis — bitta deploy, Render bepul tarifiga sig'adi (decisions.md, RESEARCH.md §3.2, §3.4).

## 2. Stack
| Qatlam | Texnologiya | Qaror (decisions.md) |
|---|---|---|
| Til | Python 3.13 (lokal kompyuterda bor) | — |
| Backend | Django 6.1.x — eng so'nggi rasmiy versiya ([download](https://www.djangoproject.com/download/), 2026-12-15); aniq patch Stage 1a da `requirements.txt` ga yoziladi | Stack (2026-12-15) |
| Frontend | Django shablonlari + HTMX; kerak bo'lsa Alpine.js; o'z CSS (framework siz) | Stack |
| Xarita | Inline SVG + `svg-pan-zoom` | Stack |
| Database | PostgreSQL (Neon bepul), `pg_trgm` kengaytmasi | Hosting |
| Bot | Django view (webhook) + Bot API ga oddiy HTTPS so'rov (`requests`) | Stack; kutubxona tanlovi pastda §4.3 |
| Hosting | Render free web service (Frankfurt), `render.yaml` + `build.sh`, `gunicorn` — [Render Django guide](https://render.com/docs/deploy-django); Koyeb yopilgani uchun almashtirildi | Hosting |
| Statik fayllar | WhiteNoise (Django uchun keng tarqalgan usul; tekshirilmagan) | Stage 1a da |
| Admin rasmlari (v0.3.0) | Neon Object Storage, alohida loyiha (`stores/storage.py`) — Render diski doimiy emas (uxlaganda fayllar o'chadi) | 2026-12-20 (decisions.md) |
| Auth | Django `auth` (faqat admin; xaridor ro'yxatdan o'tmaydi) | PRD §6 |

## 3. Ma'lumotlar modeli
```mermaid
erDiagram
  FLOOR ||--o{ STORE : "joylashgan"
  CATEGORY ||--o{ STORE : "turkumi"
  STORE ||--o{ PROMOTION : "aksiyasi"
  STORE ||--o{ EVENT : "haqida"
  FLOOR {
    int number "1, 2"
    string name
    string svg_template "floors/floor-1.svg"
  }
  CATEGORY {
    string slug "oyoq-kiyim"
    string name_uz
    string name_ru
    text synonyms "obuv, poyabzal, туфли ..."
  }
  STORE {
    string slug
    string name
    text description_uz
    text description_ru
    text sells "nima sotadi: krossovka, etik ..."
    string zone_id "SVG dagi element id: f1-a12"
    string phone
    string telegram
    time opens_at
    time closes_at
    string photo
    bool is_active
    datetime updated_at
  }
  PROMOTION {
    string title_uz
    string title_ru
    text conditions
    datetime starts_at
    datetime ends_at
    string image
    bool is_mall_wide "store bo'sh = savdo markazi aksiyasi"
  }
  EVENT {
    string type "search, store_view, promo_view, map_open, call, telegram, share"
    string query "normallashtirilgan, faqat qidiruv"
    int results "natijalar soni, faqat qidiruv"
    string source "site, bot"
    string lang "uz, ru"
    datetime created_at
  }
```
- **Tillar (F9, 2026-12-16):** interfeys o'zbek lotin (`/stores/`) va rus (`/ru/stores/`); til URL da (`i18n_patterns`,
  `LocaleMiddleware`), cookie da emas. Interfeys matnlari — gettext (`locale/ru/LC_MESSAGES/django.po`, `scripts/i18n.py`);
  ma'lumot — `*_uz` / `*_ru` maydonlar, rus bo'sh bo'lsa o'zbekchasi (`goodbuy/i18n.py: pick`). Kirill saqlanmaydi va
  ko'rsatilmaydi: qidiruv uni lotinga o'giradi (`stores/search.py: normalize`). Bot: chat tili `BotChat` da, yo'q bo'lsa
  Telegram `language_code`.
- **Aksiya faolligi:** `starts_at <= hozir <= ends_at` — so'rovda filtr, alohida "o'chirish" ishi kerak emas (PRD F7).
- **"Hozir ochiq":** `opens_at`/`closes_at` va Toshkent vaqti (`Asia/Tashkent`) bilan hisoblanadi.
- **Audit (F14):** Django admin har bir o'zgarishni `LogEntry` ga yozadi (kim, qachon, nima) — alohida model yozilmaydi;
  Stage 3 da admin ichida ko'rinadigan qilinadi (Django ning standart imkoniyati; bu sessiyada manba bilan tekshirilmagan).
- **Analitika (F15, 2026-12-19):** `EVENT` jadvali (`analytics/`); hisobot — admin'dagi "Statistika" sahifasi, Toshkent vaqti
  bo'yicha kunlik guruhlash va top-10 so'z (`analytics/report.py`). Sahifa ko'rishlarni view'lar yozadi
  (`record_view`: faqat GET, robotlar sanalmaydi, bir manzildan 120/daq.); yakuniy qidiruv so'zi va aloqa bosishlarini
  brauzer `sendBeacon` bilan `POST /e/` ga yuboradi (`static/js/stats.js`). Bot qidiruvi, aksiyalar va xarita menyusi
  `source=bot`. Shaxsiy ma'lumot (IP, Telegram ID, User-Agent) yozilmaydi; 90 kundan eskisi `prune_events` (build.sh)
  bilan o'chiriladi. Sayt va Mini App farqlanmaydi (sahifa so'rovi buni bilmaydi).

## 4. Asosiy oqimlar (flows)

### 4.1 Qidiruv → kartochka → xarita
```mermaid
sequenceDiagram
  participant U as Xaridor
  participant D as Django
  participant P as PostgreSQL
  U->>D: "obuv" yozadi (HTMX, 300 ms kutib)
  D->>D: normalize: kichik harf, kirill→lotin, sinonim → "oyoq-kiyim"
  D->>P: nom / sotadi / kategoriya (icontains)
  D->>P: hech narsa yo'q bo'lsa: xato yozuv — sinonimga yaqin so'z, pg_trgm (name, sells)
  P-->>D: do'konlar
  D-->>U: natijalar bo'lagi (HTML)
  U->>D: kartochka /stores/nova-shoes/
  U->>D: "Xaritada ko'rish" → /map/?floor=1&store=nova-shoes
  D-->>U: 1-qavat SVG, zona f1-a12 qizil, shu joyga zoom
```

### 4.2 Telegram: bot → Mini App
1. Foydalanuvchi `/start` yuboradi → Telegram `POST /bot/webhook/` ga yuboradi.
2. View `X-Telegram-Bot-Api-Secret-Token` sarlavhasini tekshiradi ([Bot API](https://core.telegram.org/bots/api): `setWebhook` dagi `secret_token`) — begona so'rov rad etiladi.
3. View javobni **HTTP javobning o'zida** qaytaradi: `{"method": "sendMessage", ...}` — salom + "GoodBuy ni ochish" (web_app tugma); v0.2.0 da menyu. Ikkinchi so'rov va token kerak emas ([Bot API](https://core.telegram.org/bots/api): "Making requests when getting updates"). Webhook, buyruqlar va menyu tugmasi `python manage.py setup_bot` bilan o'rnatiladi.
4. Mini App = oddiy sahifa. `telegram-web-app.js` bor bo'lsa — Telegram ranglari (`--tg-theme-*`) va `BackButton` ishlatiladi; yo'q bo'lsa — oddiy brauzer rejimi.
5. "Xaritada ko'rish" (botda) → `https://<domain>/map/?store=<slug>` ni Mini App ichida ochadi.

### 4.3 Bot kutubxonasi
| Variant | Nega |
|---|---|
| **`requests` bilan to'g'ridan-to'g'ri Bot API (tavsiya)** | Bot 2 ta metod ishlatadi (`sendMessage`, `setWebhook`) + tugmalar JSON i; sinxron Django (WSGI) da ishlaydi; ASGI kerak emas; nima bo'layotgani ko'rinib turadi — o'rganish uchun yaxshi |
| python-telegram-bot | Rasmiy Django misoli bor, lekin ASGI + uvicorn + `sync_to_async` kerak (RESEARCH.md §2.4) — bizning oddiy bot uchun ortiqcha |

### 4.4 Admin o'zgartiradi (v0.3.0)
Admin `/admin/` → kirish (rate limit) → do'kon yoki aksiyani o'zgartiradi → `LogEntry` yoziladi → sayt va bot keyingi so'rovda yangi ma'lumotni ko'rsatadi (kesh yo'q).

### 4.5 Sahifalar (URL)
| URL | Sahifa | Versiya |
|---|---|---|
| `/` | Bosh sahifa | 0.0.1 (skelet) → 0.1.0 |
| `/stores/?q=&category=&floor=` | Katalog va qidiruv | 0.1.0 |
| `/stores/<slug>/` | Kartochka | 0.1.0 |
| `/map/?floor=&store=` | Xarita | 0.1.0 |
| `/promos/` | Aksiyalar | 0.2.0 |
| `/bot/webhook/` | Telegram webhook (POST) | 0.0.1 |
| `/health/` | `200` + versiya (AGENTS.md Faza 5); database ga murojaat qilmaydi — Neon uxlay olsin | 0.0.1 |
| `/sitemap.xml` | SEO | 0.2.0 |
| `/privacy/` | Maxfiylik siyosati | 0.3.0 |
| `/rent/` | Ijaraga bo'sh joylar va ma'muriyat aloqasi (`stores/rent.py`); `/map/?unit=<zona>` joyni qizil ko'rsatadi | 0.3.0 |
| `/admin/` | Admin | 0.3.0 (Django admin 0.0.1 dan bor, faqat lokal ishlatiladi) |

## 5. Xavfsizlik
- **Sirlar** faqat `.env` / Render Environment da: `DJANGO_SECRET_KEY`, `DATABASE_URL`, `TELEGRAM_BOT_TOKEN`,
  `TELEGRAM_WEBHOOK_SECRET`, `DJANGO_ALLOWED_HOSTS`. `.env.example` da qiymatsiz. Brauzerga hech qanday sir chiqmaydi.
- **Webhook:** `secret_token` sarlavhasi tekshiriladi; noto'g'risi → `403`.
- **Mini App `initData`** (v0.2.0): HMAC-SHA-256 bilan serverda tekshiriladi, `auth_date` eskirgani rad etiladi; test bilan (TODOS).
  MVP da xaridorning shaxsi kerak emas — tekshiruv analitikada `source=telegram` ni ishonchli qilish uchun.
- **Freym (iframe):** Telegram Web Mini App ni iframe ichida ko'rsatadi; sahifalar `frame-ancestors` bilan faqat Telegram ga ruxsat beradi (`stores/telegram_frame.py`), admin esa `DENY`.
- **Admin:** faqat `is_staff`; login formasida rate limiting (Stage 3, AGENTS.md §7); `DEBUG=False` productionda; HTTPS (Render).
- **Kiritilgan ma'lumot:** Django ORM (SQL qo'lda yozilmaydi), shablonlar avtomatik escape qiladi, qidiruv so'zi uzunligi cheklanadi.
- **Mustaqil review:** auth va webhook kodi chiqarishdan oldin boshqa sessiyada tekshiriladi (AGENTS.md §7).

## 6. Papkalar tuzilmasi
```text
goodbuy/                 Django loyiha: settings.py, urls.py, wsgi.py
stores/                  Floor, Category, Store; katalog, qidiruv, kartochka, xarita
  search.py              normalize + sinonim + pg_trgm
  hours.py               "hozir ochiq" hisob
promos/                  Promotion (v0.2.0)
bot/                     webhook view, telegram.py (Bot API so'rovlari), keyboards.py
analytics/               Event (v0.3.0)
templates/               base.html, stores/*.html, partials/*.html (HTMX bo'laklari)
static/
  css/goodbuy.css        palitra CSS o'zgaruvchilari (yorug'/qorong'i, Telegram ranglari)
  js/map.js              svg-pan-zoom + zona ajratish
  svg/floor-1.svg, floor-2.svg
fixtures/demo.json       10–15 o'ylab topilgan do'kon (demo ma'lumot)
tests/
docs/design/             HTML mockup
```

## 7. Ochiq texnik savollar (Stage 1a da hal qilinadi)
- Render build bosqichi Neon ga ulana oladimi (`migrate`) — hujjatda aytilmagan, birinchi deploy da tekshiriladi.
- Neon ga ulanish: `DATABASE_URL` + `dj-database-url` (keng tarqalgan; tekshirilmagan).
- Qavat SVG lari: o'zimiz chizamiz (OPEN_QUESTIONS #2) — oddiy to'rtburchak zonalar.
