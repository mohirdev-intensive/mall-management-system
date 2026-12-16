# Ochiq savollar va kutilayotgan qarorlar

> Loyiha to'xtab qolmasligi uchun AI ba'zan biror narsani **taxmin qiladi**. Bu taxminlar yo'qolmasligi kerak:
> har biri shu yerga yoziladi, kim hal qilishi kerakligi bilan — **buyurtmachi** (stakeholder) yoki **dasturchi** (siz).
> Qaror qabul qilingach: holat `hal qilindi`, javob yoziladi va qaror `decisions.md` ga ko'chiriladi.

| # | Savol | Kim hal qiladi | Hozircha nima taxmin qilindi | Nega muhim | Holat | Javob |
|---|---|---|---|---|---|---|
| 1 | Qavatlar va do'konlar soni qancha? (TZ III) | buyurtmachi | Demo: GoodBuy, 1–2 qavat, 10–15 o'ylab topilgan do'kon | Xarita va ma'lumotlar bazasi hajmi | ochiq | |
| 2 | Qavat rejalari (DWG/PDF) va ijarachilar ro'yxati bormi? (TZ III) | buyurtmachi | SVG qavat rejasini o'zimiz soddalashtirib chizamiz | Interaktiv xarita shu rejaga bog'liq | ochiq | |
| 3 | Logotip, brendbuk, haqiqiy foto va dron videosi? (TZ III, xabar 2) | buyurtmachi | O'z GoodBuy logotipimiz, bepul stok foto/video | Premium ko'rinish | ochiq | |
| 4 | Kontent uchun kim mas'ul va moderatsiya tartibi qanday? (TZ III) | buyurtmachi | Bitta admin kiritadi va tasdiqlaydi | Admin panel va rollar hajmi | ochiq | |
| 5 | Byudjet chegarasi va ishga tushirish sanasi? (TZ III) | buyurtmachi | Portfolio uchun: 0 $ (faqat bepul hosting), muddat 1–2 hafta | Stack va hosting tanlovi | ochiq | |
| 6 | Kelajakdagi onlayn sotuvda sotuvchi kim: savdo markazi yoki har bir do'kon? (TZ III) | buyurtmachi | MVP da onlayn sotuv yo'q (TZ §9) | Marketplace arxitekturasi | ochiq | |
| 7 | 2-ovozli xabardagi "to'lov moslashgan" nimani anglatadi? | buyurtmachi | **ASSUMPTION:** "to'liq moslashgan" = telefon, planshet, kompyuterga moslashgan dizayn (dasturchi talqini) | To'lov MVP ga kirsa, doira butunlay o'zgaradi | ochiq | |
| 8 | Telegram botdan tashqari MVP ga yana qaysi modullar kiradi (admin panel hajmi, ijarachi kabineti, analitika)? | dasturchi | Xaridor uchun: qidiruv, kategoriyalar, kartochka, xarita, aksiyalar, bosh sahifa | 1–2 haftaga sig'ishi kerak | hal qilindi | Versiyalar: qidiruv+kartochka → kategoriyalar+aksiyalar → xarita → oddiy admin; analitika, kabinet keyin (2026-12-15, brainstorm/02) |
| 9 | Tillar: o'zbek (lotin/kirill) va rus — MVP da qaysilari? (TZ §6) | dasturchi | **ASSUMPTION:** MVP da faqat o'zbek (lotin); PRD 0.1 §6 | i18n arxitekturasi va qidiruv | hal qilindi | O'zbek lotin, kirill va rus — v0.2.0 da (2026-12-15, PRD 0.2) |
| 10 | Shablondagi kichik nomuvofiqliklar tuzatilsinmi? (`.claude/commands`, `.gemini/commands` "section 7" ga yo'naltiradi, aslida §8) | dasturchi | Tuzatilmagan | Mentor buyruqlari noto'g'ri bo'limni o'qishi mumkin | hal qilindi | Ha: 16 ta buyruq fayli §8 ga yo'naltirildi (2026-12-15) |
| 11 | Byudjet: pullik vositalar ishlatiladimi? | dasturchi | — | Hosting tanlovi | hal qilindi | Faqat bepul (2026-12-15) |
| 12 | Dizayn qayerda qilinadi? | dasturchi | — | Topshiriqda dizayn havolasi talab qilinadi | hal qilindi | Claude bilan HTML mockup (2026-12-15) |
| 13 | Telegram bot MVP ga kiradimi? | dasturchi | — | Backend va doimiy ishlovchi server kerak bo'ladi | hal qilindi | Ha (2026-12-15) |
| 14 | MVP dagi bot faqat Mini App ni ochadimi yoki TZ §4 dagi matnli menyu ham kerakmi? | buyurtmachi | **ASSUMPTION:** faqat `/start` + Mini App tugmasi | Botning hajmi va muddati | hal qilindi | Dasturchi TZ ning barcha MVP talablarini qilishga qaror qildi: to'liq TZ §4 menyusi v0.2.0 da (2026-12-15) |
| 15 | Mini App ni TZ 2-bosqichidan birinchi versiyaga olib kelamizmi? | dasturchi | — | TZ §9 dan chetga chiqish | hal qilindi | Ha, sababi decisions.md da (2026-12-15) |
| 16 | 12 kunga sig'masa, birinchi navbatda nima keyinga qoldiriladi? | dasturchi | Taklif: brainstorm/03 dagi tartib | v0.3.0 hajmi 3 kundan ancha katta | hal qilindi | 1–4 qisqartirildi; 5–6 zaxira (2026-12-15, brainstorm/03) |
| 17 | Stack va hosting: A (Django + HTMX, kerak bo'lsa Alpine) tanlanadimi; bot Django ichida webhook bo'ladimi; veb-ilova qayerda? | dasturchi | Tavsiya: A + Django ichida webhook, Koyeb bepul + Neon (RESEARCH.md §5) | Faza 3 ning birinchi qarori | hal qilindi | Research tavsiyasi tasdiqlandi: Django + HTMX + PostgreSQL (Neon), bot Django ichida webhook, hosting Koyeb bepul (2026-12-15, decisions.md) |
| 18 | Uxlamaydigan hosting uchun oyiga ~$5 sarflashga rozimisiz (Railway Hobby) yoki $0 da qolamizmi (Koyeb bepul / Oracle Always Free VM)? | dasturchi | $0 (decisions.md: faqat bepul) | Mini App birinchi ochilishdagi kechikish va deploy o'rganish chuqurligi | hal qilindi | Hozircha $0 (Koyeb bepul); deploy dan keyin cold start o'lchanadi, sezilarli bo'lsa topshirishdan oldin Railway ga o'tiladi (2026-12-15) |
| 19 | "Sezilarli kechikish" chegarasi qancha? | dasturchi | **ASSUMPTION:** ≥1 soat ishlatilmagandan keyin birinchi ochilish >5 soniya (3 ta o'lchovning medianasi) | Railway ga o'tish shu chegaraga bog'liq | hal qilindi | Ha, 5 s; bot /start javobi ham o'lchanadi (2026-12-15) |
| 20 | Premium rang palitrasi qaysi: A (fil suyagi + oltin) yoki B (to'q ko'k)? | dasturchi | Mockup da ikkalasi, Telegram yorug'/qorong'i rejimida (docs/design/) | Butun UI rangi | hal qilindi | B — to'q ko'k, brend uchun oltin (2026-12-15) |
| 21 | Logo varianti: 1 (sumka), 2 (xarita belgisi) yoki 3 (oltin plitka)? | dasturchi | `logo.svg` = 1-variant (vaqtincha, 2-variant bilan almashtirildi) | Bot avatari, favicon, bosh sahifa | hal qilindi | 2 — xarita belgisi (2026-12-15) |
| 22 | Hosting: Koyeb yopiq — Render free + Neon ga o'tamizmi (dasturchi taklifi)? | dasturchi | Hali tanlanmagan; reja ko'rsatildi (2026-12-15) | Birinchi deploy, `render.yaml`, `build.sh` | hal qilindi | Render free + Neon (dasturchi qarori, 2026-12-15) |
| 23 | Lokal ishlash uchun qaysi baza: Neon `dev` branch yoki lokal PostgreSQL 17? (`.env` dagi `DATABASE_URL` hozir Neon ga qaraydi) | dasturchi | Hech narsa ishga tushirilmadi | Lokal `migrate` production bazasiga yozib yubormasligi | hal qilindi | Neon `dev` branch; production manzili faqat Render da (dasturchi, 2026-12-15) |
| 24 | Cold start > 5 s (1-o'lchov > 26 s): qaysi variant — Render free + ping, Render Starter ($7), Railway Hobby ($5) yoki Railway Free? | dasturchi | Render free qoladi; yana 2 o'lchov qilinadi (RESEARCH.md §3.5) | Topshirishdagi birinchi ochilish, oylik xarajat, karta | ochiq | |
| 25 | Aksiyalar matni: buyurtmachining haqiqiy aksiyalari (matn, chegirma, muddat, banner) bormi? | buyurtmachi | O'ylab topilgan 6 ta demo aksiya (`promos/demo.py`), admin'da o'zgartiriladi (dasturchi, 2026-12-16) | Saytdagi aksiyalar ishonchli ko'rinishi | ochiq | |
