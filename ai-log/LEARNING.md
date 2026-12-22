# Bilim bo'shliqlari jurnali (Learning log)

> AI siz so'ramagan texnik qaror qilganda yoki siz bilmagan narsa chiqqanda shu yerga yozadi.
> Bu fayl portfoliongizning eng qimmatli qismi: u nimani **o'rganganingizni** ko'rsatadi.
> `savol` buyrug'i bilan `needs review` mavzulari bo'yicha o'zingizni tekshiring.

<!-- Format:
## YYYY-MM-DD — <Mavzu> (masalan: SQLite va PostgreSQL)
- **Faza / stage:**
- **Qaror / vaziyat:** nima bo'ldi
- **Nega:** oddiy tilda tushuntirish
- **Muqobil:** nima tanlanmadi va qachon u yaxshiroq bo'lardi
- **Tekshiruv savoli:** ...
- **Holat:** needs review | understood
-->

## 2026-12-22 — Mobile-first: telefon uchun alohida bloklar va JS'siz "surib ko'riladigan" kartalar
- **Faza / stage:** 0.3.1 (dizayn tuzatish), `static/css/goodbuy.css`, `templates/stores/home.html`
- **Qaror / vaziyat:** Noutbukdagi aksiya lentasi va kartalari telefonga ham olib kelindi. Kartalar yonga suriladi: buni faqat CSS (`overflow-x: auto` + `scroll-snap`) qiladi, JavaScript yoki kutubxona qo'shilmadi. Bir xil kartalar HTML'da ikki joyda (telefon bloki va noutbuk bloki), CSS ulardan birini yashiradi.
- **Nega:** Ko'p odam saytga telefondan kiradi, lekin dizayn avval noutbuk uchun boyitilgan edi. Aksiya bir qarashda 3 savolga javob berishi kerak: qancha foyda (stiker), qayerda (do'kon, qavat), qachongacha (vaqt chizig'i, "N kun qoldi"). `scroll-snap` barcha zamonaviy brauzerlarda ishlaydi, JS kodsiz sahifa tez ochiladi.
- **Muqobil:** Swiper.js kabi slider kutubxona (avtomatik aylantirish, nuqtalar; lekin ~40 KB JS va yana bitta bog'liqlik). Bitta blokni CSS `order` bilan joyini almashtirish (HTML takrorlanmaydi, lekin blok boshqa ota-elementda turgani uchun bu yerda ishlamaydi).
- **Tekshiruv savoli:** Telefonda kartalar yonga suriladi, lekin biz bitta ham JavaScript qatori yozmadik. Bu nima hisobiga ishlaydi?
- **Holat:** understood — 2026-12-22 javobi: "CSS scroll-snap va overflow-x hisobiga ishlaydi". To'g'ri: `overflow-x: auto` qatorni yonga suriladigan qiladi, `scroll-snap` esa har kartani joyiga "yopishtirib" to'xtatadi.

## 2026-12-21 — Rasmlar va baza server diskida emas: vaqtinchalik va doimiy saqlash
- **Faza / stage:** Faza 4, Stage 3-6
- **Qaror / vaziyat:** Yuklangan rasm Render serverida emas, Neon Object Storage'da turadi.
- **Nega:** Render serverining diski vaqtinchalik: deploy yoki uyqudan keyin yangi, toza disk bilan boshlanadi.
- **Muqobil:** Render'ning doimiy diski (faqat pullik tarif).
- **Tekshiruv savoli:** Nega faylni Render serveriga emas, Neon'ga saqlaymiz?
- **Holat:** understood — 2026-12-21: sababni to'g'ri aytdi (deploy yoki uyqudan keyin yo'qoladi, Neon doimiy). Aniqlik: Render "vaqtinchalik baza" emas, vaqtinchalik **diskli server**; faqat diskka yozilgan fayllar yo'qoladi, do'konlar ro'yxati Neon bazasida bo'lgani uchun saqlanadi.

## 2026-12-20 — Yuklangan faylga ishonmaymiz: rasm qaytadan yasaladi
- **Faza / stage:** Faza 4, Stage 3-6 (`stores/pictures.py`, `stores/storage.py`)
- **Qaror / vaziyat:** Admin yuklagan rasm o'zidek saqlanmaydi: ochiladi, kichraytiriladi va faqat piksellari yangi WebP faylga ko'chiriladi. Fayl Render'da emas, Neon'dagi bucket'da turadi.
- **Nega:** Telefon surati ichida olingan joy (GPS) yozilgan bo'ladi, sayt uni hammaga tarqatib yuborardi. Fayl nomi `.jpg` bo'lishi uning rasm ekanini isbotlamaydi. Kichik fayl tez ochiladi va bepul trafikni tejaydi.
- **Muqobil:** `django-storages` (Django 6 ni rasman ko'rsatmagan); faylni o'zgartirmay saqlash (tez, lekin GPS va katta hajm qoladi).
- **Tekshiruv savoli:** Admin telefonda olingan 5 MB suratni yukladi. Nega uni o'zidek saqlamaymiz? Kamida ikkita sabab ayting.
- **Holat:** understood — 2026-12-21 (savol 1/8): soxta fayl, GPS, katta hajm va o'lchamni o'zi aytdi. Aniqlik: GPS — rasm ichidagi yashirin koordinata, joyning surati emas; kod buni qanday hal qilishi aytilmadi. Avval, 2026-12-20 javobi: "HEIC formati bo'lishi mumkin, kalitsiz rasm yuklanmaydi". HEIC sababga yaqin (brauzerlar ko'pi uni ocholmaydi, hozir bunday fayl rad etiladi). Kalit esa boshqa mavzu: u kim yozishini cheklaydi, rasm ichida nima borligini emas. Aytilmagani: GPS, hajm va trafik, soxta fayl.

## 2026-12-20 — Limit har bir kirish yo'liga kerak (sayt va bot)
- **Faza / stage:** Faza 4, Stage 3, mustaqil review (`bot/replies.py`, `analytics/record.py`)
- **Qaror / vaziyat:** Saytda so'rovlar limiti bor edi, botda yo'q. Endi har chat daqiqasiga 30 ta xabar yubora oladi.
- **Nega:** Sayt limiti brauzer so'rovining IP manziliga qaraydi. Bot xabarlari esa hammasi Telegram serveridan keladi, shuning uchun IP bo'yicha ajratib bo'lmaydi: bu yerda kalit chat ID bo'ladi. Webhook kaliti ham yordam bermaydi: u xabar Telegram'dan kelganini isbotlaydi, yozgan odam yomon niyatli emasligini emas.
- **Muqobil:** limitni faqat bazaga yozishga qo'yish (bot baribir har xabarda qidiruv qiladi, serverni band qiladi).
- **Tekshiruv savoli:** Saytda so'rovlar limiti bor edi. Nega u botni himoya qilmadi?
- **Holat:** understood — 2026-12-20 javobi: limit faqat ulangan joyda ishlaydi va IP bo'yicha sanaydi, bot boshqa joydan kiradi, u yerda IP yordam bermaydi. Ikkala sabab ham to'g'ri. Qo'shimcha: botda kalit sifatida IP o'rniga chat ID olinadi.

## 2026-12-20 — Hisoblab topiladigan ma'lumot bazada saqlanmaydi (bo'sh joylar)
- **Faza / stage:** Faza 4, Stage 3, F18 (`stores/rent.py`)
- **Qaror / vaziyat:** "Bo'sh joylar" uchun jadval yoki "bo'sh" belgisi qo'shilmadi. Ro'yxat har safar hisoblanadi: qavat rejasidagi zonalar minus do'konlarga biriktirilgan zonalar. Xarita, sahifa va bot bitta `free_units()` funksiyasidan oladi.
- **Nega:** Bitta fakt ikki joyda saqlansa, biri yangilanib, ikkinchisi unutiladi (single source of truth). Admin do'kon qo'shsa, joy ro'yxatdan o'zi chiqadi.
- **Muqobil:** `Unit` jadvali (maydon, narx, holat): buyurtmachi bu ma'lumotlarni bersa, kerak bo'ladi.
- **Tekshiruv savoli:** Admin A8 joyga yangi do'kon qo'shdi. Ijara sahifasidan A8 ni kim va qanday o'chiradi?
- **Holat:** needs review — 2026-12-20 javobi: "adminning o'zi olib tashlaydi". Yarmi to'g'ri: sabab adminning ishi (do'konni joyga biriktirish), lekin ro'yxatdan hech kim olib tashlamaydi, `free_units()` uni keyingi ochilishda hisobga qo'shmaydi.

## 2026-12-20 — Maxfiylik va'dasi kodda tekshiriladi: expired ≠ deleted
- **Faza / stage:** Faza 4, Stage 3, F17 (`goodbuy/ratelimit.py`, `templates/stores/privacy.html`)
- **Qaror / vaziyat:** Sahifaga "IP manzil 1 daqiqa turadi" deb yozilgan edi. Tekshirsak, Django'ning baza cache'i muddati o'tgan qatorni o'qimaydi, lekin o'chirmaydi (faqat 100 000 qatordan oshganda). Endi bazaga manzil emas, uning HMAC kodi yoziladi va tugagan hisoblar o'chiriladi.
- **Nega:** "Muddati o'tgan" va "o'chirilgan" boshqa-boshqa narsa. Oddiy hash yetmaydi: IPv4 manzillar 4 milliardcha, hammasini sinab, asl manzilni topish mumkin. HMAC esa SECRET_KEY ni ham talab qiladi.
- **Muqobil:** Redis (muddati o'tganini o'zi o'chiradi, lekin yana bitta xizmat); matnni yumshatish (muammo qolardi).
- **Tekshiruv savoli:** Nega IP manzilni oddiy SHA-256 bilan hash qilish yetarli emas, HMAC nima qo'shadi?
- **Holat:** understood (birinchi yarmi) — 2026-12-20: hash'ni ortga qaytarmasdan, hamma variantni sinab topish mumkinligini to'g'ri tushuntirdi. Aytilmagani: HMAC nima qo'shadi (SECRET_KEY bazada yo'q, shuning uchun faqat bazani olgan odam variantlarni sinay olmaydi).

## 2026-12-16 — Ko'p tilli sayt: gettext, til URL'da, ma'lumot uchun ikki ustun
- **Faza / stage:** Faza 4, Stage 2-5 (`goodbuy/urls.py`, `locale/ru/`, `scripts/i18n.py`, `bot/models.py`)
- **Qaror / vaziyat:** Interfeys matnlari shablonda `{% translate "Kategoriyalar" %}`, Python'da `_("...")` bilan o'raladi. Asl matn o'zbekcha; ruscha tarjima `django.po` faylida, Django esa ishlaganda uning kompilyatsiya qilingan `django.mo` nusxasini o'qiydi. Til URL'da: `/stores/` o'zbekcha, `/ru/stores/` ruscha. Do'kon tavsifi kabi ma'lumot bazada ikki ustunda (`description_uz`, `description_ru`), `store.description` faol tilni qaytaradi, rus ustuni bo'sh bo'lsa o'zbekchasini.
- **Nega:** Matnni koddan ajratsak, tarjimon kodga tegmaydi, yangi til esa yangi fayl bo'ladi. Til URL'da bo'lsa: (1) Telegram Web iframe'ida cookie bloklanadi, URL esa ishlaydi (#27 dan saboq); (2) ulashilgan havola o'z tilida ochiladi; (3) Google har tilni alohida sahifa sifatida ko'radi (2-6 SEO). Ruscha ko'plik shakllari uchtadan iborat (1 магазин, 3 магазина, 5 магазинов), shuning uchun `ngettext` va `blocktranslate count` ishlatiladi; o'zbekchada esa shakl bitta.
- **Muqobil:** cookie'da til (iframe'da ishlamaydi); kirill interfeysi transliteratsiya bilan (TZ so'ramagan, OPEN_QUESTIONS #28); `django-modeltranslation` (4 ta modelga ortiqcha kutubxona).
- **TZ bilan solishtirish saboqi:** PRD "3 til" degan edi, TZ esa "ikki til, kirill — qidiruvda" deydi. Har bosqichdan oldin buyurtmachining aynan so'zlarini qayta o'qish kerak.
- **Tekshiruv savoli:** Rus tilida "Hozircha aksiya yo'q" degan yangi yozuvni shablonga qo'shdingiz, lekin `.po` ga tarjima yozmadingiz. Rus foydalanuvchisi nimani ko'radi va CI nima qiladi?
- **Holat:** understood (qisman) — 2026-12-17: `tushuntir` dan keyingi savolga (bot tilini nima belgilaydi) to'g'ri javob berdi: chatda tanlangan til (`BotChat`) Telegram `language_code` dan ustun. Yozuvdagi asosiy savol (`.po` da tarjima unutilsa) hali so'ralmagan.

## 2026-12-16 — CI: testlar o'tmasa deploy chiqmasin (GitHub Actions + Render checksPass)
- **Faza / stage:** Faza 4, Stage 2 (`.github/workflows/ci.yml`, `render.yaml`)
- **Qaror / vaziyat:** Avval Render har push'da darhol deploy qilardi, testlar esa faqat bizning kompyuterda, "esdan chiqmasa" ishlardi. Endi har push'da GitHub Actions toza Linux mashinada PostgreSQL 17 ni ko'taradi, `requirements.txt` ni o'rnatadi, `makemigrations --check` (model o'zgarib, migratsiya unutilmaganmi) va 156 ta testni ishga tushiradi. Render `autoDeployTrigger: checksPass` bilan faqat check yashil bo'lsa deploy qiladi.
- **Nega:** Qoida odam xotirasiga emas, mashinaga topshirilsa ishonchli bo'ladi. CI yana bir narsani ushlaydi: "mening kompyuterimda ishlaydi" xatolari (`.env` dagi qiymat, o'rnatilgan, lekin `requirements.txt` da yo'q paket). CI bazasi job ichida yashaydi va job tugagach yo'qoladi, shuning uchun parol `goodbuy` bo'lishi xavfsiz: u sir emas.
- **Muqobil:** `build.sh` ichida testlarni ishga tushirish (Render build sekinlashadi va test bazasi uchun production Neon'ga ulanadi — xavfli); faqat lokal testlar (unutiladi). Qadamlar tartibi muhim: avval CI qo'shib yashil bo'lishini ko'ramiz, keyin `checksPass` — aks holda check yo'q commit umuman deploy bo'lmaydi.
- **Tekshiruv savoli:** Siz modelga yangi maydon qo'shdingiz, testlar lokal o'tdi, lekin `makemigrations` ni unutdingiz va push qildingiz. Nima bo'ladi: CI, Render va jonli sayt bilan?
- **Holat:** understood — 2026-12-21 (savol 2/8): zanjirni to'g'ri aytdi (migratsiya yo'q → qizil → deploy yo'q → xaridor eski versiyada). Aniqlik: tekshiradigan Render emas, GitHub Actions; Render faqat natijasini kutadi.

## 2026-12-16 — Mini App ma'lumotiga nega ishonib bo'lmaydi: initData va HMAC imzo
- **Faza / stage:** Faza 4, Stage 2-4 (`bot/webapp.py`, `/tg/auth/`)
- **Qaror / vaziyat:** Mini App ochilganda Telegram sahifaga `initData` beradi: foydalanuvchi (id, ism), `auth_date` va `hash`. Brauzerdagi JS uni `/tg/auth/` ga yuboradi; server `hash` ni bot tokeni bilan qayta hisoblaydi (HMAC-SHA-256). Mos kelsa va ma'lumot 1 soatdan eski bo'lmasa — foydalanuvchi id si yangi, bo'sh sessiyaga yoziladi. So'rov sahifadagi CSRF tokeni bilan keladi. Manzil bo'yicha daqiqasiga 60 ta so'rov chegarasi (hisob PostgreSQL jadvalida, ikkala gunicorn jarayoni uchun bitta).
- **Nega:** Brauzerda hamma narsani o'zgartirish mumkin: `initDataUnsafe.user.id = 1` deb yozish bir qator kod. HMAC imzoni esa faqat bot tokenini biladigan tomon — Telegram va bizning server — yasay oladi. Token faqat serverda (.env / Render), shuning uchun soxta id imzodan o'tmaydi. `auth_date` tekshiruvi eski, qayerdadir ushlab olingan ma'lumotni qayta ishlatishga yo'l qo'ymaydi. `compare_digest` taqqoslash vaqtidan hech narsa bilib bo'lmasligi uchun.
- **Muqobil:** `signature` (Ed25519) — tokeni yo'q uchinchi tomon tekshirishi uchun; bizga kerak emas. Har so'rovda tekshirish — oddiy sahifa so'rovlarida initData yuborilmaydi, shuning uchun bir marta tekshirib, sessiyada saqlaymiz.
- **Mustaqil ko'rib chiqish nimani o'rgatdi:** birinchi variantda `csrf_exempt` bor edi — "Telegram ichida CSRF yo'q" deb o'ylagandim. Lekin sahifa bizniki, token bor; usiz boshqa sayt foydalanuvchini *hujumchining* akkaunti bilan kiritib qo'yishi mumkin edi (login CSRF). Xavfli kodni boshqa ko'z bilan tekshirish shuning uchun kerak.
- **Tekshiruv savoli:** Kimdir brauzer konsolida `user.id` ni boshqa odamning id siga o'zgartirib `/tg/auth/` ga yubordi. Server buni qanday biladi va javob qanday bo'ladi?
- **Holat:** understood — 2026-12-16: dasturchi to'g'ri javob berdi (id o'zgarsa hash mos kelmaydi → 403, sessiya ochilmaydi). Aniqlik: hujumchi yangi hash yasay olmaydi, chunki buning uchun bot tokeni kerak, u faqat serverda.

## 2026-12-16 — Telegram bot tugmalari: reply keyboard, inline keyboard, web_app
- **Faza / stage:** Faza 4, Stage 2-3 (`bot/replies.py`)
- **Qaror / vaziyat:** Menyu — **reply keyboard** (yozish maydoni ostidagi doimiy tugmalar; bosilsa tugma matni botga xabar bo'lib keladi). Natijalardagi tugmalar — **inline keyboard** ichida **web_app** tugmalar: bosilsa sayt sahifasi (kartochka, xarita) Telegram ichida Mini App bo'lib ochiladi. **Callback** tugmalar ishlatilmadi. Menyuda bo'lmagan har qanday matn — qidiruv.
- **Nega:** Bizning webhook har bir xabarga bitta javobni HTTP javobning o'zida qaytaradi (tez va oddiy). Callback tugma bosilganda Telegram `answerCallbackQuery` ni kutadi — bu ikkinchi so'rov bo'lardi. Reply keyboard va web_app tugmalar bunga muhtoj emas. Foydalanuvchi matni HTML ga qo'yilishidan oldin escape qilinadi (`<b>` yozsa, qalin bo'lib qolmasin).
- **Muqobil:** callback tugmalar + `editMessageText` — bir xabar ichida "sahifalar" almashadi, chiroyliroq, lekin har bosishda 2 so'rov va holatni saqlash kerak. Ijarachi aksiya yuborganda (F13a) ko'p bosqichli dialog kerak bo'ladi — o'shanda qo'shamiz.
- **Tekshiruv savoli:** Foydalanuvchi botga "🏷 Aksiyalar" tugmasini bosdi. Bot buni qanday biladi va nega bu tugma callback emas?
- **Holat:** understood — 2026-12-16: dasturchi to'g'ri va to'liq javob berdi (reply tugma oddiy matn yuboradi, callback faqat inline tugmada, menyu doim ko'rinishi uchun reply keyboard). Qo'shimcha: matn emoji bilan keladi ("🏷 Aksiyalar"), bot uni `MENU` lug'atida aynan solishtiradi.

## 2026-12-16 — Muddati o'tgan aksiyani yashirish: cron emas, so'rovda filtr
- **Faza / stage:** Faza 4, Stage 2-1 (`promos/models.py`)
- **Qaror / vaziyat:** Aksiyada "faol" degan bayroq yo'q. Har bir so'rov `Promotion.objects.current()` orqali o'tadi: `starts_at <= hozir <= ends_at`, va do'kon yashirilgan bo'lsa uning aksiyasi ham chiqmaydi. `store` bo'sh bo'lsa — butun savdo markazi aksiyasi (alohida `is_mall_wide` maydoni yo'q).
- **Nega:** Bayroq bilan ishlasak, kimdir yoki nimadir uni o'z vaqtida o'chirishi kerak (har kecha ishlaydigan "cron" vazifa). Render free da bunday doimiy ishchi yo'q, u kechiksa muddati o'tgan aksiya ko'rinib qoladi. Vaqt bo'yicha filtr esa har doim to'g'ri: aksiya 23:59:59 da o'zi yo'qoladi. Ikki maydon bitta haqiqatni saqlasa (`store` va `is_mall_wide`), ular bir kun bir-biriga zid bo'lib qoladi.
- **Muqobil:** `is_active` bayroq + kunlik cron (Celery beat yoki Render Cron Job) — admin aksiyani muddatidan oldin to'xtatishi kerak bo'lsa, bayroq qo'shamiz (lekin baribir sana filtri bilan birga).
- **Tekshiruv savoli:** Aksiya 31-dekabr 23:59:59 da tugaydi. 1-yanvar 00:00:01 da sayt uni ko'rsatmasligi uchun qaysi kod ishlaydi va nega hech qanday "o'chirish" vazifasi kerak emas?
- **Holat:** understood (qisman) — 2026-12-16: dasturchi `current()` filtri, admin ko'rishi va yashirilgan do'kon qoidasini to'g'ri aytdi. Qo'shimcha qilindi: filtr har bir so'rovda hozirgi vaqt bilan qayta hisoblanadi, shuning uchun bazada hech narsa o'zgarishi shart emas.

## 2026-12-16 — Reliz tegi (git tag) va rollback
- **Faza / stage:** Faza 4, Stage 1b-8 (0.1.0 relizi)
- **Qaror / vaziyat:** Har bir relizga annotatsiyali teg qo'yiladi: `git tag -a v0.1.0 -m "..."` va `git push --tags`. Teg — bitta commitga qo'yilgan doimiy nom.
- **Nega:** 0.2.0 buzilsa, `v0.1.0` oxirgi ishlagan kodni darhol ko'rsatadi: Render'da shu commitni qayta deploy qilamiz (docs/DEPLOY.md, rollback), `git diff v0.1.0 v0.2.0` esa xatoni qidirish joyini toraytiradi. Commit hash ham shuni qiladi, lekin uni eslab qolish qiyin va u "reliz" ekanini aytmaydi.
- **Muqobil:** GitHub Releases (teg + izoh + fayllar) — portfolio uchun chiroyliroq, lekin asosi baribir teg; branch (`release/0.1`) — reliz keyin tuzatilib turadigan bo'lsa kerak, bizda emas.
- **Tekshiruv savoli:** Nega har bir relizga `git tag` qo'yamiz va 0.2.0 buzilsa u qanday yordam beradi?
- **Holat:** understood — 2026-12-16: dasturchi o'z so'zlari bilan to'g'ri javob berdi (oxirgi ishlagan kodga qaytish va `git diff v0.1.0 v0.2.0` bilan farqni ko'rish).
- **Qayta tekshiruv (2026-12-17, 0.2.0 relizidan keyin):** "`git tag -a` oddiy tegdan nimasi bilan farq qiladi?" — to'g'ri: annotatsiyali teg o'zi alohida obyekt, unda muallif, sana va xabar (`-m`) saqlanadi; oddiy teg esa commitga ko'rsatkich xolos. Holat: understood.

## 2026-12-16 — Bosh sahifada kategoriyalar: kim uchun va nega
- **Faza / stage:** Faza 4, Stage 1b-7 (tekshiruv savoli)
- **Qaror / vaziyat:** Bosh sahifaga kategoriyalar bloki qo'shiladi. TZ: "asosiy ma'lumot 2–3 bosishda".
- **Nega:** Kategoriya — yozish o'rniga bosish. Do'kon nomini bilmaydigan odam uchun qidiruvga nima yozishni o'ylash shart emas. Yo'l: kategoriya → do'kon → kartochka → "Xaritada ko'rish" (2–3 bosish). Ikkala xaridorga foydali: A (uyda, rejalashtiradi) nima borligini ko'radi; B (markaz ichida, shoshib) telefonda yozmasdan bitta bosish bilan topadi.
- **Muqobil:** faqat qidiruv qutisi — nomni biladiganlar uchun tez, lekin "nima yozay?" muammosini hal qilmaydi.
- **Tekshiruv savoli:** Nega kategoriyalar markaz ichidagi B xaridor uchun ham muhim? (Javob: 2026-12-16 — 2–3 bosish yo'li to'g'ri tushuntirildi, A uchun foydasi aytildi; B unutildi va MVP da "buyurtma berish" yo'q — A faqat tashrifni rejalashtiradi.)
- **Holat:** understood (qisman: B xaridorni ham hisobga olish kerak)

## 2026-12-16 — Rasm: stok foto, WebP va lazy loading
- **Faza / stage:** Faza 4, Stage 1b-7 (taklif)
- **Qaror / vaziyat:** Buyurtmachi "zamonaviy rasmlar"ni so'ragan, haqiqiy foto esa yo'q (OPEN_QUESTIONS #3). Bajarildi (1b-7): Unsplash rasmlari CDN dan to'g'ridan-to'g'ri WebP (`fm=webp&q=72&w=…`) — Pillow kerak bo'lmadi. Hero: `srcset` (720/1280), `fetchpriority="high"` va `<link rel="preload">`; pastdagi rasmlar `loading="lazy"`; hamma `<img>` da `width`/`height` — rasm yuklanguncha joy band bo'ladi, sahifa "sakramaydi" (CLS).
- **Nega:** Rasm "premium" taassurot beradi, lekin og'ir rasm Lighthouse ni tushiradi. WebP JPEG dan ~25–35% yengil; lazy loading ko'rinmayotgan rasmni keyin yuklaydi; birinchi ekrandagi asosiy rasm esa lazy bo'lmasligi kerak (LCP).
- **Muqobil:** ikonkalar (eng tez, lekin "premium" emas); AI bilan yaratilgan rasm (litsenziya noaniq, haqiqiy markazga o'xshamaydi).
- **Tekshiruv savoli:** Nega bosh sahifaning eng tepasidagi katta rasmga `loading="lazy"` qo'ymaslik kerak?
- **Holat:** understood — 2026-12-16: dasturchi to'g'ri javob berdi (hero birinchi ko'rinadi, lazy bo'lsa kech chiqadi va LCP/Lighthouse tushadi; pastdagilar lazy bo'lib trafik tejaydi). Qo'shimcha: brauzer lazy rasmni sahifa joylashuvi hisoblangandan keyingina so'raydi, preload esa uni HTML bilan birga so'ratadi.

## 2026-12-16 — Lokalizatsiya: sonlar kod uchun emas, odam uchun formatlanadi
- **Faza / stage:** Faza 4, Stage 1b-6 (`/map/`)
- **Qaror / vaziyat:** Sayt tili `uz`. Django shablonda kasr sonni o'zbekcha yozadi: `20,0`. Odam uchun to'g'ri, lekin SVG `x="20,0"` ni tushunmaydi — brauzer barcha nomlarni tashlab yubordi. Testlar o'tdi, xatoni faqat brauzer konsoli ko'rsatdi. Tuzatish: koordinatalar Python'da `f"{v:g}"` bilan (doim nuqta) tayyorlanadi; regressiya testi qo'shildi.
- **Nega:** Ma'lumot ikki xil o'quvchiga ketadi: odam (lokal format) va mashina — SVG, JSON, JS, CSS (doim nuqta). Ularni aralashtirmaslik kerak.
- **Muqobil:** `{% load l10n %}` va `|unlocalize` filtri — shablonda ham ishlaydi.
- **Tekshiruv savoli:** Nega testlar o'tdi-yu, xatoni brauzer topdi? Bunday xatoni test qanday ushlaydi?
- **Holat:** needs review

## 2026-12-16 — Xarita: reja (SVG) va ma'lumot (baza) alohida
- **Faza / stage:** Faza 4, Stage 1b-6
- **Qaror / vaziyat:** SVG faylda faqat qavat shakli va zonalar (`id="f1-a1"`). Do'kon nomi, belgisi va havolasi bazadan olinib, zona ustiga chiziladi. `Store.zone_id` ikkalasini bog'laydi; test har do'kon zonasi rejada borligini tekshiradi. Zoom — svg-pan-zoom, pinch — o'zimizning Pointer Events kodi. Har zona oddiy `<a>` havola, shuning uchun JS siz ham ishlaydi.
- **Nega:** Do'kon nomi o'zgarsa yoki boshqa joyga ko'chsa — admin panelda bitta maydon, rasm chizish shart emas. Ikki manba orasidagi "shartnoma" (zone_id) ni test qo'riqlaydi.
- **Muqobil:** Nomlarni SVG ichiga yozish (har o'zgarishda yangi fayl); rasm + image map (zoomda xira, qizil belgi yo'q); Leaflet (geografik xaritalar uchun, og'irroq).
- **Tekshiruv savoli:** Admin yangi do'kon qo'shib, zone_id ga `f1-a9` yozsa, lekin rejada bunday zona yo'q bo'lsa, xaritada nima bo'ladi va buni qanday oldini olsa bo'ladi?
- **Holat:** understood — 2026-12-21 (savol 7/8): ko'chirish faqat admin'da bo'lishini, nom SVG'da bo'lsa deploy kerakligini va joy ro'yxatdan tanlanishini to'g'ri aytdi. Aniqlik: ro'yxatdan tashqari serverda ham tekshiriladi (`Store.clean()`, `zone_id` takrorlanmas).

## 2026-12-16 — HTMX: bitta URL, ikki javob (to'liq sahifa va bo'lak) va `Vary`
- **Faza / stage:** Faza 4, Stage 1b-4 (`/stores/`)
- **Qaror / vaziyat:** Qidiruv formasi oddiy HTML forma (JS siz ham ishlaydi). HTMX yozish to'xtagach 300 ms kutib `GET /stores/?q=...` yuboradi va `HX-Request` sarlavhasini qo'shadi; server unda faqat natijalar bo'lagini qaytaradi, HTMX uni `#results` ga qo'yadi va manzil satrini yangilaydi (`hx-push-url`). Javobga `Vary: HX-Request` qo'shildi. HTMX fayli CDN dan emas, o'zimizdan (`static/js/`) — npm reyestridagi sha512 bilan tekshirib.
- **Nega:** Bitta URL — havolani ulashsa, xuddi shu natija ochiladi. `Vary` — brauzer/proksi keshi "bo'lak" javobni to'liq sahifa o'rniga bermasligi uchun (orqaga qaytganda yarim sahifa chiqib qolmasin). O'zimizdagi fayl — CDN o'zgarsa yoki bloklansa ham sayt ishlaydi; checksum — yuklangan fayl reyestrdagi bilan aynan bir xilligining isboti.
- **Muqobil:** React/Vue SPA — 14 do'kon uchun ortiqcha; oddiy `fetch` JS — ishlaydi, lekin har sahifa uchun qayta yoziladi.
- **Tekshiruv savoli:** Agar `Vary: HX-Request` bo'lmasa, foydalanuvchi qidiruvdan keyin boshqa sahifaga o'tib "orqaga" bossa nima ko'rishi mumkin?
- **Holat:** understood (2026-12-16: "brauzer keshda shu manzil ostida bo'lakni saqlaydi va orqaga bosilganda to'liq sahifa o'rniga stilsiz bo'lakni ko'rsatadi; Vary kesh uchun bo'lak va to'liq sahifani ajratadi" — to'liq)

## 2026-12-16 — Qidiruv: normalizatsiya, sinonimlar va "fallback" xato yozuv
- **Faza / stage:** Faza 4, Stage 1b-3 (`stores/search.py`)
- **Qaror / vaziyat:** Qidiruv 4 qadam: (1) so'zni bitta ko'rinishga keltirish — kichik harf, bitta apostrof, kirill → lotin; (2) kategoriya sinonimlari ("obuv" → Oyoq kiyim); (3) nom / sotadi / kategoriya bo'yicha topish va tartiblash; (4) hech narsa topilmasa — xato yozilgan so'zni taxmin qilish (difflib va pg_trgm).
- **Nega:** Bazada matn faqat lotinda, sinonimlar ham shu funksiyadan o'tadi — shuning uchun "обувь", "obuv", "OBUV" bitta so'zga aylanadi va solishtirish oddiy bo'ladi. pg_trgm so'zni 3 harfli bo'laklarga ajratib o'xshashlikni o'lchaydi; qisqa so'zlarda ("kofe" ~ "kolonka") adashadi, shuning uchun u faqat zaxira (fallback) sifatida ishlaydi. Qidiruv matni ORM ga parametr sifatida beriladi — SQL injection bo'lmaydi (testda `'; DROP TABLE` tekshirilgan).
- **Muqobil:** PostgreSQL full-text search — lug'at kerak, o'zbek lug'ati yo'q; Elasticsearch — 14 do'kon uchun juda katta.
- **Tekshiruv savoli:** Nega "kofe" qidirilganda pg_trgm ni har doim ishlatmadik, va "nova shos" baribir qanday topiladi?
- **Holat:** understood, qisman (2026-12-16: tartibni to'g'ri aytdi — avval nom, keyin mahsulot, topilmasa xato yozuv sifatida o'xshashlar. "Nega" qismi aytilmadi: har doim yoqilsa qisqa so'zlarda begona do'konlar chiqadi — "kofe" → "kolonka", "ko'ylak")

## 2026-12-16 — Migratsiya, PostgreSQL kengaytmasi (pg_trgm) va "idempotent" seed
- **Faza / stage:** Faza 4, Stage 1b-1/1b-2
- **Qaror / vaziyat:** Birinchi migratsiya `TrigramExtension()` bilan boshlanadi — u bazaga `pg_trgm` ni o'rnatadi. Demo ma'lumot `seed_demo` buyrug'i bilan har deploy da chaqiriladi, lekin faqat bo'sh bazaga yuklanadi.
- **Nega:** Migratsiya — bazaning tuzilishini koddagi modelga moslashtiradigan qadamlar ro'yxati; u git da turadi va har kompyuter/serverda bir xil ishlaydi. Kengaytmani ham migratsiyaga qo'yish "qo'lda bajarishni unutish" xavfini yo'qotadi. "Idempotent" — necha marta ishga tushirsang ham natija bir xil: `seed_demo` ikkinchi marta hech narsa qilmaydi, shuning uchun admin o'zgartirgan ma'lumot deploy da o'chib ketmaydi.
- **Muqobil:** `loaddata demo` har build da — oddiy, lekin har deploy ma'lumotni qaytadan yozadi.
- **Tekshiruv savoli:** Agar `build.sh` da `seed_demo` o'rniga `loaddata demo` bo'lsa, Stage 3 da admin do'kon nomini o'zgartirgandan keyin nima bo'ladi?
- **Holat:** understood (2026-12-16: "loaddata yozuvlarni ID bo'yicha qayta yozadi — o'zgartirilgan nom demo nomiga qaytadi, o'chirilgan do'kon qaytib keladi; seed_demo faqat bo'sh bazaga yuklaydi" — to'liq, o'chirilgan yozuv holatini ham o'zi qo'shdi)

## 2026-12-15 — SVG ni ekranga moslash: preserveAspectRatio (meet va slice)
- **Faza / stage:** Faza 4, Stage 1a (bosh sahifa banneri)
- **Qaror / vaziyat:** Banner 360×190 uchun chizilgan. Keng ekranda (560px) blok nisbati boshqa, shuning uchun `preserveAspectRatio="xMaxYMax meet"` tanlandi.
- **Nega:** `slice` — rasm blokni to'liq qoplaydi, ortiqchasi kesiladi (xarita tepasi kesilib qoldi). `meet` — rasm to'liq ko'rinadi, bo'sh joyni CSS gradient to'ldiradi; `xMaxYMax` — rasm o'ng pastga yopishadi, chapda matnga joy qoladi. Shu sababli matn ortidagi qorong'ilashtirish ham SVG dan CSS ga (`.hero::after`) ko'chirildi — aks holda u faqat rasm kengligida bo'lib, keskin chegara ko'rinardi.
- **Muqobil:** `slice` — fon fotosuratlari uchun yaxshi (kesilsa ham ma'nosi qoladi); `none` — cho'zadi (eski binolar rasmi shunday edi, shuning uchun qiyshiq ko'rinardi).
- **Tekshiruv savoli:** Agar banner `slice` bilan qolganida, 560px ekranda nima bo'lardi va nega?
- **Holat:** needs review

## 2026-12-15 — Build, pre-deploy va start: migrate qayerda ishlaydi
- **Faza / stage:** Faza 4, Stage 1a (`build.sh`, `render.yaml`)
- **Qaror / vaziyat:** Render free da pre-deploy buyrug'i yo'q, shuning uchun `migrate` build bosqichida (`build.sh`) ishlaydi.
- **Nega:** Deploy 3 bosqich: **build** (kutubxonalar, statik fayllar), **pre-deploy** (bazani yangilash — faqat pullik), **start** (server). `migrate` start da bo'lsa, har uyg'onishda (cold start) qo'shimcha vaqt ketadi. Build da bo'lsa — bir marta, yangi kod ishga tushishidan oldin. Shuning uchun migratsiyalar "orqaga mos" bo'lishi kerak: eski kod yangi bazada ham ishlay olsin.
- **Muqobil:** Pullik tarifda `preDeployCommand: python manage.py migrate`.
- **Tekshiruv savoli:** Render dagi rollback nima uchun bazani avtomatik qaytarmaydi va bu nima uchun xavfli?
- **Holat:** needs review

## 2026-12-15 — Infrastructure as code: render.yaml
- **Faza / stage:** Faza 4, Stage 1a
- **Qaror / vaziyat:** Render sozlamalari (tarif, region, buyruqlar, health check, env nomlari) dashboard da qo'lda emas, repodagi `render.yaml` da. Sirlar faylda emas (`sync: false`).
- **Nega:** Sozlama git da — kim, qachon, nimani o'zgartirgani ko'rinadi; boshqa odam bir tugma bilan qayta yarata oladi (AGENTS.md: DEPLOY.md "noldan"). Sir esa faylga yozilsa GitHub ga chiqib ketadi.
- **Muqobil:** Dashboard da qo'lda sozlash — tez, lekin takrorlab bo'lmaydi va hech qayerda yozilmaydi.
- **Tekshiruv savoli:** Nega `TELEGRAM_WEBHOOK_SECRET` uchun Render ning `generateValue` ini ishlatmadik?
- **Holat:** needs review

## 2026-12-15 — Sozlamalar .env dan va "fail closed"
- **Faza / stage:** Faza 4, Stage 1a (`goodbuy/settings.py`)
- **Qaror / vaziyat:** Barcha sirlar va muhitga bog'liq qiymatlar (`DJANGO_SECRET_KEY`, `DATABASE_URL`, `TELEGRAM_*`) environment dan olinadi. `DEBUG=0` bo'lib kalit yo'q bo'lsa, ilova umuman ishga tushmaydi. Webhook ham sir sozlanmagan bo'lsa hamma so'rovni 403 qiladi.
- **Nega:** "Fail closed" — sozlash xatosi bo'lsa, tizim xavfsiz tomonga yopiladi (ishlamaydi), "ochiq" ishlab ketmaydi. Kalitsiz production — sessiya va parollarni soxtalashtirish mumkin bo'ladi.
- **Muqobil:** Kodga sukut bo'yicha kalit yozish — tez, lekin GitHub ga chiqib ketadi va hamma deploy da bir xil bo'ladi.
- **Tekshiruv savoli:** Agar Koyeb da `TELEGRAM_WEBHOOK_SECRET` ni qo'yishni unutsak, bot nima qiladi va nega bu yaxshi?
- **Holat:** understood — 2026-12-21 (savol 3/8): token bilan nima qilish mumkinligi, git tarixi eski sirni saqlashi va birinchi ish tokenni almashtirish ekanini to'liq to'g'ri aytdi. "Fail closed" qismi so'ralmadi.

## 2026-12-15 — Webhook javobining o'zida Bot API metodi
- **Faza / stage:** Faza 4, Stage 1a (`bot/views.py`)
- **Qaror / vaziyat:** `/start` ga javob alohida `sendMessage` so'rovi bilan emas, webhook ning HTTP javobida `{"method": "sendMessage", ...}` JSON i bilan qaytariladi.
- **Nega:** Bitta so'rov kam — tezroq; Telegram 200 ni darhol oladi (qayta yubormaydi); token so'rov paytida kerak emas. Kamchiligi: xabar yetkazildimi — bilib bo'lmaydi.
- **Muqobil:** View ichida `requests.post(.../sendMessage)` — natijani bilamiz, lekin sekinroq va xato bo'lsa javob kechikadi.
- **Tekshiruv savoli:** Nega webhook view JSON buzilgan bo'lsa ham 200 qaytaradi?
- **Holat:** needs review

## 2026-12-15 — Shriftni loyiha ichiga qo'shish (self-hosting) va subset
- **Faza / stage:** Faza 3 (logo, mockup)
- **Qaror / vaziyat:** Manrope shrifti Google Fonts saytidan ulanmadi, balki `docs/design/fonts/` ga qo'shildi. `pyftsubset` bilan faqat kerakli harflar (lotin, o'zbek/rus kirill) qoldirildi va WOFF2 ga siqildi: 164 KB → 32 KB. `font-display: swap` va `<link rel="preload">`.
- **Nega:** Tashqi shrift = boshqa saytga qo'shimcha ulanish (DNS + TLS), sekin internetda kechikadi va foydalanuvchi ma'lumoti uchinchi tomonga ketadi. `swap` — shrift kelguncha matn tizim shriftida ko'rinadi, bo'sh joy qolmaydi. Litsenziya (OFL 1.1) shriftni loyihaga qo'shishga ruxsat beradi — `OFL.txt` yonida turishi shart.
- **Muqobil:** Google Fonts havolasi — eng oson, lekin yuqoridagi kamchiliklar bilan.
- **Tekshiruv savoli:** `font-display: swap` bo'lmasa, sekin internetda foydalanuvchi nimani ko'radi?
- **Holat:** needs review

## 2026-12-15 — Logo matnini vektor chiziqlarga (path) aylantirish
- **Faza / stage:** Faza 3 (logo)
- **Qaror / vaziyat:** `make_logos.py` "GoodBuy" va shiorni shriftdan `<path>` ga aylantiradi; logo SVG faylida shrift kerak emas.
- **Nega:** Favicon, bot avatari, boshqa saytlarda shrift o'rnatilmagan bo'ladi — `<text>` ishlatilsa, logo boshqa shriftda chiqadi. Skript bo'lgani uchun rang yoki shrift o'zgarsa, logo bir buyruq bilan qayta yasaladi. Bonus topilma: SVG atributida `fill="var(--x)"` ishlamaydi, `style="fill:var(--x)"` kerak.
- **Muqobil:** Figma/Illustrator da qo'lda chizish — chiroyliroq bo'lishi mumkin, lekin qayta yasash qo'lda.
- **Tekshiruv savoli:** Nega logo SVG ichida `<text>` emas, `<path>` ishlatdik?
- **Javob (2026-12-15):** "`<text>` shriftga bog'liq — shrift bo'lmasa logo boshqa shriftda chiqib buziladi; `<path>` da harflar shakl sifatida chizilgan, hamma joyda bir xil" — to'g'ri.
- **Holat:** understood

## 2026-12-15 — Webhook ni secret_token bilan himoyalash
- **Faza / stage:** Faza 3 (ARCHITECTURE.md §4.2, §5)
- **Qaror / vaziyat:** `setWebhook` da `secret_token` beriladi; Telegram har so'rovda uni `X-Telegram-Bot-Api-Secret-Token` sarlavhasida qaytaradi; view uni tekshiradi, noto'g'ri bo'lsa 403.
- **Nega:** `/bot/webhook/` — ochiq internet manzili. Sarlavha tekshirilmasa, istalgan odam soxta "xabar" yuborib botni ishlatishi mumkin.
- **Muqobil:** URL ichiga yashirin yo'l qo'yish (Telegram FAQ da bor) — ishlaydi, lekin URL loglarda ko'rinib qolishi mumkin.
- **Tekshiruv savoli:** Webhook ga kelgan so'rov rostdan Telegramdan ekanini qanday bilamiz?
- **Javob (2026-12-15):** "Telegram har so'rovda setWebhook da bergan maxfiy kalitni yuboradi, server tekshiradi, noto'g'ri bo'lsa 403; kalit .env da" — to'liq va to'g'ri.
- **Holat:** understood

## 2026-12-15 — CSS o'zgaruvchilari bilan palitra va yorug'/qorong'i rejim
- **Faza / stage:** Faza 3 (mockup)
- **Qaror / vaziyat:** Mockupda barcha ranglar `--bg`, `--text`, `--accent` kabi CSS o'zgaruvchilarida; palitra va mavzu `<html data-palette data-theme>` atributi bilan almashadi.
- **Nega:** Rang bitta joyda o'zgaradi, butun sahifa yangilanadi. Mini App da shu o'zgaruvchilarni Telegram bergan `--tg-theme-*` ranglariga ulash oson bo'ladi.
- **Muqobil:** Har element uchun rangni qo'lda yozish — 4 ta variant uchun 4 marta takror kod.
- **Tekshiruv savoli:** Foydalanuvchi Telegramni qorong'i rejimga o'tkazsa, Mini App ranglari qanday o'zgaradi?
- **Holat:** needs review

## 2026-12-15 — Hook nima va exit code nima uchun muhim
- **Faza / stage:** Faza 1 (shablonni sozlash)
- **Qaror / vaziyat:** `security_check.py` hooki `python3` bilan chaqirilardi, lekin Windows kompyuterda faqat `python` bor. Hook ishlamay qolgan va kodga yozilgan API kalitlarni bloklamayotgan edi. `if command -v python3 ...; then python3 ...; else python ...; fi` ko'rinishiga o'zgartirildi.
- **Nega:** Hook — AI har bir faylni o'zgartirishidan oldin avtomatik ishga tushadigan skript. U **exit code** bilan javob beradi: `0` = ruxsat, `2` = bloklash. Oddiy `python3 x || python x` yozilsa, python3 bloklaganda (exit 2) `||` ikkinchi buyruqni ishga tushiradi, u esa bo'sh kirish oladi va `0` qaytaradi — blok yo'qoladi. `if/else` faqat bittasini ishga tushiradi.
- **Muqobil:** Faqat `python` yozish — lekin macOS/Linux da ko'pincha faqat `python3` bor, u yerda buziladi.
- **Tekshiruv savoli:** Nega `python3 x || python x` xavfsizlik hooki uchun xavfli?
- **Holat:** needs review

## 2026-12-15 — Webhook va polling (Telegram bot)
- **Faza / stage:** Faza 2 (research)
- **Qaror / vaziyat:** Bot uchun webhook tavsiya qilindi (RESEARCH.md §2.4, §5).
- **Nega:** Polling — bot har bir necha soniyada Telegramdan "yangi xabar bormi?" deb so'raydi, buning uchun doim ishlab turadigan dastur kerak. Webhook — Telegram o'zi bizning HTTPS manzilimizga xabarni yuboradi; oddiy veb-server yetarli. Bepul hostingda doimiy jarayon qiyin, veb-server esa bor.
- **Muqobil:** Polling — lokal kompyuterda sinash uchun qulay (HTTPS kerak emas).
- **Tekshiruv savoli:** Nega webhook uchun HTTPS manzil kerak, polling uchun esa kerak emas?
- **Holat:** understood — 2026-12-21 (savol 4/8): farqini eshik qo'ng'irog'i misoli bilan to'g'ri tushuntirdi; uxlaydigan serverni faqat tashqi so'rov uyg'otishini va pollingda bot to'xtab qolishini o'zi aytdi.

## 2026-12-15 — Cold start ("uxlab qolish") bepul hostingda
- **Faza / stage:** Faza 2 (research)
- **Qaror / vaziyat:** Render bepul serveri 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onishi ~1 daqiqa (RESEARCH.md §3.1).
- **Nega:** Bepul xizmatlar resurs tejash uchun ishlatilmayotgan serverni to'xtatadi. Birinchi so'rov kelganda server qayta ishga tushadi — shu kutish "cold start". Mini App bir daqiqa ochilmasa, xaridor ketib qoladi.
- **Muqobil:** Pullik tarif (doim yoqiq) yoki uyqusi qisqaroq xizmat (Koyeb).
- **Tekshiruv savoli:** Nega Render bepul Postgres o'rniga Neon tavsiya qilindi?
- **Holat:** understood — 2026-12-21 (savol 6/8): uyqu sababini, bepul tarifda qolish sababini va Render Postgres muddati tugasa hamma ma'lumot yo'qolishini to'g'ri aytdi. Aniqlik: keyingi ochilishlar tez, chunki server allaqachon ishlab turibdi; aniq yechim — uxlamaydigan pullik tarif (~$7/oy).

## 2026-12-15 — HTMX va server-render
- **Faza / stage:** Faza 2 (research)
- **Qaror / vaziyat:** Stack A (Django + HTMX) tavsiya qilindi, React (B) emas.
- **Nega:** Server-render — sahifa HTML ko'rinishida serverda (Django shablonlari) tayyorlanadi. HTMX — HTML atributlari orqali sahifaning bir qismini serverdan qayta olib almashtiradi (masalan, qidiruv natijalari), JavaScript yozmasdan. Python/Django biladigan dasturchi uchun tez yo'l.
- **Muqobil:** React/Next.js — brauzerda ishlaydigan murakkab interfeyslar uchun kuchli, lekin JS va React o'rganish kerak.
- **Tekshiruv savoli:** HTMX bilan qidiruv natijasi qanday yangilanadi: brauzer butun sahifani qayta yuklaydimi?
- **Holat:** understood — 2026-12-21 (savol 5/8): server tayyor HTML bo'lak qaytarishini, 0,3 s kutish sababini va React o'rniga nega HTMX ekanini to'liq to'g'ri aytdi.

## 2026-12-16 — iframe ichida cookie nega ishlamaydi va token nima beradi

- **Mavzu:** third-party cookie, iframe, imzolangan token (Django `signing`)
- **Nima qaror qilindi:** Mini App kirishi cookie/sessiya o'rniga imzolangan token qaytaradi; sahifa uni `sessionStorage` da saqlaydi va `X-GoodBuy-TG` sarlavhasida yuboradi.
- **Nega:** Telegram Web va Desktop sahifamizni telegram.org ichidagi iframe'da ochadi. Brauzer uchun bu "begona sayt ichidagi sayt" — bunday joyda bizning cookie'larimiz bloklanadi (Safari, Chrome). Token esa cookie emas: uni JavaScript o'zi yuboradi, brauzer hech narsani avtomatik qo'shmaydi. Shu sababli CSRF ham kerak emas: hujumchi so'rov yuborsa token *uning o'z* sahifasiga qaytadi, qurbonni tizimga kiritmaydi.
- **Muqobil:** `SameSite=None` cookie — zamonaviy brauzerlar baribir to'sadi; har so'rovda initData yuborish — har gal HMAC va 1 soatda eskiradi.
- **Tekshiruv savoli:** Token `SECRET_KEY` bilan imzolangan. Kimdir token ichidagi id ni o'zgartirsa nima bo'ladi, va nega `SECRET_KEY` hech qachon kodga yozilmaydi?
- **Holat:** understood — 2026-12-21 (savol 8/8): iframe'da cookie bloklanishini, id o'zgarsa token rad etilishini va kalit chiqib ketsa istalgan id uchun token yasash mumkinligini to'g'ri aytdi. Aniqlik: token ichida id va imzo bor, kalitning o'zi yo'q.

## 2026-12-16 — X-Forwarded-For: qaysi qiymatga ishonsa bo'ladi

- **Mavzu:** reverse proxy, X-Forwarded-For, soxtalashtirish (spoofing)
- **Nima qaror qilindi:** So'rovlar chegarasi uchun foydalanuvchi manzili = sarlavhaning oxiridan 3-qiymati.
- **Nega:** Har bir proksi o'zidan oldingi manzilni ro'yxat oxiriga qo'shadi, lekin mijoz yuborgan qiymatlarni o'chirmaydi. Dasturchi tekshirdi: soxta `203.0.113.7` birinchi o'ringa tushdi (demak 1-qiymatni har kim yozadi), sarlavhasiz so'rovda 3 ta qiymat (demak Render 2 ta o'z qiymatini qo'shadi). Ishonchli qiymat — o'zimizning ishonchli proksilarimiz qo'shgan qiymatlardan bittasi oldingi.
- **Muqobil:** 1-qiymat (soxtalashtiriladi), oxirgi qiymat (Render'ning ichki manzili — hamma bitta "manzil"da qolardi).
- **Tekshiruv savoli:** Agar ertaga sayt Render'dan Cloudflare + boshqa hostingga ko'chsa, `client_ip` dagi raqam nega o'zgarishi mumkin va buni qanday tekshirasiz?
- **Holat:** needs review


## 2026-12-17 — SEO: sitemap, hreflang, canonical va structured data (JSON-LD)
- **Faza / stage:** Faza 4, Stage 2-6 (`goodbuy/seo.py`, `templates/base.html`, `tests/test_seo.py`)
- **Qaror / vaziyat:** `/robots.txt` qidiruv robotlariga admin va `/bot/` ni chetlab o'tishni aytadi va sitemap manzilini beradi. `/sitemap.xml` har sahifani ikki tilda ro'yxatlaydi, har birida "ruscha nusxasi mana bu" (`hreflang`). Har sahifa `<head>` ida: `canonical` (so'rov parametrisiz asosiy manzil), `hreflang` havolalari, `og:image`. Bosh sahifada savdo markazi, do'kon sahifasida do'kon haqida JSON-LD (schema.org): nom, telefon, ish vaqti, qaysi markaz ichida.
- **Nega:** Google sahifani o'qiydi, lekin "bu do'kon, soat 10 dan ochiq" ekanini matndan taxmin qiladi; JSON-LD buni aniq ma'lumot sifatida beradi (qidiruvda ish vaqti chiqishi mumkin). `canonical` bo'lmasa `/stores/?q=obuv` va `/stores/?q=kiyim` alohida "dublikat" sahifa bo'lib qoladi. `hreflang` bo'lmasa Google ruscha va o'zbekcha sahifani bir-birining nusxasi deb o'ylaydi. Manzillar `SITE_URL` dan, chunki Host sarlavhasini har kim soxtalashtira oladi.
- **Muqobil:** sitemap'ni qo'lda XML shablonda yozish (hreflang formatida xato qilish oson); JSON-LD ni shablonda `{{ }}` bilan yozish (do'kon tavsifidagi `"` yoki `</script>` JSON'ni buzadi — shuning uchun Python'da `json.dumps` + escape).
- **Tekshiruv savoli:** `/stores/?q=obuv` sahifasining `canonical` manzili qanday va nega Google uchun bu muhim?
- **Holat:** needs review — 2026-12-17: JSON-LD escape savoliga to'g'ri javob, lekin tushuntirish matni deyarli so'zma-so'z takrorlandi; o'z so'zlari bilan qayta so'rash kerak (masalan: escape bo'lmasa brauzer `</script>` ni ko'rib nima qiladi?). Canonical savoli hali so'ralmagan.
  **understood** (JSON-LD escape qismi) — 2026-12-17 17:13: o'z so'zlari bilan to'g'ri tushuntirdi: HTML parser `<script>` ichida JSON/JS ni tushunmaydi, qo'shtirnoqqa qaramay faqat `</script>` harflarini qidiradi; `\u003C` bo'lsa u harflar yo'q, skript tugamaydi. Canonical savoli hali so'ralmagan.

## 2026-12-17 — Bino ichida navigatsiya: nega "Siz shu yerdasiz" yo'q va xarita qanday yordam beradi
- **Faza / stage:** Faza 4, Stage 2 (tuzatish: `static/js/map.js`, `stores/views.py`, `stores/floormap.py`)
- **Qaror / vaziyat:** Dasturchi telefonda topdi: kartochkadan xaritaga o'tganda do'kon 2x kattalashib ochiladi, kirish va boshqa do'konlar ko'rinmaydi. Tuzatish (A variant): xarita butun qavatni ko'rsatadi, do'kon qizil miltillaydi; kirish, eskalator va hojatxona yozuv bilan; ostida yo'l matni "Kirish · 1-qavat → Eskalator → 2-qavat → do'kon".
- **Nega:** GPS bino ichida ishlamaydi (tom va devorlar signalni to'sadi, aniqlik 10–50 m), shuning uchun telefon odam qaysi do'kon oldida turganini bilmaydi. Haqiqiy "Siz shu yerdasiz" uchun joylarga QR kod (yoki Bluetooth beacon) qo'yiladi — TZ buni 2-bosqichga qo'ygan. Shuning uchun yo'lni hamma biladigan joydan — kirishdan boshlaymiz. Nomlar SVG faylga emas, sahifaga yoziladi: shunda rus tilida "Вход" chiqadi.
- **Muqobil:** B — yo'laklar bo'yicha chizilgan yo'l (graf + eng qisqa yo'l algoritmi, masalan BFS/Dijkstra; 1–2 kun, buyurtmachiga savol #29).
- **Saboq:** test "qizil belgi bor"ni tekshirgan, lekin foydalanuvchi uni *qanday ko'rishini* emas. Telefonda o'zingiz foydalanuvchi bo'lib sinash testni almashtirmaydi, to'ldiradi.
- **Tekshiruv savoli:** Nega biz "Kirish", "Eskalator" so'zlarini qavat SVG fayliga yozmay, sahifa shablonida chizdik?
- **Holat:** understood — 2026-12-17 18:14: o'z so'zlari bilan to'g'ri: SVG — bitta rasm fayli, unga yozilgan so'z rus sahifasida ham o'zbekcha qoladi; har til uchun alohida xarita chizishga to'g'ri kelardi.

## 2026-12-17 — Responsive dizayn: mobile-first va media query
- **Faza / stage:** Faza 4, Stage 2 (tuzatish: `static/css/goodbuy.css` oxiri, `home.html`, `detail.html`, `map.html`)
- **Qaror / vaziyat:** Noutbukda sayt 560 px tor ustun edi (`.page { max-width: 560px }`). Endi asosiy CSS telefon uchun qoladi, katta ekranlar uchun ikki "breakpoint": `@media (min-width: 768px)` (planshet: 720 px sahifa, kategoriyalar 4 ustun) va `@media (min-width: 1024px)` (noutbuk: 1120 px, ikki ustunli sahifalar CSS Grid bilan).
- **Nega:** *Mobile-first* — avval eng kichik ekran uchun yoziladi, keyin `min-width` bilan katta ekranga qo'shimcha qilinadi. Shunda telefon (asosiy foydalanuvchi, Telegram Mini App) hech qachon buzilmaydi: telefon katta ekran qoidalarini umuman o'qimaydi. `grid-template-columns: minmax(0, 1.7fr) minmax(0, 1fr)` — ustunlar nisbati 1.7:1, `minmax(0, …)` uzun so'z ustunni kengaytirib yubormasligi uchun. Rasm uchun `sizes` atributi brauzerga qaysi o'lchamdagi faylni yuklashni aytadi (telefonga 720 px, noutbukka 1280 px).
- **Muqobil:** desktop-first (`max-width` bilan kichraytirish — telefon ortiqcha CSS yuklaydi va xatoga moyil); alohida desktop shablonlari; Bootstrap/Tailwind.
- **Tekshiruv savoli:** Nega katta ekran qoidalarini `max-width` emas, `min-width` bilan yozdik, va bu Telegram Mini App'ga qanday ta'sir qiladi?
- **Holat:** needs review

## 2026-12-17 — Dizayn tizimi: rang o'zgaruvchilari, kontrast va "faqat noutbukda" qismlar
- **Faza / stage:** Faza 4, Stage 2 (`static/css/goodbuy.css`, `templates/base.html`, `templates/stores/home.html`, `templates/promos/_card.html`)
- **Qaror / vaziyat:** C dizayni qo'llandi va butun sayt rangi bir joyda — `:root` dagi CSS o'zgaruvchilarida (`--accent`, `--bg`...) — almashtirildi. Rangni City Mall'dan "andoza" qilib oldik, lekin aynan nusxa emas: ularning mis rangini (#BC7D6B) to'qroq qildik (#8F523F), chunki och mis kremda matn uchun yetarlicha o'qilmaydi. Noutbukdagi yangi qismlar `.wide` klassi bilan (telefonda `display: none`), telefondagi eski qismlar `.m-only` bilan (noutbukda yashirin).
- **Nega:** Rang o'zgaruvchida bo'lgani uchun 300 qator CSS'ni tegmasdan butun sayt rangi 20 qatorda o'zgardi. Kontrast (WCAG): oddiy matn fon bilan kamida 4.5:1 bo'lishi kerak, aks holda ko'zi zaif odam va quyoshda telefon ekranida o'qib bo'lmaydi; har rang juftligi skript bilan o'lchandi. Aksiya stikerida "−20%" faqat admin sarlavhaga yozgan bo'lsa chiqadi — biz raqam o'ylab topmaymiz.
- **Muqobil:** har sahifa uchun alohida desktop shablon (ikki nusxa — bittasi albatta eskiradi); rangni har joyda qo'lda almashtirish.
- **Tekshiruv savoli:** Nega City Mall'ning mis rangini aynan olmay, to'qroq qildik?
- **Holat:** understood — 2026-12-17 20:02: "ularning rangi fonda yaxshi o'qilmaydi" — to'g'ri, mohiyati shu. Keyingi safar o'lchovini ham ayting: matn fon bilan kamida 4.5:1 kontrastda bo'lishi kerak (WCAG).

## 2026-12-17 — Jonli tekshiruv: HEAD so'rovi, Lighthouse va ARIA
- **Faza / stage:** Faza 4, Stage 2-7 (`stores/views.py`, `promos/views.py`, `goodbuy/seo.py`, `static/css/goodbuy.css`, `stores/fixtures/make_floors.py`)
- **Qaror / vaziyat:** Jonli saytda `curl -I` (HEAD so'rovi) hamma sahifada 405 qaytardi, `/health/` da ham. `require_GET` → `require_safe` (GET + HEAD). Lighthouse (PageSpeed Insights orqali) ikki kamchilik topdi: telefondagi UZ/RU tugmasi och sarlavha ustida kontrasti yetarli emas (fon shaffofligi .55 → .8, kontrast ~3:1 → ~6:1); qavat rejasidagi `<g aria-label>` — `role` yo'q elementga `aria-label` qo'yish mumkin emas, olib tashlandi (ko'rinadigan tarjima nomlari bor).
- **Nega:** HEAD = "sahifa bormi?" deb so'rash, tanasiz faqat sarlavhalar. Uptime monitorlar (masalan UptimeRobot) va havola tekshiruvchilar shuni ishlatadi; 405 ko'rib "sayt ishlamayapti" deyishadi. Lighthouse — Google'ning avtomatik tekshiruvi (tezlik, accessibility, best practices, SEO); mahalliy emas, jonli saytda o'lchash kerak, chunki tezlik server va tarmoqqa bog'liq.
- **Muqobil:** HEAD'ni e'tiborsiz qoldirish (monitor qo'yganda yolg'on "down" signallar); `npx lighthouse` mahalliy (o'rnatish kerak, natija kompyuter tezligiga bog'liq).
- **Tekshiruv savoli:** Nega `/health/` sahifasi HEAD so'roviga ham 200 javob berishi kerak?
- **Holat:** understood (qisman) — 2026-12-17 22:20: "nega `/health/` versiyani qaytaradi?" savoliga to'g'ri: tashqaridan qaysi reliz ishlayotganini bilish va yangi kod yetib kelganini isbotlash. Aniqlik: 200 faqat ilova ishga tushib javob berayotganini ko'rsatadi, har bir sahifa xatosiz ekanini emas. HEAD savoli (uptime monitor) hali so'ralmagan.

## 2026-12-17 — Tekshiruv qayerda yashaydi: model `clean()` va admin formasi
- **Faza / stage:** Faza 4, Stage 3-1 (`stores/models.py` `Store.clean`, `stores/admin.py` `StoreAdminForm`, `tests/test_admin.py`)
- **Qaror / vaziyat:** Admin oldin zonani qo'lda yozardi (`f1-a12`). Format to'g'ri bo'lsa, rejada yo'q zona yoki boshqa qavatdagi zona ham saqlanib ketardi, xaritada esa do'kon ko'rinmay qolardi. Endi ikki qavat himoya bor: (1) `Store.clean()` zona tanlangan qavatning SVG rejasida borligini tekshiradi; (2) admin formasida zona ro'yxatdan tanlanadi, ro'yxatda esa faqat bo'sh zonalar qavatlar bo'yicha guruhlangan holda chiqadi.
- **Nega:** Qoida modelda bo'lsa, uni har qanday forma chaqiradi: admin, kelajakdagi F13a, import. Forma esa xatoga *yo'l qo'ymaydi* (tanlash ro'yxati), model esa xatoni *ushlaydi* (oxirgi chegara). Eslatma: `save()` o'zi `clean()` ni chaqirmaydi, `full_clean()` ni forma chaqiradi. Shuning uchun kod orqali saqlashda `full_clean()` ni o'zimiz chaqirishimiz kerak.
- **Muqobil:** faqat forma (boshqa yo'l bilan saqlangan ma'lumot tekshirilmaydi); bazada CHECK constraint (SVG fayl bazaga ko'rinmaydi, imkonsiz).
- **Topilma:** demo rejadagi 14 ta zonaning hammasi band edi, ya'ni F11 dagi "yangi do'kon qo'shish"ni ko'rsatib bo'lmasdi. Dasturchi rozi bo'ldi: har qavatga bitta bo'sh joy qo'shildi, xaritada "Ijaraga" deb ko'rinadi (decisions.md).
- **Tekshiruv savoli:** Agar kod ichida `Store.objects.create(zone_id="f9-x1", ...)` yozsak, `clean()` bizni himoya qiladimi? Nega?
- **Holat:** understood — 2026-12-18: to'g'ri: `create()` / `save()` `clean()` ni chaqirmaydi, ma'lumot to'g'ridan-to'g'ri bazaga yoziladi. Aniqlik: `clean()` faqat admin'da emas, har qanday `ModelForm` da (u `full_clean()` ni chaqiradi) va biz `full_clean()` ni o'zimiz chaqirganda ishlaydi. Bazaning o'z cheklovlari (`unique`, NOT NULL) esa `create()` da ham ishlaydi.

## 2026-12-18 — Login rate limit: brute force, lockout DoS va 429
- **Faza / stage:** Faza 4, Stage 3-2 (`goodbuy/adminlogin.py`, `goodbuy/ratelimit.py`, `tests/test_admin_login.py`)
- **Qaror / vaziyat:** `/admin/login/` ga xato urinishlar sanaladi: manzil + login uchun 15 daqiqada 5 ta, faqat manzil uchun 20 ta. Limit oshsa, Django parolni tekshirmasdan **429 Too Many Requests** sahifasini qaytaradi. Xato urinishlar Django'ning `user_login_failed` signalidan sanaladi, to'g'ri parol bilan kirilganda shu login hisobi nolga tushadi.
- **Nega:** *Brute force* — parolni ketma-ket taxmin qilish; cheklov bo'lmasa, dastur soniyasiga yuzlab urinish qiladi. Faqat login bo'yicha bloklash xavfli: hujumchi `admin` deb 5 marta yozib, haqiqiy adminni kiritmay qo'yadi (*lockout DoS*). Kalitga manzil qo'shilgani uchun faqat hujumchining o'zi bloklanadi. Bloklangandan keyin to'g'ri parol ham rad etiladi, aks holda javob farqidan qaysi taxmin to'g'ri ekanini bilib olish mumkin edi. *Signal* — Django "kirish muvaffaqiyatsiz bo'ldi" degan xabarni yuboradi, bizning funksiya uni eshitadi: login kodiga tegmasdan sanash mumkin.
- **Yo'l-yo'lakay topilgan xato:** `cache.incr()` saqlash muddatini 300 soniyaga tiklar ekan, shuning uchun 15 daqiqalik oyna amalda 5 daqiqa edi. Endi oyna tugash vaqti qiymat ichida saqlanadi (`docs/lessons.md`).
- **Muqobil:** `django-axes` (tayyor, lekin o'z jadvallari va ko'p sozlamalari bor, bitta admin uchun ortiqcha); CAPTCHA (tashqi xizmat).
- **Tekshiruv savoli:** Nega bloklangan foydalanuvchi to'g'ri parolni kiritsa ham 429 oladi, kirib keta olmaydi?
- **Holat:** understood — 2026-12-21: brute force'ni o'z so'zlari bilan to'g'ri tushuntirdi (dastur minglab parolni avtomatik sinaydi). Avval, 2026-12-18: *nima* bo'lishini to'g'ri aytdi (blokdan keyin to'g'ri parol ham o'tmaydi), lekin *nega* degan qismi yetishmadi: agar to'g'ri parol o'tib ketsa, hujumchi taxminlarni davom ettirib, javob 429 emas, 302 bo'lganda parolni topganini bilib olardi — blok ma'nosiz bo'lardi. Aniqlik: faqat IP emas, ikki kalit bor — manzil + login (5) va faqat manzil (20).

## 2026-12-18 — Audit jurnali: kim, qachon, nima (Django LogEntry)
- **Faza / stage:** Faza 4, Stage 3-3 (`stores/admin.py` `AuditLogAdmin`, `tests/test_audit.py`)
- **Qaror / vaziyat:** Django admin har qo'shish, o'zgartirish va o'chirishda o'zi `LogEntry` yozadi: foydalanuvchi, vaqt, obyekt, qaysi maydonlar o'zgargani. Biz faqat uni admin'da ko'rsatdik: filtrlar (amal, model, foydalanuvchi), qidiruv, sana bo'yicha. Jurnalni hech kim — hatto superuser ham — qo'sha, o'zgartira yoki o'chira olmaydi.
- **Nega:** Audit jurnalining qiymati — unga ishonish mumkinligida. Agar xato qilgan odam o'z yozuvini o'chira olsa, jurnal hech narsani isbotlamaydi. Tayyor narsa bor ekan, yangi model yozmaymiz (kamroq kod — kamroq xato).
- **Cheklovlar (halol):** faqat admin orqali qilingan o'zgarishlar yoziladi (`seed_demo`, shell yoki kelajakdagi bot yozilmaydi); eski va yangi qiymat emas, faqat maydon nomi saqlanadi; bazaga to'g'ridan-to'g'ri kira oladigan odam baribir o'zgartira oladi.
- **Muqobil:** `django-simple-history` / `django-auditlog` — eski va yangi qiymatlarni ham saqlaydi, lekin har model uchun qo'shimcha jadval; TZ buni so'ramagan.
- **Tekshiruv savoli:** Nega audit jurnalini superuser ham o'chira olmasligi kerak, axir u hamma narsaga ruxsatli-ku?
- **Holat:** understood — 2026-12-19: to'g'ri va mohiyatli: jurnal superuser'ning o'z harakatlarini ham yozadi; u o'chira olsa, o'z izlarini ham o'chiradi va jurnal hech narsani isbotlamaydi.

## 2026-12-19 — Birinchi admin: login ≠ ro'yxatdan o'tish; Shell'siz serverda superuser yaratish
- **Faza / stage:** Faza 4, Stage 3 (`stores/management/commands/ensure_admin.py`, `build.sh`, `docs/DEPLOY.md`)
- **Qaror / vaziyat:** Dasturchi jonli admin'ga kira olmadi: production bazada hali birorta foydalanuvchi yo'q edi. Login formasi faqat *mavjud* akkauntni tekshiradi, yangi nom kiritish uni yaratmaydi — shuning uchun "xato". Lokal bazada (Neon `dev`) yaratilgan akkaunt production'ga (Neon `main`) o'tmaydi: ular alohida bazalar. Endi `build.sh` har deployda `ensure_admin` ni ishga tushiradi: Render Environment'da `DJANGO_SUPERUSER_USERNAME` va `DJANGO_SUPERUSER_PASSWORD` bo'lsa va bunday foydalanuvchi yo'q bo'lsa — superuser yaratiladi.
- **Nega:** Render bepul tarifida Shell yo'q, `createsuperuser` ni serverda yozib bo'lmaydi. Buyruq *idempotent* (necha marta ishlasa ham natija bir xil): foydalanuvchi bor bo'lsa hech narsa qilmaydi va parolni almashtirmaydi. Parol kodda ham, git'da ham yo'q — faqat Render'da, kirgandan keyin u yerdan ham o'chiriladi (bazada parol xesh ko'rinishida saqlanadi, asl parol emas).
- **Muqobil:** lokal kompyuterdan production `DATABASE_URL` bilan `createsuperuser` (production manzili noutbukda — xavfli); parolli data migration (parol git'da qoladi).
- **Tekshiruv savoli:** Nega `ensure_admin` mavjud admin parolini Render'dagi qiymatga qaytarib yozmaydi?
- **Holat:** needs review

## 2026-12-19 — Analitika: event jadvali, beacon va "debounce" muammosi
- **Faza / stage:** Faza 4, Stage 3-4 (`analytics/`, `static/js/stats.js`)
- **Qaror / vaziyat:** Har bir harakat (qidiruv, kartochka, aksiyalar, xarita, qo'ng'iroq, Telegram, ulashish) `Event` jadvaliga bitta qator bo'lib yoziladi; hisobot ularni kun bo'yicha `GROUP BY` qiladi. Sahifa ko'rishlarni server o'zi sanaydi (view ichida). Server ko'ra olmaydigan ikki narsani brauzer `navigator.sendBeacon` bilan `POST /e/` ga yuboradi: (1) qidiruvning **yakuniy** so'zi, (2) saytdan chiqib ketadigan bosishlar (`tel:`, `t.me`, ulashish).
- **Nega:** Jonli qidiruv har 300 ms da so'rov yuboradi (debounce), shuning uchun server "ki", "kiy", "kiyim" ni ko'radi — hammasini yozsak top-10 axlat bo'ladi. Brauzer foydalanuvchi qachon tugatganini biladi (Enter, maydondan chiqish, natijani bosish). `sendBeacon` sahifa yopilayotganda ham so'rovni yetkazadi. Shaxsiy ma'lumot (IP, Telegram ID, User-Agent) saqlanmaydi: hisobot "nechta harakat"ni biladi, "kim"ni emas. Brauzerdan kelgan hamma narsa tekshiriladi: tur ro'yxatdan, do'kon bazadan, "topildi"ni server o'zi qidirib aniqlaydi.
- **Muqobil:** Google Analytics / Plausible (tayyor, chiroyli, lekin uchinchi tomon skripti, cookie va rozilik banneri; TZ "sodda" so'raydi); serverda "oldingi so'z bilan boshlansa — yangilash" (foydalanuvchini IP yoki cookie orqali tanish kerak — shaxsiy ma'lumot).
- **Tekshiruv savoli:** Nega qidiruv so'zini server har HTMX so'rovda yozmaydi, kartochka ko'rishni esa server o'zi yozadi?
- **Holat:** understood — 2026-12-20: to'liq to'g'ri: har harf so'rovi yozilsa ro'yxat chala so'zlarga to'ladi; yakuniy so'zni faqat brauzer biladi; kartochka ochish bitta harakat, server yozsa JS ishlamasa ham hisob yo'qolmaydi.

## 2026-12-20 — CI yashil ≠ deploy bo'ldi
- **Faza / stage:** Faza 4, Stage 3 (`.github/workflows/ci.yml`, `build.sh`, `ensure_admin.py`)
- **Qaror / vaziyat:** GitHub Actions yashil edi, Render deploy esa yiqildi. CI kodni vaqtinchalik toza bazada testlaydi; deploy `build.sh` ni haqiqiy baza va Render'dagi o'zgaruvchilar bilan ishga tushiradi. Xato faqat shu o'zgaruvchilarda ko'rindi: login bor, parol o'chirilgan.
- **Nega:** Bular ikki alohida bosqich. Build yiqilsa Render eski versiyani ishlatishda davom etadi, shuning uchun sayt o'chmadi, lekin yangilanmadi ham.
- **Muqobil:** CI'da `build.sh` ni ham ishga tushirish — ko'proq xato ushlanadi, lekin Render'dagi haqiqiy o'zgaruvchilar baribir boshqacha bo'lishi mumkin.
- **Tekshiruv savoli:** Deploy yiqilganda sayt nega ishlashda davom etdi, va nega CI bu xatoni ko'rmadi?
- **Holat:** understood (birinchi yarmi) — 2026-12-20: to'g'ri: Render yangi versiya tayyor bo'lmaguncha eskisini o'chirmaydi. Qo'shimcha: faqat kod eski qoladi, baza emas — `migrate` yiqilishdan oldin ishlab bo'lgan edi, shuning uchun migratsiyalar eski kodga ham mos bo'lishi shart. Savolning ikkinchi yarmi (CI nega ko'rmadi) chatda so'ralmadi.
