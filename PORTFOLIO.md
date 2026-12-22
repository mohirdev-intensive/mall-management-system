# Portfolio: GoodBuy

> Bu faylni **o'zingiz** yozasiz. AI faqat savol beradi va matnni silliqlashga yordam beradi.
> Ish beruvchi "nima qurdingiz?" emas, "**nimani o'rgandingiz va qanday fikrlaysiz?**" deb qiziqadi.

## 1. Bir jumlada
GoodBuy savdo markazi haqida uyda turib ma'lumot olmoqchi, markaz ichida kerakli do'kon va mahsulotni topmoqchi yoki shu yerda o'z do'konini ochmoqchi bo'lgan odamlar uchun.

**Muammo:** GoodBuy bo'lmasa, odamlar do'kon haqidagi kichik ma'lumotni ham, masalan aksiyalarni, faqat savdo markaziga, shu do'konga borib bilishi mumkin.

**Foydalanuvchilar 3 turga bo'linadi:**
1. **Uyda turib ma'lumot olmoqchi bo'lganlar.** Qaysi do'konda nima sotiladi, u soat nechada ochiladi va nechagacha ishlaydi, u bilan qanday bog'lanish mumkin, qanday aksiyalar ketyapti: shu kabi savollarga javob qidiradi.
2. **Savdo markazi ichidagilar.** Adashgan, do'konni topa olmayotgan yoki kerakli narsa qaysi do'konda borligini bilmayotganlar. Shu sababli loyihada savdo markazi xaritasi bor.
3. **Biznes qilmoqchi bo'lganlar.** Shu savdo markazida o'z do'konini ochmoqchi bo'lgan odam qaysi joylar bo'shligini ko'radi va ma'qul joyni admin bilan bog'lanib ijaraga olishi mumkin.

## 2. Havolalar
- Jonli sayt: https://goodbuy-kzdm.onrender.com (birinchi ochilish ~40 soniya: bepul server uxlab turadi)
- Telegram bot: https://t.me/GoodBuyMallBot
- Repo: https://github.com/mohirdev-intensive/mall-management-system
- Dizayn: [`docs/design/`](docs/design/)
- Demo video (1–2 daqiqa): hali yozilmagan, portfolio tugagach qo'shiladi

## 3. Mening rolim va jarayon
**Jarayon**
1. **Brainstorm.** Oldin buyurtmachining talablari bilan tanishib chiqdim. AI bilan birgalikda loyiha kim uchun, qanday muammolarga yechim bera olishini va nima qurishimizni kelishib oldik.
2. **Research.** Loyiha uchun kerakli texnologiyalarni tanladik: Django + HTMX va bepul hosting.
3. **Reja.** Loyihani 3 ta versiyaga bo'ldik va dizayn variantlarini ko'rdik.
4. **Qurish.**
   - 0.1.0: qidiruv, do'konlar, xarita, bot.
   - 0.2.0: aksiyalar, rus tili, yangi dizayn.
   - 0.3.0: admin panel, ijara, statistika, rasm yuklash.
   - 0.3.1: telefonda aksiyalar noutbukdagidek: hisoblagichli lenta, stikerli kartalar.
5. **Deploy.** Render va Neon. Oxirida emas, birinchi versiyadan (0.0.1) boshlab qilingan.

**AI nima qildi:** kodning asosiy qismini, testlarni va hujjatlarni yozdi, variantlar taklif qildi.

**Men nima qildim**
- Testlardan tashqari, saytni telefonda foydalanuvchi ko'zi bilan qaytadan tekshirib turdim va bir nechta kamchilikni aniqladim. Masalan: do'konga yuklangan rasmning faqat tepa qismi ko'ringani; do'kon kartasidan xaritaga kirganda xarita kattalashib ketib, kirish eshigi va qolgan do'konlar ko'rinmay qolgani.
- Saytga kirgan odamning IP manzili server logida qaysi qiymat ekanini aniqlash uchun tekshiruv usulini o'zim taklif qildim: saytni telefondan mobil internet orqali ochdim, telefonda "what is my IP" saytidan o'z IP manzilimni ko'rdim va log'dagi qiymatlar bilan solishtirdim. Mening IP manzilim birinchi qiymat bilan mos keldi.
- Saytning uyg'onish tezligini o'lchab turdim (~40 soniya).
- Telefonda aksiyalar oddiygina yozuv bo'lib qolganini, kompyuterda esa yaxshiroq ko'rinishini payqadim: aksiya saytga kirgan odamni o'ziga jalb qilishi kerak edi. Shundan keyin telefon uchun ham shu dizayn qilindi (0.3.1).

**Mening qarorlarim**
- Ijara bo'limini qo'shish.
- Logo va dizayn variantini tanlash.
- $0 byudjetda qolish.
- Demo videodan oldin telefondagi aksiyalar dizaynini yaxshilash.

## 4. Texnik qarorlar
| Qaror | Nima tanladim | Nega | Muqobil |
|---|---|---|---|
| Stack | Django + HTMX | Pythonni bilaman, Django'da admin panel tayyor keladi. Qidiruvda sahifa to'liq yangilanmaydi, faqat kerakli qismi keladi. | React: uni bilmaganim uchun qo'llamadim. O'rganishga vaqt kam edi, shuning uchun soddaroq usuldan foydalandim. |
| Ma'lumotlar bazasi | PostgreSQL, Neon'da | Neon bepul va muddati tugamaydi. PostgreSQL xato yozilgan so'zni ham topishga yordam beradi (`pg_trgm`). | Render'ning bepul bazasi: uning muddati 30 kun ekan. |
| Hosting | Render (bepul) | Bepul, karta ham talab qilmadi, testlardan keyin o'zi deploy qiladi. Kamchiligi: 15 daqiqa saytga kirilmasa, uxlaydi. Demo loyiha bo'lgani uchun va byudjetdan kelib chiqib shunga rozi bo'ldim. | Uxlamaydigan pullik hosting: Railway (oyiga $5) yoki Render Starter (oyiga $7). |

Batafsil: `docs/decisions.md`

## 5. Nimani o'rgandim (eng muhim bo'lim)
> Bu bandlar 2026-12-21 dagi tekshiruv savollariga bergan javoblarimdan olingan (`ai-log/sessions/2026-12-21.md`).

1. **Yuklangan rasmga to'g'ridan-to'g'ri ishonib bo'lmaydi.** Fayl `.jpg` bo'lsa ham, ichida rasm bo'lmasligi mumkin. Rasmda GPS, ya'ni suratga olingan joy ham saqlangan bo'lishi mumkin. Rasm hajmi katta bo'lsa, sayt sekinlashadi, o'lchami ham to'g'ri kelmasligi mumkin. Shuning uchun har bir rasm qaytadan yasaladi. Loyihada: [`stores/pictures.py`](stores/pictures.py).
2. **Migratsiya va avtomatik testlar (CI).** Yangi maydon qo'shsak, kod o'zgaradi, baza esa eskicha qoladi: maydonni bazaga faqat migratsiya qo'shadi. Migratsiya unutilsa, GitHub Actions testlarni yangi muhitda ishga tushiradi va qizil beradi. Render yashil natijani kutgani uchun deploy qilmaydi, foydalanuvchi esa eski versiyani ishlataveradi: sayt to'xtamaydi. Loyihada: [`.github/workflows/ci.yml`](.github/workflows/ci.yml), [`render.yaml`](render.yaml).
3. **Maxfiy kalitlar kodda saqlanmaydi.** Bot tokeni public repoda qolsa, begona odam bot nomidan hammaga xabar yuborishi, firibgarlik qilishi, botni to'xtatib foydalanuvchi xabarlarini o'qishi mumkin. Faylni keyin o'chirish yetmaydi: git eski commitlarni ham saqlaydi. Avval tokenni almashtirish, keyin uni `.env` faylga va Render'ning sozlamalariga saqlash kerak. Loyihada: [`.env.example`](.env.example) (qiymatlari bo'sh).
4. **Webhook va polling.** Polling'da bot o'zi qayta-qayta so'raydi: "yangi xabar bormi?". Webhook'da xabar kelganda Telegram uni o'zi saytimizga yuboradi. Eshik qo'ng'irog'i misolida: polling'da uy egasi eshikni tez-tez borib tekshiradi, webhook'da uy egasi ishini qilaveradi, mehmon kelganda o'zi qo'ng'iroqni chaladi. Render'ni faqat tashqaridan kelgan so'rov uyg'otadi. Polling bo'lsa, sayt uxlaganda bot ham to'xtab qolardi. Loyihada: [`bot/views.py`](bot/views.py).
5. **HTMX va server-render.** Xaridor "obuv" deb yozib to'xtaydi, HTMX serverga so'rov yuboradi. Django bazadan mos do'konlarni topadi va tayyor HTML bo'lak, ya'ni ro'yxat qaytaradi. HTMX uni eski ro'yxat o'rniga qo'yadi, sahifaning qolgan qismi o'zgarmaydi. Har harfdan keyin so'rov yuborilsa, so'rovlar soni juda ko'payib ketadi va statistikaga ham ta'sir qiladi. Loyihada: [`templates/stores/catalog.html`](templates/stores/catalog.html), [`stores/search.py`](stores/search.py).

## 6. AI bilan qanday ishladim
- Loyiha qanchaga tushdi: ~60 soat (2026-12-14 dan 2026-12-22 gacha, tanaffuslar bilan), tokenlar noma'lum, alohida $ yo'q: Claude Pro obunasi doirasida ishladim (`ai-log/COSTS.md`)
- Promptlar soni: 155 ta (2026-12-22 holatiga), o'rtacha baho 4,4/5: birinchi hafta (14–20-dek) 4,4 → ikkinchi hafta (21–22-dek) 4,1. Eng zaif tomonim: cheklovlarni (nima qilinmasin, chegaralar) aytish (`ai-log/PROGRESS.md`)
- Eng yaxshi promptim va nega (2026-12-15, research boshlanishi):
  > Reja yaxshi researchni boshla.
  > Men biladigan texnologiyalar: Python, Django, PostgreSQL, HTML/CSS (biroz). JavaScript va Reactni deyarli bilmayman.
  > Qo'shimcha so'rovlar:
  > Boshlashdan oldin hozirgi o'zgarishlarni (PLAN.md, TODOS.md, decisions.md, jurnal) commit qil.
  > Stack solishtirishda Python/Django asosidagi variant ham albatta bo'lsin.
  > Research tugaganda, natijani qisqacha xulosa qilib ber va RESEARCH.md ni ham commit qil.

  Nega: chunki AI'ga o'zim biladigan texnologiyalarni aytdim, shuning uchun u shu ma'lumotdan foydalanib, loyihaga men biladigan Django + HTMX ni taklif qildi. Bu ma'lumot bo'lmaganda, AI menga notanish va murakkabroq texnologiyalarni, masalan React'ni taklif qilishi mumkin edi. Bu esa menga noqulaylik va tushunmovchilik tug'dirardi. Bundan keyin promptlarda topshiriqlarni aniqroq va cheklovlar bilan yozaman.
- AI xato qilgan joy va men uni qanday topdim: AI yozgan kod testlardan o'tgan bo'lsa ham, haqiqiy foydalanuvchi ko'zi bilan qaraganda xatolar chiqdi. Men ularni jonli saytni telefonda ochib tekshirib topdim va AI'ga skrinshot bilan ko'rsatdim. Masalan, do'konga rasm yuklaganimda faqat uning tepa qismi ko'rindi. AI avval sababini topmay, rasm yoniga xira fon qo'shdi. Bu menga yoqmadi: rasm ramkaga moslab qirqilishini so'radim. Shundan keyin asl sabab topildi: sahifa dizaynidagi (CSS) xato rasmning doim tepasini ko'rsatar edi. Birinchi jonli rasm yuklashda chiqqan error 500 ni ham men topdim: noutbukda ishlagan sozlama Render'da qo'shtirnoq bilan yozilgan edi.

## 7. Qiyinchiliklar

**1. Vaqt va hajm.** 12 kun ichida buyurtmachining barcha talablari sig'madi. Ishni bosqichlarga bo'lib, eng muhimlarini birinchi qildim (0.1.0 → 0.2.0 → 0.3.0 → 0.3.1). Do'kon egasining botdan aksiya yuborishi (F13a) 0.3.0 ga kirmadi va keyingi versiyaga qoldi.
*Xulosa:* hamma narsani birdaniga qilishga urinish o'rniga, ishni bosqichlarga bo'lib, har bosqichni ishlaydigan holda chiqarish kerak.

**2. Deploy buzilishi.** Render'dan admin parolini o'chirgandan keyin ikki marta deploy o'xshamadi, GitHub Actions'dagi testlar esa yashil edi. Sabab: testlar `build.sh` ni ishga tushirmaydi, `ensure_admin` buyrug'i esa parol yo'q bo'lsa build'ni to'xtatardi. Buyruq tuzatildi.
*Xulosa:* yashil testlar deploy o'xshadi degani emas. Har push'dan keyin Render → Events'ni ham tekshiraman ([docs/lessons.md](docs/lessons.md)).

**3. Testlarning sekinligi.** Masofadagi Neon bazasida testlar 18 daqiqa ketardi, internet uzilganda esa haqiqiy xatoga o'xshagan tasodifiy xatolar chiqardi. Kompyuterdagi vaqtinchalik PostgreSQL bilan xuddi shu 272 ta test 1 daqiqada o'tdi.
*Xulosa:* natijada OperationalError (ulanish xatosi) bo'lsa, boshqa xatolarga ham ishonmay, testni lokal bazada qayta ishga tushirish kerak.

## 8. Keyingi qadam

- **Frontend chuqurroq:** chunki bu loyihada menga eng ko'p qiyinchilik tug'dirgani frontend bo'ldi, HTMX ni tanlaganim ham shundan.
- **AI agent va biznes jarayonlarini avtomatlashtirish:** yo'nalishim data science va ML bo'lgani uchun keyingi loyihalarda LLM, embedding, qidiruv (RAG) va Telegram bot'ni qo'llab, bu bo'shliqni to'ldirmoqchiman.
- **Ma'lumotlar tahlili:** statistikalar bilan ishlash va dashboard qurish.
