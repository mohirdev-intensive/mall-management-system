# PRD — GoodBuy savdo markazi portali

> Faza 1: **nima** va **nega**. Texnik stack Faza 3 da tanlanadi.
> Buyurtmachi hal qiladigan savollar → `OPEN_QUESTIONS.md`. Taxminlar **ASSUMPTION** deb belgilangan.

- **Versiya:** 0.4 · **Sana:** 2026-12-16 · **Holat:** approved (dasturchi, 2026-12-15; F9 aniqlandi 2026-12-16)
- **Muddat:** 2026-12-15 — 2026-12-26 (12 kun, kuniga 7–8 soat)
- **Manbalar:** `projects/mall-portal/inputs/` (3 ta ovozli xabar, TZ), `docs/brainstorm/01`–`03`
- **O'zgarish (0.1 → 0.2):** TZ dagi barcha MVP talablari doiraga kirdi (TZ §9 dan tashqari), 3 ta versiya, 12 kun,
  bir jumlalik g'oya, xaridorning ikki holati, qabul mezonlari, sahifalar sxemasi.
- **O'zgarish (0.3 → 0.4):** F9 TZ matniga moslandi: interfeys **2 tilda** (o'zbek lotin, rus), kirill — faqat
  qidiruvda (TZ §6: "ўзбек (лотин ва кирилл вариантлари учун қидирув), рус"; §8 va II.10: "икки тил"). Kirill interfeysi qilinmaydi (dasturchi qarori, 2026-12-17).
- **O'zgarish (0.2 → 0.3):** 12 kunga sig'ishi uchun 4 ta qisqartirish (brainstorm/03): ijarachi kabineti va moderatsiya,
  4 ta rol va 2FA, CSV/Excel import keyinga; analitika soddalashtirildi. Vaqt yetmasa — yana 2 ta zaxira qisqartirish (§9).

## 0. Bir jumlada
**GoodBuy — Telegram'dan chiqmasdan, 30 soniyada kerakli do'konni topib, uni qavat xaritasida qizil bilan
ko'rsatadigan va savdo markazining premium qiyofasini onlaynda namoyish qiladigan yo'lboshchi.**
Shior: *Find It. Love It. Buy It.*

## 1. Muammo
- **Xaridor:** qaysi do'kon borligini, qaysi qavatda ekanini, ochiqligini va aksiyalarni bilish uchun bitta joy yo'q.
  Hozir info stoykadan so'raydi, qavatma-qavat aylanadi yoki Instagram'dan qidiradi — **ASSUMPTION**.
- **Savdo markazi (buyurtmachi):** o'z darajasini ("urovenini") onlaynda ko'rsata olmaydi, aksiyalari odamlarga
  yetib bormaydi, do'konlar ma'lumoti tarqoq va eskiradi (xabar 1–2, TZ §1).
- **Ijarachi:** o'z mahsuloti, narxi va aksiyasini xaridorga yetkazadigan oddiy kanal yo'q (xabar 2, TZ §2).

## 2. Maqsad va muvaffaqiyat mezonlari
| Maqsad | Mezon (qanday tekshiramiz) | Manba |
|---|---|---|
| **Biznes:** odamlar savdo markaziga kelsin, aksiyalar ko'rilsin | Analitikada aksiya ko'rishlar va aloqa bosishlari ko'rinadi | TZ §3, §10 |
| **Mahsulot:** xaridor do'konni tez topsin | 5 ta tanish odam yordamsiz, **30 soniyada** berilgan do'konni topib, xaritada ko'rsatadi | TZ §3 (2–3 bosish) |
| **Imidj:** premium taassurot | Shu 5 kishidan kamida 4 tasi dizaynni "zamonaviy / premium" deb baholaydi | Xabar 3 |
| **Sifat:** telefonda tez | Lighthouse mobil Performance **≥80** | TZ §8 |
| **Portfolio:** har versiya jonli | Har versiya deploy qilingan va bot orqali ochiladi | Dasturchi qarori |

## 3. Foydalanuvchilar
| Rol | Kim | Asosiy ehtiyoj |
|---|---|---|
| **Xaridor A — uyda** | Kelishdan oldin rejalashtiradi | "Kerakli narsa bormi? Ochiqmi? Aksiya bormi?" |
| **Xaridor B — savdo markazi ichida** | Telefonda, shoshib, adashgan | "Bu do'kon qayerda? Qaysi qavatda?" |
| Ma'muriyat / marketing | Buyurtmachi | Premium imidj, aksiyalarni tarqatish, hisobotlar |
| Admin (MVP da yagona rol) | Savdo markazi xodimi | Do'kon, qavat, aksiya ma'lumotini kiritish; kunlik statistikani ko'rish |
| Ijarachi — **MVP dan keyin** | Do'kon egasi | Faqat o'z do'koni ma'lumotini yangilash |
| Kontent-menejer, analitik, superadmin — **MVP dan keyin** | Savdo markazi xodimlari | TZ §5 dagi alohida ruxsatlar |

TZ §5 dagi 4 ta rol MVP da bitta admin roliga birlashtirildi (decisions.md).

## 4. Asosiy ssenariylar
1. **Xaridor B** "obuv" deb yozadi → oyoq kiyim do'konlari chiqadi → birini bosadi → kartochka → "Xaritada ko'rish" → do'kon qizil bilan ajratilgan qavat ochiladi.
2. **Xaridor B** xaritani ochadi → qavatni tanlaydi → zoom qiladi → do'konni bosadi → kartochkasi ochiladi.
3. **Xaridor A** botni ochadi → "Aksiyalar" → aksiyani bosadi → do'kon kartochkasi → Telegram orqali yozadi.
4. **Admin** yangi aksiya qo'shadi → aksiya saytda va botda darhol chiqadi.
5. **Admin** statistikani ochadi: bugun nechta qidiruv, kartochka ko'rish va aloqa bosish bo'lgan, eng ko'p nima qidirilgan.

## 5. Funksional talablar
Hammasi **Must** (TZ dagi MVP talablari, TZ §9 dan tashqari; 4 ta qisqartirish bilan — §7). V = versiya.
**Zaxira** belgisi: vaqt yetmasa soddalashtiriladi (§9).

| ID | Talab | V | Manba |
|---|---|---|---|
| F1 | **Bosh sahifa:** hero foto/video (imidj), shior, qidiruv, kategoriyalar, manzil, ish vaqti, aloqa; v2 da aksiyalar bloki | 1 | Xabar 1–2, TZ §3 |
| F2 | **Katalog:** do'konlar ro'yxati, kategoriya va qavat bo'yicha filtr | 1 | TZ §3 |
| F3 | **Qidiruv:** do'kon nomi va "nima sotadi" bo'yicha; ruscha so'zlarni tushunadi ("obuv", "kosmetika", "detskiy") | 1 | Xabar 1, TZ §3 |
| F4 | **Kartochka:** foto, tavsif, nima sotadi, qavat, ish vaqti + "hozir ochiq/yopiq", telefon, Telegram, "Xaritada ko'rish", ulashish | 1 | Xabar 1–2, TZ §3 |
| F5 | **Xarita:** qavat tanlash, do'kon **qizil** bilan belgilanadi, do'konni bosish → kartochka, kartochka → xarita, **zoom** | 1 | Xabar 1, TZ §3, §6 |
| F6 | **Bot (start):** `/start` → GoodBuy ni Mini App sifatida ochish | 1 | decisions.md |
| F7 | **Aksiyalar:** do'kon va savdo markazi aksiyalari; shart, muddat, banner; muddati o'tgani avtomatik yashiriladi | 2 | Xabar 2, TZ §3 |
| F8 | **Bot (to'liq menyu):** Do'kon topish, Qavatlar xaritasi, Aksiyalar, Biz haqimizda, Manzil/ish vaqti, Bog'lanish, Til; natijada kartochka + "Xaritada ko'rish". **Zaxira:** har tugma Mini App ning kerakli sahifasini ochadi | 2 | TZ §4 |
| F9 | **Tillar:** interfeys o'zbek (lotin) va rus tilida, sayt va botda; tilni almashtirish; qidiruv o'zbek lotin va kirillni hamda ruscha so'zlarni tushunadi. Kirill interfeysi yo'q — TZ so'ramagan (dasturchi qarori, 2026-12-17) | 2 | TZ §6, §8, II.5 |
| F10 | **SEO:** sitemap, metateglar, structured data, rasmlarni siqish, lazy loading | 2 | TZ §6 |
| F11 | **Admin panel:** do'konlar, qavatlar (xarita zonasi ↔ do'kon), aksiyalar, kontent | 3 | TZ §3 |
| F12 | **Admin kirishi:** bitta admin roli, parol bilan | 3 | TZ §5 (soddalashtirilgan) |
| F14 | **Audit jurnali:** kim, qachon, nimani o'zgartirdi | 3 | TZ §3, §7 |
| F15 | **Analitika (sodda):** qidiruvlar, kartochka va aksiya ko'rishlar, aloqa bosishlarini yozib borish; kunlik jami va eng ko'p qidirilgan so'zlar | 3 | TZ §3, §10 (soddalashtirilgan) |
| F16 | **Xavfsizlik:** rate limiting, kiritilgan ma'lumotni tekshirish; Mini App ma'lumotini serverda tekshirish (v2) | 3 | TZ §6–7 |
| F17 | **Maxfiylik siyosati** va shaxsiy ma'lumotga rozilik | 3 | TZ §7 |
| F18 | **Ijara bo'limi:** saytda va botda bo'sh joylar ro'yxati (qavat, joy raqami, xaritada qizil) va ma'muriyat bilan aloqa; ariza formasi yo'q | 3 | Dasturchi, 2026-12-20 (TZ so'ramagan) |
| F13a | **Ijarachi (minimal):** admin ijarachining Telegram ID sini bitta do'konga bog'laydi; ijarachi botda aksiya yuboradi → "kutilmoqda" → admin tasdiqlagach saytda va botda chiqadi. **Zaxira:** 0.3.0 kechiksa birinchi qisqartiriladi | 3 | Xabar 2, TZ §4–5 (dasturchi qarori, 2026-12-16) |

### Qabul mezonlari (qachon "tayyor" deymiz)
- **F1:** bosh sahifadan qidiruv, xarita va aloqa 1 bosishda; 360 px ekranda gorizontal scroll yo'q.
- **F2:** "Oyoq kiyim" + "2-qavat" filtri faqat shu shartga mos do'konlarni ko'rsatadi.
- **F3:** "obuv" → oyoq kiyim do'konlari; "nike" → Nike (**ASSUMPTION:** demo do'konlar o'ylab topilgan, shuning uchun "nova" → Nova Shoes bilan tekshiriladi, decisions.md 2026-12-16); hech narsa topilmasa "Topilmadi" va kategoriyalar ko'rsatiladi.
- **F4:** ish vaqti tugagan bo'lsa "Yopiq" yoziladi; telefon bosilsa qo'ng'iroq, Telegram bosilsa chat ochiladi.
- **F5:** 10–15 do'konning **har biri** xaritada to'g'ri joyda qizil chiqadi; telefonda pinch-zoom va bosish ishlaydi.
- **F6:** botda `/start` → tugma → GoodBuy Telegram ichida ochiladi.
- **F7:** tugash sanasi o'tgan aksiya saytda ham, botda ham ko'rinmaydi.
- **F8:** har bir menyu bandi javob beradi; do'kon natijasida "Xaritada ko'rish" ishlaydi.
- **F9:** "кийим" va "kiyim" bir xil natija beradi; tilni almashtirganda sahifa shu tilda qoladi; botda tanlangan til eslab qolinadi.
- **F10:** `sitemap.xml` ochiladi; har bir do'kon sahifasining o'z sarlavhasi va tavsifi bor. **ASSUMPTION** (dasturchi taklifi, TZ so'ramagan): Telegram'da ulashilgan havola rasm bilan chiqishi uchun `og:image` (1200x630 JPEG) qo'shildi; structured data (JSON-LD) dagi manzil va telefon demo (`stores/mall.py`).
- **F11:** admin yangi do'kon qo'shib, xaritadagi zonaga bog'laydi → do'kon darhol saytda va botda ko'rinadi.
- **F12:** parolsiz yoki noto'g'ri parol bilan admin sahifalariga kirib bo'lmaydi.
- **F14:** har bir o'zgarish jurnalda: kim, qachon, nima.
- **F15:** admin kunlar bo'yicha qidiruv, kartochka ko'rish va aloqa bosishlar sonini va top-10 qidiruv so'zini ko'radi.
- **F16:** login formasiga ketma-ket ko'p urinish vaqtincha bloklanadi.
- **F17:** maxfiylik siyosati sahifasi bor; telefon raqami faqat rozilik bilan yig'iladi.
- **F18:** do'konga biriktirilgan joy ro'yxatda chiqmaydi; har bir bo'sh joy xaritada to'g'ri qavatda qizil ko'rinadi; aloqa usuli har doim bor. **ASSUMPTION:** maydon va narx ma'lum emas, sahifa "ma'muriyat aytadi" deydi.
- **F13a:** bog'lanmagan Telegram foydalanuvchisi aksiya yubora olmaydi; ijarachi faqat o'z do'koniga yuboradi; tasdiqlanmagan aksiya saytda ham, botda ham ko'rinmaydi.

## 6. Nofunksional talablar
- **Mobile-first:** telefon uchun, noutbukda ham ishlaydi; 360 px dan (TZ §8). "to'lov moslashgan" = "to'liq moslashgan" — **ASSUMPTION** (OPEN_QUESTIONS #7).
- **Premium dizayn:** bitta asosiy rang (xarita uchun qizil — faqat belgilash rangi), ko'p bo'sh joy, katta sifatli rasmlar, ekranda bittadan ortiq banner yo'q. Avval HTML mockup (xabar 3).
- **Tezlik:** Lighthouse mobil ≥80; sahifalar mobil internetda yengil (TZ §8, §II.10).
- **Qulaylik:** xaridor uchun ro'yxatdan o'tish yo'q; klaviatura va ekran o'qigich uchun asosiy qulayliklar (TZ §8, §II.10).
- **Xavfsizlik:** HTTPS, rollar, sirlar faqat `.env` da (TZ §7, AGENTS.md §7).
- **Byudjet:** faqat bepul vositalar va hosting.

## 7. Doiradan tashqari
| Nima | Nega hozir emas | Qachon |
|---|---|---|
| Onlayn sotuv, marketplace, to'lovlar (Click/Payme), yetkazib berish | TZ §9 ham keyinga qo'ygan; huquqiy tekshiruv kerak | TZ 3-bosqich |
| QR navigatsiya ("Siz shu yerdasiz") | TZ §9: 2-bosqich | TZ 2-bosqich |
| Tovar katalogi, tadbirlar taqvimi, ijarachi uchun kengaytirilgan analitika | TZ §9: 2-bosqich | TZ 2-bosqich |
| F13 — Ijarachi kabineti (sayt va bot), moderatsiya, o'zgarishlar tarixi (TZ §4–5); minimal qismi F13a sifatida 0.3.0 da | 12 kunga sig'maydi (~3 kun); ruxsatlar kodi eng xavfli qism | MVP dan keyingi birinchi versiya |
| 4 ta rol, adminlar uchun 2FA (TZ §5, §7) | ~1 kun; demo da bitta admin yetarli | Ijarachi kabineti bilan birga |
| CSV/Excel import (TZ §8) | 10–15 do'kon qo'lda kiritiladi | Haqiqiy do'konlar ro'yxati kelganda |
| Kun/hafta/oy hisobotlari (TZ §3) | Sodda kunlik statistika yetarli | Analitika kengaytirilganda |
| 99,5% ishlash kafolati, tayyor kunlik backup va tiklash sinovi, admin treningi, 30 kunlik kafolat, yurist tekshiruvi | Bular dasturiy funksiya emas, pudratchi xizmati; bepul portfolio loyihada bajarib bo'lmaydi | Haqiqiy buyurtmada |

## 8. Sahifalar va xaridor yo'li
```mermaid
flowchart LR
  Bot[Telegram bot] --> Home
  Home[Bosh sahifa] --> Search[Qidiruv / Katalog]
  Home --> Map[Xarita]
  Home --> Promo[Aksiyalar]
  Search --> Card[Do'kon kartochkasi]
  Promo --> Card
  Map -- do'konni bosish --> Card
  Card -- Xaritada ko'rish --> Map
  Card --> Contact[Qo'ng'iroq / Telegram]
  Search -- topilmadi --> Empty[Topilmadi + kategoriyalar]
```
Qo'shimcha sahifalar: Biz haqimizda, Maxfiylik siyosati, Admin (kirish, do'konlar, qavatlar, aksiyalar, tasdiqlash, jurnal, analitika), Ijarachi kabineti.

## 9. Versiyalar (12 kun: 2026-12-15 — 2026-12-26)
| Versiya | Nomi | Ichida | Kunlar (taklif) | Deploy + bot |
|---|---|---|---|---|
| — | Tayyorgarlik | Faza 2 research, Faza 3 reja, HTML mockup | 1–2 | — |
| **0.1.0** | Topish va ko'rsatish | F1–F6: bosh sahifa, katalog, qidiruv (ruscha so'zlar bilan), kartochka, **xarita**, bot `/start` + Mini App | 3–6 | Ha |
| **0.2.0** | Aksiyalar va Telegram | F7–F10: aksiyalar, botning to'liq menyusi, 3 til, SEO | 7–8 | Ha |
| **0.3.0** | Boshqaruv | F11, F12, F14–F17: admin panel, admin kirishi, audit, sodda analitika, xavfsizlik, maxfiylik | 9–11 | Ha |
| — | Yakun | README, DEPLOY.md, PORTFOLIO.md, demo video, topshirish | 12 | — |

Har bir versiya: alohida ishlaydi, deploy qilinadi, bot orqali ochiladi, `VERSION` + `CHANGELOG` + git tag.
Ish vaqti: kuniga 7–8 soat (~90 soat). Baholangan hajm qisqartirishlardan keyin ~88 soat: **zich, lekin sig'adi**.
Vaqt yetmasa: F8 va F9 dagi **zaxira** qisqartirishlar (~1–1,5 kun). Tafsilot: brainstorm/03.

## 10. Mahsulot cheklovlari (texnik tanlovdan oldin ma'lum)
- Ilova Telegram ichida (Mini App) va oddiy brauzerda bir xil ishlaydi.
- Sayt va bot **bitta ma'lumotlar bazasidan** foydalanadi (TZ §3).
- Hosting bepul; HTTPS majburiy (Mini App uchun ham).

## 11. Xavf va taxminlar
| Xavf / taxmin | Ehtimol | Ta'sir | Nima qilamiz |
|---|---|---|---|
| 12 kun yetmasligi (zaxira deyarli yo'q) | O'rta | Yuqori | Versiyalar alohida deploy qilinadi; F8/F9 zaxira qisqartirishlari tayyor |
| Ma'lumot eskiradi (yopilgan do'kon, eski ish vaqti) | O'rta | Yuqori | Kontent-menejer roli, ijarachi kabineti, "oxirgi yangilangan" sanasi |
| Bepul hostingda bot/Mini App sekin yoki uxlab qoladi | O'rta | O'rta | Faza 2 research da tekshiriladi |
| Xaritani o'zimiz chizamiz, haqiqiy rejaga mos kelmaydi | O'rta | Past | **ASSUMPTION:** demo reja (OPEN_QUESTIONS #2) |
| **ASSUMPTION:** demo — GoodBuy, 1–2 qavat, 10–15 o'ylab topilgan do'kon | — | — | Saytda "demo" deb ko'rsatiladi (OPEN_QUESTIONS #1) |
| **ASSUMPTION:** foto va logo — o'zimizniki va bepul stok | — | — | Litsenziya tekshiriladi (OPEN_QUESTIONS #3) |
