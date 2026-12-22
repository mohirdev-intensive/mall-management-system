# Xarajatlar (Costs)

> Har sessiya oxirida AI bitta qator qo'shadi. Oxirida loyiha qancha vaqt va pulga tushganini bilasiz:
> buyurtmachi ham, ish beruvchi ham aynan shuni so'raydi.
> Tokenlar va narx vositadan olinadi (Claude Code: `/cost` yoki `/usage`, Codex: `/status`, Gemini CLI: `/stats`).
> Noma'lum bo'lsa `unknown` yoziladi, hech qachon o'ylab topilmaydi.

| Sana | Vosita / model | Faza | Vaqt (soat) | Tokenlar (in / out) | Narx ($) | Izoh |
|---|---|---|---|---|---|---|
| 2026-12-14 – 2026-12-15 | Claude Code / Claude Opus 5.5 | 1 (brainstorm) | ~4,6 (21:49–02:25, boshidan oxirigacha; faol vaqt noma'lum) | unknown (Desktop ilovada in/out ko'rinmaydi; kontekst ~224k) | unknown (Pro obuna, alohida $ yo'q; 5 soatlik limitning 15%) | Tahlil, PRD 0.1→0.3, 3 ta hook tuzatildi |
| 2026-12-15 – 2026-12-16 | Claude Code / Claude Opus 5.5 | 2–4 (research, rejalash, Stage 1a–1b) | ~20,7 (12-15 18:36 – 12-16 15:19, tungi va kunduzgi tanaffuslar bilan; faol vaqt noma'lum) | unknown (Desktop ilovada in/out ko'rinmaydi; kontekst 166k / 400k) | unknown (Pro obuna, alohida $ yo'q; 5 soatlik limitning 32%, haftalik 22%) | RESEARCH, ARCHITECTURE, STAGES; Render + Neon deploy; 0.0.1 va 0.1.0; ish parallel sessiyalarda — bu davr uchun boshqa qator qo'shilmasin |
| 2026-12-17 | Claude Code / Claude Opus 5.5 | 4 (Stage 2-5…2-8) | ~7,7 (14:18–22:01, boshidan oxirigacha; faol vaqt noma'lum) | unknown (Desktop ilovada in/out ko'rinmaydi) | unknown (Pro obuna, alohida $ yo'q) | i18n, SEO, xarita yo'li, dizayn C va palitra, foto tasmasi, 2-7 jonli tekshiruv, 0.2.0 reliz |
| 2026-12-17 – 2026-12-18 | Claude Code / Claude Opus 5.5 | 4 (Stage 3-1…3-3) | ~4,6 (12-17 22:20 – 12-18 ~01:45 va 15:07–16:19; tungi tanaffus hisobga olinmadi) | unknown (Desktop ilovada in/out ko'rinmaydi) | unknown (Pro obuna, alohida $ yo'q) | Admin zona tanlash, bo'sh zonalar, login rate limit + mustaqil review, audit jurnali; testlar Neon'da sekin (har to'liq ishga tushirish 13–27 daq.) |
| 2026-12-18 – 2026-12-21 | Claude Code / Claude Opus 5.5 | 4–6 (Stage 3-4…0.3.0, Yakun) | ~17,8 (12-18 16:19–16:29 ~0,2; 12-19 20:37–21:45 ~1,1; 12-20 15:18 – 12-21 01:38 ~10,3; 12-21 11:32–17:42 ~6,2; jurnal yozuvlari bo'yicha, dasturchi 2026-12-22 da tasdiqladi) | unknown (Desktop ilovada in/out ko'rinmaydi) | unknown (Pro obuna, alohida $ yo'q) | Birinchi admin, analitika, maxfiylik, ijara, rasm yuklash, 0.3.0 reliz, 8 ta tekshiruv savoli, portfolio boshlandi; qator 2026-12-22 da kechikib qo'shildi |
| 2026-12-22 | Claude Code / Claude Opus 5.5, kechqurun Opus 5.6 | 6 (portfolio), 4–5 (0.3.1) | ~4,8 (11:17–16:00 ~4,7; 21:52 dan ~0,1; jurnal yozuvlari bo'yicha; 16:00–21:52 orasida video yozishga ketgan vaqt noma'lum, qo'shilmagan) | unknown (Desktop ilovada in/out ko'rinmaydi) | unknown (Pro obuna, alohida $ yo'q) | PORTFOLIO.md 1–8 bo'limlari to'ldirildi va tasdiqlandi; repo public; 0.3.1 (telefonda aksiyalar) jonli; demo video havolasi, PROGRESS |

**Jami:** ~60,2 soat (4,6 + 20,7 + 7,7 + 4,6 + 17,8 + 4,8; boshidan oxirigacha, faol vaqt kamroq) · tokenlar unknown · $ unknown (Pro obuna)
