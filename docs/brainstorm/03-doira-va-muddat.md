# Brainstorm 03 — To'liq MVP doirasi, 3 ta versiya va 12 kunlik xavf

**Sana:** 2026-12-15 · **Ishtirokchilar:** dasturchi + AI (Claude Code)
**Oldingi suhbat:** `02-mvp-reja.md` (5 versiyalik reja — endi bu hujjat uning o'rnini bosadi)

## Dasturchi qarorlari
1. PRD ga 3 ta yaxshilash: bir jumlalik g'oya va imidj, Must talablarga qabul mezonlari, xaridorning ikki holati va sahifalar sxemasi.
2. TZ dagi **barcha** MVP talablari qilinadi; TZ §9 (to'lov, marketplace, QR navigatsiya) keyingi bosqichlarga.
3. Ish **3 ta versiyaga** bo'linadi; har biri alohida ishlaydi, deploy qilinadi va bot orqali ochiladi.
4. Albatta bo'ladi: xarita (qizil belgi, xarita ↔ kartochka, zoom) **1-versiyada**; qidiruv nom va "nima sotadi" bo'yicha, ruscha so'zlar ("obuv") bilan; premium dizayn.
5. Muddat: **12 kun**.

Natija: `docs/PRD.md` 0.2 (§5 talablar, §9 versiyalar jadvali).

## 12 kunlik xavf tahlili (AI ning halol bahosi)
**ASSUMPTION:** kuniga ~6 soat diqqat bilan ishlash; ishni AI coding agent bilan qilish; dasturchi deploy ni birinchi marta qiladi.
Baholar "ideal kun"da; tushunish, xato tuzatish va hujjat yozish vaqti ichida.

| Qism | Rejada | Taxminiy kerak | Xavf | Nega |
|---|---|---|---|---|
| Tayyorgarlik: research, reja, HTML mockup | 2 kun | 2 kun | O'rta | Mockup iteratsiyalari cho'zilishi mumkin |
| **0.1.0** Topish va ko'rsatish (F1–F6) | 4 kun | ~5 kun | O'rta | SVG xaritani chizish, telefonda zoom va bosish; birinchi deploy + bot + Mini App |
| **0.2.0** Aksiyalar va Telegram (F7–F10) | 2 kun | ~3,5 kun | O'rta-yuqori | 3 til = har bir matn va do'kon ma'lumoti 3 nusxada; bot menyusi saytdagi mantiqni takrorlaydi |
| **0.3.0** Boshqaruv (F11–F17) | 3 kun | **~9 kun** | **Yuqori** | 4 rol, ijarachi kabineti (sayt + bot), moderatsiya, tarix, audit, analitika, 2FA, CSV import — har biri alohida kichik loyiha; auth kodi mustaqil review talab qiladi (AGENTS.md §7) |
| Yakun: README, DEPLOY, PORTFOLIO, video | 1 kun | 1 kun | Past | Ko'pincha unutiladi, lekin baholanadi |
| **Jami** | **12 kun** | **~20 kun** | | Reja taxminan **1,7 baravar** katta |

Xulosa: **0.1.0 va 0.2.0 sig'adi** (biroz zich). **0.3.0 hozirgi hajmda sig'maydi.**

## Vaqt yetmasa — keyinga qoldirish tartibi (taklif)
Qoida: xaridor ko'rmaydigan, eng katta va eng xavfli qismlar birinchi ketadi.

| # | Nimani keyinga qoldirish | Tejaladi | Nega birinchi |
|---|---|---|---|
| 1 | Ijarachi kabineti, bot orqali ijarachi rejimi, moderatsiya, o'zgarishlar tarixi (F13) | ~3 kun | Eng katta qism; auth va ruxsatlar — eng xavfli kod; demo da ma'lumotni admin kiritadi |
| 2 | 4 ta rol → bitta admin roli; 2FA (F12, F16 qismi) | ~1 kun | Parol + rate limiting qoladi |
| 3 | CSV/Excel import (F11 qismi) | ~0,5 kun | 10–15 do'konni qo'lda kiritish mumkin |
| 4 | Analitika → sodda: hodisalarni yozish va kunlik jami (F15) | ~0,5–1 kun | Hisobot sahifasi keyin |
| 5 | Bot menyusi → har tugma Mini App ning kerakli sahifasini ochadi (F8) | ~0,5 kun | Menyu bor, lekin mantiq ikki marta yozilmaydi |
| 6 | Rus tilidagi interfeys keyin; qidiruv ruscha so'zlarni va lotin/kirillni baribir tushunadi (F9) | ~0,5–1 kun | Xaridor uchun asosiy qiymat — qidiruv, tarjima emas |

1–4 qadamlar ~5–5,5 kun tejaydi → ~15 kun: hali ham zich. 5–6 bilan ~13–14 kun.

**Hech qachon qisqartirilmaydi:** xarita, qidiruv (ruscha so'zlar bilan), kartochka, premium dizayn, deploy + bot,
aksiyalar, hujjatlar va `ai-log/` (5 ta baholash mezonidan 4 tasi jarayon va o'rganish haqida).

## Dasturchi qarori (2026-12-15)
- **1–4 qisqartirishlar qabul qilindi**: ijarachi kabineti va moderatsiya, 4 ta rol va 2FA, CSV/Excel import keyinga; analitika soddalashtirildi.
- **5–6 — zaxira**: vaqt yetmasa qisqartiriladi.
- Ish vaqti: **kuniga 7–8 soat** (yuqoridagi 6 soatlik taxmin o'rniga).

Qayta hisob: ~20 kun × 6 soat ≈ 120 soat; 1–4 qisqartirishlar ~32 soat tejaydi → **~88 soat**.
Mavjud vaqt: 12 kun × 7–8 soat ≈ **84–96 soat**. Reja sig'adi, lekin zaxira deyarli yo'q,
shuning uchun 5–6 bandlar (~8–12 soat) haqiqiy zaxira bo'lib qoladi. Natija: `docs/PRD.md` 0.3.
