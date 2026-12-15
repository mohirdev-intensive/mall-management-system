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
- **Holat:** needs review

## 2026-12-15 — Cold start ("uxlab qolish") bepul hostingda
- **Faza / stage:** Faza 2 (research)
- **Qaror / vaziyat:** Render bepul serveri 15 daqiqa trafik bo'lmasa uxlaydi, uyg'onishi ~1 daqiqa (RESEARCH.md §3.1).
- **Nega:** Bepul xizmatlar resurs tejash uchun ishlatilmayotgan serverni to'xtatadi. Birinchi so'rov kelganda server qayta ishga tushadi — shu kutish "cold start". Mini App bir daqiqa ochilmasa, xaridor ketib qoladi.
- **Muqobil:** Pullik tarif (doim yoqiq) yoki uyqusi qisqaroq xizmat (Koyeb).
- **Tekshiruv savoli:** Nega Render bepul Postgres o'rniga Neon tavsiya qilindi?
- **Holat:** needs review

## 2026-12-15 — HTMX va server-render
- **Faza / stage:** Faza 2 (research)
- **Qaror / vaziyat:** Stack A (Django + HTMX) tavsiya qilindi, React (B) emas.
- **Nega:** Server-render — sahifa HTML ko'rinishida serverda (Django shablonlari) tayyorlanadi. HTMX — HTML atributlari orqali sahifaning bir qismini serverdan qayta olib almashtiradi (masalan, qidiruv natijalari), JavaScript yozmasdan. Python/Django biladigan dasturchi uchun tez yo'l.
- **Muqobil:** React/Next.js — brauzerda ishlaydigan murakkab interfeyslar uchun kuchli, lekin JS va React o'rganish kerak.
- **Tekshiruv savoli:** HTMX bilan qidiruv natijasi qanday yangilanadi: brauzer butun sahifani qayta yuklaydimi?
- **Holat:** needs review
