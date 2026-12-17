## Now
Phase 4, Stage 2 (0.2.0): 2-1…2-6 done; laptop design C and warm palette applied locally (developer's choice), waiting for the developer's look.
Next: extra store photos (needs download approval); then 2-7 live check (/sitemap.xml, /robots.txt, /ru/, bot in Russian, Telegram link preview) and Lighthouse mobile; then 2-8 release 0.2.0.

## Open
- [ ] Store pages: 2–3 extra photos per store for the photo strip (Unsplash download needs the developer's OK; real ones come with admin upload in 0.3.0)
- [ ] Link preview in Telegram shows no picture: find out which link was sent; refresh with @WebpageBot after the site is awake
- [ ] Stage 2-7/2-8: live check, Lighthouse, release 0.2.0
- [ ] Stage 1a: favicon PNG/ICO fallback from docs/design/icon.svg (SVG favicon already served)
- [ ] Cold start rounds 2-3 after ≥1 h idle (site + bot /start), then choose hosting (OPEN_QUESTIONS #24)
- [ ] Stage 3: F13a minimal tenant flow (bot promotion -> admin approval), last task, first to cut
- [ ] Make the repo public before submission

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Laptop design C (developer's pick of 3 mockups): info strip, menu header, hero search, promotion band with countdown, round categories, promotion cards with sticker and time bar, mall info | map, footer, store cover with floating card and similar stores; warm cream/copper palette instead of navy; phone layout unchanged; checked at 375, 768, 1366 px, uz/ru, Telegram dark (0.2.0)
- [x] Fix: site fits laptop and tablet screens — 768 px+: 720 px page, 4 category columns, store and promo grids; 1024 px+: 1120 px page, home in two columns, store card photo | details, map | store and route; phone layout unchanged; checked at 375, 768, 1366 px, developer report 2026-12-17 (0.2.0)
- [x] Fix: map from a store card opens on the whole floor (no 2x zoom), store pulses red; entrance, escalator and toilet named (uz/ru); route line "Kirish · 1-qavat → Eskalator → 2-qavat → store", developer report 2026-12-17 (0.2.0)
- [x] Bot in Russian checked by the developer: after choosing Russian, replies come in Russian (0.2.0)
- [x] Developer uploaded the bot avatar in BotFather (0.2.0)
- [x] Developer renamed the v0.1.0 GitHub Release (was "Added") (0.2.0)
- [x] Bot avatar: docs/design/bot-avatar-640.png (640x640, square, fixed light palette) from icon.svg via bot-avatar.svg (0.2.0)
- [x] Checked the v0.1.0 GitHub Release: it exists, marked Latest; its title is "Added" (0.2.0)
- [x] Stage 2-6: SEO — robots.txt, sitemap.xml (both languages, hreflang, store lastmod), canonical without query, hreflang links, og:image JPEG, JSON-LD ShoppingCenter + Store; addresses from SITE_URL, 12 tests (0.2.0)
- [x] Stage 2-5: languages — Uzbek Latin + Russian interface on site and bot (/ru/ prefix, gettext, BotChat), Cyrillic in search; i18n check in CI (0.2.0)
- [x] CI: GitHub Actions runs makemigrations --check and tests on PostgreSQL 17, first run green; Render Auto-Deploy "After CI Checks Pass" (developer set it in the Dashboard; render.yaml checksPass) (0.2.0)
- [x] Stage 2-4: Mini App initData signature check (bot/webapp.py), /tg/auth/ puts the Telegram user id in the session, CSRF on, 1 h window, rate limit 60/min in a DB cache, independent review fixed, 24 tests (0.2.0)
- [x] Stage 2-3: bot menu (7 TZ items + open app), free text = search with card and map buttons, running promotions, address with open/closed, 17 bot tests (0.2.0)
- [x] Fix: each store of a category has its own card picture (7 new photos, Store.cover, data migration), developer report 2026-12-16 (0.2.0)
- [x] Stage 2-2: /promos/ page (mall / store filter, "N kun qoldi"), home block (3 soonest), store card block; Uzbek short dates; 360 px checked (0.2.0)
- [x] Stage 2-1: promos app: Promotion model (store empty = mall-wide), current() date filter, admin with status filter, 6 demo promotions via seed_demo (0.2.0)
- [x] Stage 1b-8: release 0.1.0 — VERSION, CHANGELOG, README with 4 screenshots, STAGES and PLAN.md updated (0.1.0)
- [x] Stage 1b: developer checked pinch-zoom on a real phone (0.1.0)
- [x] Stage 1b-7: checked inside Telegram by the developer (0.1.0)
- [x] Stage 1b-7: Lighthouse mobile on the live site — Performance 93, Accessibility 100, Best Practices 100, SEO 100 (target ≥80) (0.1.0)
- [x] Stage 1b-7: home page with hero photo, 8 category tiles, map card, mall info with building photo; category photo on the store card; 360 px checked; 91 tests (0.1.0)
- [x] Stage 1b-6: floor map /map/ (2 SVG floors, red zone, zoom + pinch, zone -> card, card button), 86 tests (0.1.0)
- [x] Stage 1b-5: store card actions (call, Telegram, share, back to results), 75 tests (0.1.0)
- [x] Stage 1b-4: catalog /stores/ with filters and live search (HTMX), first store card, home search box, 71 tests (0.1.0)
- [x] Stage 1b-3: search (normalize, Cyrillic to Latin, Russian synonyms, typo fallback), 60 tests (0.1.0)
- [x] Stage 1b-1: models Floor, Category, Store; migration with pg_trgm; admin (0.1.0)
- [x] Stage 1b-2: demo data (2 floors, 8 categories, 14 stores), seed_demo on deploy, 42 tests (0.1.0)
- [x] Stage 1a released: VERSION 0.0.1, CHANGELOG, tag v0.0.1 (0.0.1)
- [x] Stage 1a: bot token rotated (developer), setup_bot --url rerun, getMe and getWebhookInfo OK (0.0.1)
- [x] Stage 1a: home banner variant 1 "Xarita" (3 variants in docs/design/banners.html) (0.0.1)
- [x] Stage 1a: bot /start opens the Mini App on Render; getWebhookInfo clean (0.0.1)
- [x] Stage 1a: docs/DEPLOY.md with rollback; setup_bot run and checked with getWebhookInfo (0.0.1)
- [x] Stage 1a: first deploy on Render; /health/, https redirect, webhook 403, setup_bot --url verified (0.0.1)
- [x] Stage 1a: local .env on the Neon dev branch, production URL only on Render (0.0.1)
- [x] Stage 1a: hosting switched to Render free + Neon; render.yaml, build.sh, docs/DEPLOY.md; Render host names read automatically (0.0.1)
- [x] Stage 1a: Django 6.1.4 skeleton, settings from .env, WhiteNoise, Procfile (0.0.1)
- [x] Stage 1a: home page in palette B with logo, /health/, Telegram theme script (0.0.1)
- [x] Stage 1a: bot webhook with secret_token, /start reply with Mini App button, setup_bot command, tests (0.0.1)
- [x] 3. Planning: docs/ARCHITECTURE.md, docs/STAGES.md, decisions, README, design mockup and logo (0.0.1)
- [x] Phase 3: logo chosen — variant 2, map pin (0.0.1)
- [x] Phase 3: palette B chosen; Manrope font bundled; logo variants generated (0.0.1)
- [x] Phase 3: ARCHITECTURE.md, STAGES.md, design mockup, project README drafted (0.0.1)
- [x] Phase 3: choose stack and hosting (0.0.1)
- [x] 2. Research: docs/RESEARCH.md with sources and a recommendation (0.0.1)
- [x] 1. Brainstorm: docs/brainstorm/01–03, docs/OPEN_QUESTIONS.md, docs/PRD.md 0.3 approved (0.0.1)
- [x] Fix mentor commands to point to AGENTS.md section 8 (0.0.1)
- [x] Fork the template (0.0.1)
- [x] Choose a project: mall-portal, named GoodBuy (0.0.1)
- [x] Read and analyse all repo files and stakeholder inputs (0.0.1)
- [x] Fix security_check hook for Windows (python fallback) (0.0.1)
- [x] Decide MVP modules and version order; Mini App in first release (0.0.1)
- [x] Decide scope: TZ MVP minus 4 cuts, 3 versions, 12 days (0.0.1)
- [x] Fix hook scripts to read stdin as UTF-8 (0.0.1)
