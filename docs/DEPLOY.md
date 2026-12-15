# Deploy

> Faza 5. Boshqa odam shu fayl bo'yicha loyihani noldan ishga tushira olishi kerak.
> Holat (2026-12-15): birinchi deploy hali qilinmagan; qadamlar Render hujjatlari asosida yozildi va birinchi deploy da tekshiriladi.

- **Jonli havola:** hali yo'q (birinchi deploy dan keyin README ga ham yoziladi)
- **Hosting:** Render free web service (Frankfurt) + Neon PostgreSQL (bepul) — `docs/decisions.md`
- **Kerakli environment o'zgaruvchilar:** `.env.example` ga qarang, haqiqiy qiymatlarni hech qayerga yozmang
- **Konfiguratsiya fayllari:** `render.yaml` (Blueprint), `build.sh` (build: install, collectstatic, migrate), `.python-version` (3.13)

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
   `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`. `DJANGO_SECRET_KEY` ni Render o'zi yasaydi.
4. Build log ni kuzating: `pip install` → `collectstatic` → `migrate` (Neon ga ulanish shu yerda tekshiriladi) → `gunicorn`.
5. **Tekshiruv:** `https://<servis>.onrender.com/health/` → `{"status": "ok", "version": "..."}`; bosh sahifa ochiladi;
   `http://` → `https://` ga yo'naltiriladi (cheksiz yo'naltirish bo'lmasligi kerak).
6. **Bot** (o'z kompyuterdan, `.env` da token va o'sha webhook siri bilan):
   `.venv\Scripts\python manage.py setup_bot --url https://<servis>.onrender.com`
   → `getWebhookInfo` da `url` to'g'ri, `last error` yo'q. Telegramda `/start` → "GoodBuy ni ochish" → Mini App ochiladi.

## Keyingi deploylar
`main` ga push → Render avtomatik deploy qiladi (`autoDeployTrigger: commit`). Push dan oldin: testlar o'tishi shart
(`.venv\Scripts\python manage.py test`). Deploy dan keyin `/health/` dagi `version` yangi `VERSION` ga tengligini tekshiring.

## Orqaga qaytarish (rollback)
1. **Tez yo'l:** Render Dashboard → servis → oldingi muvaffaqiyatli deploy → **Rollback** (Render ning rollback imkoniyati;
   birinchi deploy da menyuda tekshiriladi).
2. **Git yo'li:** `git revert <yomon commit>` → `git push` → Render yangi deploy qiladi. Tarix o'chirilmaydi.
3. **Diqqat — migratsiyalar:** rollback kodni qaytaradi, **bazani emas**. Shuning uchun migratsiyalar orqaga mos bo'lsin
   (avval ustun qo'shish, keyingi versiyada eskisini o'chirish). Kerak bo'lsa Neon da branch/restore bilan bazani qaytarish.
4. Har versiya git tegi bilan (`v0.0.1`, ...) — qaysi commitga qaytishni teg ko'rsatadi.

## Cold start o'lchovi (decisions.md: chegara 5 s)
≥1 soat ishlatilmagandan keyin 3 marta: (a) sayt — `/` birinchi javob vaqti, (b) bot — `/start` yuborilgandan javobgacha.
Natijalar shu yerga yoziladi. Median > 5 s bo'lsa — topshirishdan oldin uxlamaydigan hostingga (Railway Hobby ~$5/oy) o'tish.

| Sana | Sayt (s) | Bot /start (s) | Izoh |
|---|---|---|---|
