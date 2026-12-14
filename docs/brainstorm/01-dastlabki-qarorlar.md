# Brainstorm 01 — Dastlabki qarorlar va xaridor ehtiyojlari

**Sana:** 2026-12-14 / 2026-12-15 · **Ishtirokchilar:** dasturchi + AI (Claude Code)
**Materiallar:** `projects/mall-portal/inputs/` (3 ta ovozli xabar, `tz/TZ_UZ_RU.md`)

## Nima muhokama qilindi
1. Repodagi barcha fayllar o'qildi va topshiriq tahlil qilindi (talablar, cheklovlar, baholash, muddat).
2. Dasturchiga 10 ta savol berildi; javoblar quyida.
3. Xaridor uchun eng kerakli narsa nima (tahlil pastda).

## Dasturchi qarorlari
| Mavzu | Qaror | Izoh |
|---|---|---|
| MVP doirasi | **Telegram bot MVP ga kiradi.** Qolgan modullar keyingi suhbatda tanlanadi | TZ 8–13 haftalik jamoaviy ishga mo'ljallangan; bizda 1–2 hafta |
| "to'lov moslashgan" (2-ovozli xabar oxiri) | "**to'liq** moslashgan" deb talqin qilinadi: telefon, planshet, kompyuterga moslashgan | **ASSUMPTION** — transkripsiya xatosi deb hisoblandi |
| O'rganmoqchi bo'lgan bilim | **Deploy** | Stack va hosting tanlashda hisobga olinadi |
| Byudjet | **Faqat bepul** vositalar va hosting | |
| Dizayn | Claude bilan **HTML mockup** | Figma o'rniga |
| Nom | **GoodBuy**, header shiori: *Find It. Love It. Buy It.* | O'ylab topilgan nom (topshiriq talabi) |
| Demo ma'lumot | **1–2 qavat, 10–15 do'kon** | TZ §12 dagi pilot tavsiyasiga mos (10–15 do'kon, 1 qavat) |
| Repo | Hozir private, topshirishdan oldin public | |

## Xaridor uchun eng kerakli narsa nima?
Manbalar: ovozli xabarlar 1–2, TZ §1, §10 (KPI), §II.10 (mahalliy sharoit).

Xaridor saytni ikki vaziyatda ochadi:
- **Uyda, kelishdan oldin:** "Menga kerakli narsa (masalan, bolalar oyoq kiyimi) shu yerda bormi? Ochiqmi? Aksiya bormi?"
- **Savdo markazi ichida, telefonda:** "Bu do'kon qaysi qavatda, qanday boraman?"

Shundan kelib chiqib xaridor ehtiyojlari muhimlik tartibida:

| # | Ehtiyoj | Funksiya | Manba |
|---|---|---|---|
| 1 | **Topish** — kerakli do'kon yoki kategoriya bormi | Qidiruv + kategoriyalar (erkaklar, ayollar, bolalar, oyoq kiyim, kosmetika) | Xabar 1, TZ §3; TZ KPI ning birinchisi "qidiruv → kartochka" |
| 2 | **Joylashuv** — qaysi qavatda, qayerda | Qavat xaritasida do'konni rang/nuqta bilan ko'rsatish | Xabar 1 (eng ko'p tasvirlangan funksiya), TZ §3 |
| 3 | **Ma'lumot va aloqa** — nima sotadi, ish vaqti, telefon/Telegram | Do'kon kartochkasi | Xabar 2, TZ §3 |
| 4 | **Kelishga sabab** — chegirmalar | Aksiyalar bo'limi | Xabar 2, TZ §3 |
| 5 | **Umumiy ma'lumot** — manzil, ish vaqti | Bosh sahifa | TZ §3 |

Muhim kuzatishlar:
- TZ §II.10: xaridor uchun **ro'yxatdan o'tish majburiy bo'lmasin**, sahifalar mobil internetda yengil bo'lsin.
- Xaridorning butun yo'li: **qidiruv → kartochka → xarita / aloqa**. Bu yo'l 2–3 bosishda bajarilishi kerak (TZ §3 qabul mezoni).
- Telegram bot shu yo'lning ikkinchi kirish eshigi: botda qidiruv → kartochka → "Xaritada ko'rish" tugmasi saytga olib boradi (TZ §4).
- Admin panel, ijarachi kabineti, analitika xaridor uchun emas, lekin ma'lumot qayerdandir kiritilishi kerak. Ularning minimal hajmi keyingi suhbatda hal qilinadi.

## Ochiq savollar
`../OPEN_QUESTIONS.md` ga qarang (#1–#10).

## Keyingi suhbat
Qolgan MVP modullarini Must / Should / Could ga ajratish: admin panel hajmi, ijarachi kabineti, analitika, tillar (o'zbek lotin/kirill, rus).
