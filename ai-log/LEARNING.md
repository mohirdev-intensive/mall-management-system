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
