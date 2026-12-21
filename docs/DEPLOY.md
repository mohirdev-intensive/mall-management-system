# Deploy

> Faza 5. Boshqa odam shu fayl bo'yicha loyihani noldan ishga tushira olishi kerak.
> Holat (2026-12-21): 0.3.0 jonli saytda, `/health/` → `{"status": "ok", "version": "0.3.0"}`. Hujjat kod, `render.yaml` va `.env.example` bilan solishtirildi. Render'dagi **Rollback** tugmasi hali amalda sinalmagan.

- **Jonli havola:** https://goodbuy-kzdm.onrender.com (birinchi deploy: 2026-12-15)
- **Hosting:** Render free web service (Frankfurt) + Neon PostgreSQL (bepul) — `docs/decisions.md`
- **Kerakli environment o'zgaruvchilar:** `.env.example` ga qarang, haqiqiy qiymatlarni hech qayerga yozmang
- **Konfiguratsiya fayllari:** `render.yaml` (Blueprint), `build.sh` (build: install, collectstatic, migrate, kesh jadvali, demo ma'lumot faqat bo'sh bazaga, eski statistika va chatlarni tozalash, birinchi admin), `.python-version` (3.13)

## Render free cheklovlari (ta'sir qiladiganlari)
- 15 daqiqa so'rov bo'lmasa uxlaydi, uyg'onish ~1 daqiqa — birinchi ochilish sekin.
- Shell (SSH) yo'q → bot sozlash buyrug'i (`setup_bot`) o'z kompyuterdan ishga tushiriladi.
- Pre-deploy buyrug'i faqat pullik tarifda → `migrate` `build.sh` ichida.
- Oyiga 750 soat (1 servis uchun yetadi); karta qo'shilmagan bo'lsa limit oshsa servis oy oxirigacha to'xtaydi.

## Birinchi deploy (bir marta)
1. **Neon:** `main` branch — production bazasi; `dev` branch — lokal ishlash uchun. Production manzili faqat Render ga kiritiladi,
   lokal `.env` da faqat `dev` manzili.
2. **Webhook siri** — faqat `A-Z a-z 0-9 _ -` (Telegram qoidasi), o'z kompyuteringizda yasang:
   `python -c "import secrets; print(secrets.token_urlsafe(32))"` → lokal `.env` dagi `TELEGRAM_WEBHOOK_SECRET` ga va Render ga bir xil qiymat.
3. **Render:** akkaunt → GitHub ni ulash (repo private bo'lsa, faqat shu repo ga ruxsat) → **New → Blueprint** → repo ni tanlash.
   Render `render.yaml` ni o'qiydi va `sync: false` qiymatlarni so'raydi: `DATABASE_URL` (Neon main, `?sslmode=require` bilan),
   `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`, `DJANGO_SUPERUSER_USERNAME` va `DJANGO_SUPERUSER_PASSWORD` ("Birinchi admin" bo'limi),
   uchta `AWS_...` ("Admin rasmlari" bo'limi). `DJANGO_SECRET_KEY` ni Render o'zi yasaydi, `AWS_REGION` va `MEDIA_BUCKET` `render.yaml` da.
4. **Build log:** Dashboard → servis → **Events** → deploy → **Logs** (yoki chap menyu **Logs**). Ketma-ketlik:
   `pip install` → `N static files copied` → `Operations to perform` / `Applying ...` yoki `No migrations to apply` (demak Neon ga ulandi)
   → `Build successful` → `gunicorn` ishga tushdi → `Your service is live`. Neon ulanmasa build `OperationalError` bilan to'xtaydi va
   eski versiya ishlashda davom etadi. Neon tomonda: Neon Console → `main` branch → **Tables** da `django_migrations` jadvali paydo bo'ladi.
5. **Tekshiruv:** `https://<servis>.onrender.com/health/` → `{"status": "ok", "version": "..."}`; bosh sahifa ochiladi;
   `http://` → `https://` ga yo'naltiriladi (cheksiz yo'naltirish bo'lmasligi kerak).
6. **Bot** (o'z kompyuterdan, `.env` da token va o'sha webhook siri bilan; tarmoq xatosi bo'lsa shunchaki qayta ishga tushiring):
   `.venv\Scripts\python manage.py setup_bot --url https://<servis>.onrender.com`
   → `getWebhookInfo` da `url` to'g'ri, `last error` yo'q. Telegramda `/start` → "GoodBuy ni ochish" → Mini App ochiladi.

## Birinchi admin (bir marta, Stage 3)
Render free da Shell yo'q, shuning uchun `createsuperuser` ni serverda yozib bo'lmaydi. Uning o'rniga `build.sh`
har deployda `python manage.py ensure_admin` ni ishga tushiradi (`stores/management/commands/ensure_admin.py`):
1. Render Dashboard → servis → **Environment** → qo'shing: `DJANGO_SUPERUSER_USERNAME` (masalan `mall-admin`) va
   `DJANGO_SUPERUSER_PASSWORD` (kamida 8 belgi, faqat raqam emas, oddiy so'z emas — Django tekshiradi). Parolni chatga,
   kodga yoki skrinshotga yozmang. `DJANGO_SUPERUSER_EMAIL` ixtiyoriy.
2. **Save, rebuild, and deploy** (yoki keyingi push). Build log'da: `ensure_admin: superuser 'mall-admin' created`.
   Parol zaif bo'lsa build `password rejected` bilan to'xtaydi, eski versiya ishlashda davom etadi — kuchliroq parol qo'yib qayta deploy.
3. `https://<servis>.onrender.com/admin/` → shu login va parol bilan kiring.
4. Kirgandan keyin Render'dan `DJANGO_SUPERUSER_PASSWORD` ni **o'chiring** (parol endi bazada xeshlangan holda; Render'da ochiq turishi shart emas).
   Keyingi deploylarda log: `no DJANGO_SUPERUSER_* set, skipped` yoki `exists, nothing changed`.
   `DJANGO_SUPERUSER_USERNAME` qolsa ham bo'ladi (2026-12-20 gacha bu build'ni to'xtatardi: `set both ...`).
- Buyruq mavjud foydalanuvchining parolini **hech qachon** o'zgartirmaydi. Parolni admin ichida o'zgartiring:
  o'ng yuqorida **Parolni o'zgartirish**. Parol unutilsa: Render'da boshqa `DJANGO_SUPERUSER_USERNAME`, yangi `DJANGO_SUPERUSER_PASSWORD`
  va `DJANGO_SUPERUSER_RECOVER=1` qo'yib deploy qiling, yangi admin bilan kirib eskisining parolini **Users** bo'limida almashtiring.
  Keyin parol va `RECOVER` ni Render'dan o'chiring. `RECOVER` siz buyruq ikkinchi admin yaratmaydi (2026-12-20).
- Lokal (Neon `dev`): `.venv\Scripts\python manage.py createsuperuser` — bu boshqa baza, jonli saytga ta'sir qilmaydi.
- 5 ta xato urinishdan keyin login 15 daqiqaga bloklanadi (3-2) — parolni shoshmasdan kiriting.

## Admin rasmlari (bir marta, Stage 3-6)
Rasmlar Neon'ning alohida `goodbuy-media` loyihasida (Object Storage, Frankfurt): `goodbuy` bucket — jonli sayt, `goodbuy-dev` — lokal. Ikkalasi `public_read`.
1. Neon Console → `goodbuy-media` → **Connect** → **Storage** → **Parameters only** → **Copy credentials**.
2. Render → servis → **Environment**: shu 4 ta `AWS_...` qator va `MEDIA_BUCKET=goodbuy` (lokal `.env` da `goodbuy-dev`). Saqlab, qayta deploy.
   Qiymat qo'shtirnoqsiz yoziladi (`https://...`, `"https://..."` emas); qo'shtirnoq qolib ketsa ham kod uni olib tashlaydi (2026-12-20).
3. Tekshirish: admin → do'kon → "Rasm yuklash" → saqlash → do'kon sahifasida rasm chiqadi.
- Sozlanmagan bo'lsa sayt ishlayveradi, faqat rasm saqlashda "Rasm ombori javob bermadi" xabari chiqadi.
- Bepul trafik oyiga 5 GB; tugasa yuklangan rasmlar oy oxirigacha ochilmaydi, baza (boshqa loyiha) ishlayveradi.
- Rollback: eski versiya `upload` ustunini bilmaydi va demo rasmlarni ko'rsatadi; ustunda baza darajasidagi bo'sh qiymat (`db_default`) bor, shuning uchun eski kod ham do'kon qo'sha oladi.

## Keyingi deploylar
`main` ga push → GitHub Actions **CI** (`.github/workflows/ci.yml`): PostgreSQL 17 bilan `makemigrations --check`
va barcha testlar. Render `autoDeployTrigger: checksPass` bilan faqat CI yashil bo'lsa deploy qiladi
(render.com/docs/deploys, 2026-12-16: check umuman bo'lmasa ham deploy **bo'lmaydi**). CI qizil bo'lsa: GitHub → Actions →
xato qadamni o'qing, tuzating, yana push qiling; sayt eski versiyada ishlab turadi.
Push dan oldin lokal testlar ham foydali (`.venv\Scripts\python manage.py test`). Deploy dan keyin `/health/` dagi
`version` yangi `VERSION` ga tengligini tekshiring.
- **Shoshilinch deploy CI siz** (masalan GitHub Actions ishlamay qolsa): Render Dashboard → servis → **Manual Deploy →
  Deploy latest commit**. Faqat testlar lokal o'tgan bo'lsa.

## Orqaga qaytarish (rollback)
1. **Tez yo'l:** Render Dashboard → servis → oldingi muvaffaqiyatli deploy → **Rollback**.
   Bepul servisda eski build 7 kun saqlanadi, undan eskisi uchun 2-yo'l. Rollback **avtomatik deployni o'chirib qo'yadi**:
   xato tuzatilgach, Settings'da Auto-Deploy'ni qayta "After CI Checks Pass" qiling (render.com/docs/rollbacks, 2026-12-21).
2. **Git yo'li:** `git revert <yomon commit>` → `git push` → Render yangi deploy qiladi. Tarix o'chirilmaydi.
3. **Diqqat — migratsiyalar:** rollback kodni qaytaradi, **bazani emas**. Shuning uchun migratsiyalar orqaga mos bo'lsin
   (avval ustun qo'shish, keyingi versiyada eskisini o'chirish). Bazani qaytarish — quyidagi bo'lim.
4. Har versiya git tegi bilan (`v0.0.1`, ...) — qaysi commitga qaytishni teg ko'rsatadi.

## O'chirilgan ma'lumotni qaytarish
2026-12-21 da jonli saytda Nova Shoes do'koni aksiyasi bilan birga o'chirilgan edi. Deploy demo ma'lumotni faqat **bo'sh** bazaga yuklaydi, shuning uchun u o'zi qaytmaydi.
1. Bir-ikki yozuv: admin'da qo'lda qayta qo'shing. Demo qiymatlar: `stores/fixtures/demo.json`, `promos/demo.py`. Slug aynan eski bo'lsin (manzil va fotolar unga bog'langan).
2. Ko'p yozuv: Neon Console → `main` branch → **Restore**. Bepul tarif faqat oxirgi **6 soat** ichidagi holatga qaytaradi (neon.com/docs/introduction/restore-window, 2026-12-21) va undan keyingi hamma o'zgarish ham yo'qoladi.
3. Kim o'chirgani: admin → **Jurnal yozuvlari**.
- Do'konni vaqtincha olib tashlash uchun o'chirmang: "Is active" belgisini oling, joyi va aksiyalari saqlanadi.
- Admin yuklagan rasm yozuv bilan birga bucket'dan ham o'chadi, uni Restore qaytarmaydi.

## Cold start o'lchovi (decisions.md: chegara 5 s)
Savol: servis uxlab qolgandan keyin birinchi foydalanuvchi qancha kutadi — saytda va botda.

**Bitta urinish (raund):**
1. **Uxlatish:** saytni ham, botni ham **kamida 1 soat** ishlatmang (Render 15 daqiqadan keyin uxlatadi, 1 soat — ishonch uchun).
   Bu vaqtda saytni brauzerda ochmang, botga yozmang, `setup_bot` ni ishlatmang — har biri servisni uyg'otadi.
2. **Tayyorlanish:** telefonda Telegram'da bot chatini va sekundomerni oching; kompyuterda PowerShell oynasini oching va buyruqni yozib qo'ying (Enter bosmang):
   ```powershell
   curl.exe -s -o NUL -w "sayt: %{http_code} %{time_total} s`n" https://goodbuy-kzdm.onrender.com/
   ```
3. **Bir vaqtda:** PowerShell'da Enter → shu zahoti telefonda `/start` yuboring va sekundomerni bosing.
   Ikkalasi bir xil uxlab yotgan servisga tushadi, shuning uchun bitta raundda ikkala o'lchov ham "sovuq" bo'ladi.
   (Ketma-ket qilsangiz, birinchisi servisni uyg'otadi va ikkinchisi tez chiqadi — noto'g'ri natija.)
4. **Bot:** "GoodBuy ga xush kelibsiz" javobi chiqqanda sekundomerni to'xtating (0.5 s gacha yaxlitlang).
   2 daqiqada javob kelmasa — "javob yo'q" deb yozing (Telegram uzoq kutmaydi; bu ham natija).
5. **Sayt:** PowerShell chiqargan `time_total` — butun sahifa kelguncha soniyalar. Kod 200 bo'lishi kerak.
6. Jadvalga yozing. Keyingi raund — yana kamida 1 soat tanaffusdan keyin. Jami **3 raund**.

**Natija:** har ustun uchun 3 qiymatning o'rtadagisi (median). (Eski qoida, 2026-12-20 da bekor bo'ldi: bepul tarifda qolamiz.) Median > 5 s → topshirishdan oldin uxlamaydigan hosting
(Railway Hobby ~$5/oy) ga o'tish, decisions.md ga yangi yozuv. ≤ 5 s → Render qoladi.
Taqqoslash uchun "issiq" qiymat: raunddan keyin 10 s ichida curl buyrug'ini yana bir marta ishga tushiring va izohga yozing.

| # | Sana va vaqt | Necha soat tanaffus | Sayt (s) | Bot /start (s) | Issiq sayt (s) | Izoh |
|---|---|---|---|---|---|---|
| 1 | 2026-12-15 23:34:25 | ≥15 daqiqa (servis uxlagan edi: Render "waking up" sahifasi) | **> 26** (23:34:51 da hali "almost live") | o'lchanmadi | — | Mini App orqali ochildi, curl emas; faqat pastki chegara — haqiqiy kutish 26 s dan ko'p. Chegara (5 s) dan 5 baravardan ko'p oshdi |
| 2 | 2026-12-17 (vaqt yozilmagan) | ~1 kun | **~40** | **~12** | — | Dasturchi aytgan qiymatlar (2026-12-17); sayt va bot bir vaqtda ochilganmi — yozilmagan. Ikkalasi ham 5 s chegarasidan oshdi |
| 3 | 2026-12-20 ~21:55 | yozilmagan (servis uxlagan edi) | **> 40** | o'lchanmadi ("juda sekin") | sayt 0,35–0,56 | Saytni dasturchi o'lchadi. Telegram 21:55:11 da webhook'dan `502 Bad Gateway` olgan (`getWebhookInfo`), keyin navbat bo'shagan. Issiq qiymat: `/rent/` 5 marta curl, birinchi bayt (22:04 dan keyin) |
| **Median** | | | **≥ 40** | ma'lumot yetarli emas (1 o'lchov) | | Chegara 5 s dan oshdi; qaror (2026-12-20): Render free qoladi, README da ~40 s deb yozilgan |

Izoh (2026-12-16 ~15:00): dasturchi sayt Telegram bot orqali ham, Chrome'da ham **3 s** da ochilganini aytdi. Tanaffus vaqti yozilmagan, o'sha soatda sayt bir necha marta ochilgan (deploy, Lighthouse, skrinshotlar) — shuning uchun bu **issiq** qiymat deb hisoblandi, 2-raund emas. 2–3-raundlar hali kerak.
