## Now
Phase 4, Stage 1b (0.1.0) started: catalog, search, store card, floor map. 0.0.1 released and tagged (v0.0.1 pushed).
1b-1…6 live on Render (redeploy after a Render internal error, 2026-12-16).
1b-7 live (2026-12-16): LCP = server wait + ~60 ms, CLS 0; server wait is 1.3–13 s (free tier). Lighthouse mobile 93/100/100/100, Telegram check passed. Next: Stage 1b-8 release 0.1.0 (VERSION, CHANGELOG, README screenshots, PLAN.md, tag); developer tests pinch on a real phone; developer runs cold-start rounds 2-3 (docs/DEPLOY.md).

## Open
- [ ] Stage 1a: favicon from docs/design/icon.svg; bot avatar PNG (640x640) from it for BotFather
- [ ] Stage 1a: developer uploads the bot avatar in BotFather
- [ ] Cold start rounds 2-3 (site + bot /start, ≥1 h idle), then choose hosting (OPEN_QUESTIONS #24)
- [ ] Stage 1b-8: release 0.1.0 (VERSION, CHANGELOG, README screenshots, tag)
- [ ] Build: test that initData validation rejects a forged or outdated hash (RESEARCH.md §2.3)
- [ ] Stage 3: F13a minimal tenant flow (bot promotion -> admin approval), last task, first to cut
- [ ] Make the repo public before submission

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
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
