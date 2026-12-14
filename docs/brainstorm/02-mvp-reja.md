# Brainstorm 02 — MVP rejasi: versiyalar bo'yicha

**Sana:** 2026-12-15 · **Ishtirokchilar:** dasturchi + AI (Claude Code)
**Oldingi suhbat:** `01-dastlabki-qarorlar.md`

## Dasturchi qarorlari
1. Avval **telefon uchun mo'ljallangan, noutbukda ham ishlaydigan** veb-ilova (mobile-first).
2. Birinchi sodda versiya tayyor bo'lishi bilan **deploy** qilinadi va Telegram botga **Mini App** sifatida ulanadi.
3. Keyin har bir versiyada bitta yangi funksiya qo'shiladi.

TZ da Mini App 2-bosqichda turibdi (TZ §9). Uni birinchi versiyaga olib kelish sababi `../decisions.md` da yozilgan.

## MVP jadvali (yangilangan)

| Versiya (taklif) | Nima qo'shiladi | Xaridor nima qila oladi | Manba |
|---|---|---|---|
| 0.1.0 | Sodda bosh sahifa (GoodBuy, *Find It. Love It. Buy It.*, manzil, ish vaqti, aloqa), deploy, botda Mini App tugmasi | Saytni telefonda yoki Telegram ichida ochadi | TZ §3 (bosh sahifa), §4 |
| 0.2.0 | Qidiruv + do'kon kartochkasi | Do'konni nom bo'yicha topadi; foto, tavsif, qavat, ish vaqti, telefon, Telegram ko'radi | Xabar 1–2, TZ §3 |
| 0.3.0 | Kategoriyalar + aksiyalar | Kategoriya bo'yicha do'konlarni ko'radi; aksiyalar bo'limi, muddati o'tganlari ko'rinmaydi | Xabar 1–2, TZ §3 |
| 0.4.0 | Qavat xaritasi (1–2 qavat, SVG) | Kartochkadan "Xaritada ko'rish" → do'kon rang bilan ajratiladi | Xabar 1, TZ §3, §6 |
| 0.5.0 | Oddiy admin (bitta rol) | — (admin do'kon va aksiyalarni kiritadi/tahrirlaydi) | TZ §3, §5 |

Versiya raqamlari taklif: aniq bosqichlar Faza 3 da `docs/STAGES.md` ga yoziladi.

## MVP dan keyin (hozircha qilinmaydi)
| Modul | Sabab | Manba |
|---|---|---|
| Rus tili, o'zbek kirill | Avval bitta tilda to'liq ishlasin (OPEN_QUESTIONS #9 hali ochiq) | TZ §6 |
| Analitika | Xaridor uchun emas; vaqt qolsa | TZ §3 |
| Ijarachi kabineti, admin tasdig'i, 4 ta rol, 2FA | 1–2 haftaga sig'maydi | TZ §5, §7 |
| Botda matnli menyu (qidiruv, aksiyalar va h.k.) | Mini App shu funksiyalarni beradi | TZ §4 |
| QR navigatsiya, marketplace, to'lovlar | TZ ham 2–3-bosqichga qo'ygan | TZ §9 |

## Taxminlar
- **ASSUMPTION:** 0.5.0 (admin) gacha do'kon va aksiya ma'lumotlari kod ichidagi demo fayldan o'qiladi (10–15 o'ylab topilgan do'kon).
- **ASSUMPTION:** MVP bot faqat `/start` va "GoodBuy ni ochish" (Mini App) tugmasidan iborat.
- Mini App uchun HTTPS va hosting talablari Faza 2 (research) da tekshiriladi.

## Keyingi qadam
`docs/PRD.md` v1 ni yozish, keyin Faza 2 (research): o'xshash portallar, SVG xarita usullari, Mini App va bepul hosting.
