## Now
Phase 4, Stage 1a (0.0.1): hosting is Render free + Neon; render.yaml, build.sh and docs/DEPLOY.md are ready, 26 tests pass.
Next: the developer puts the Neon dev branch URL into .env and creates the Render Blueprint; then first deploy, setup_bot --url, cold-start measurement.

## Open
- [ ] Stage 1a: favicon from docs/design/icon.svg; bot avatar PNG (640x640) from it for BotFather
- [ ] Stage 1a: developer switches local .env to the Neon dev branch and removes the main branch URL
- [ ] Stage 1a: developer creates the Render Blueprint and enters the secrets (docs/DEPLOY.md)
- [ ] Stage 1a: first deploy — check /health/, https redirect, build reaches Neon; run setup_bot --url
- [ ] Stage 1a: developer creates the bot in BotFather (token into .env / Koyeb only), uploads the avatar
- [ ] Stage 1a: run `manage.py setup_bot` after deploy; check getWebhookInfo
- [ ] Stage 1a: docs/DEPLOY.md with rollback; VERSION 0.0.1, CHANGELOG, tag v0.0.1
- [ ] After the first deploy: measure cold start of the site and of the bot /start reply (3 tries after ≥1 h idle); if the median is above 5 s, move to Railway before submission
- [ ] Build: test that initData validation rejects a forged or outdated hash (RESEARCH.md §2.3)
- [ ] Make the repo public before submission

## Phases
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
- [x] Stage 1a: hosting switched to Render free + Neon; render.yaml, build.sh, docs/DEPLOY.md; Render host names read automatically (0.0.0)
- [x] Stage 1a: Django 6.1.4 skeleton, settings from .env, WhiteNoise, Procfile (0.0.0)
- [x] Stage 1a: home page in palette B with logo, /health/, Telegram theme script (0.0.0)
- [x] Stage 1a: bot webhook with secret_token, /start reply with Mini App button, setup_bot command, tests (0.0.0)
- [x] 3. Planning: docs/ARCHITECTURE.md, docs/STAGES.md, decisions, README, design mockup and logo (0.0.0)
- [x] Phase 3: logo chosen — variant 2, map pin (0.0.0)
- [x] Phase 3: palette B chosen; Manrope font bundled; logo variants generated (0.0.0)
- [x] Phase 3: ARCHITECTURE.md, STAGES.md, design mockup, project README drafted (0.0.0)
- [x] Phase 3: choose stack and hosting (0.0.0)
- [x] 2. Research: docs/RESEARCH.md with sources and a recommendation (0.0.0)
- [x] 1. Brainstorm: docs/brainstorm/01–03, docs/OPEN_QUESTIONS.md, docs/PRD.md 0.3 approved (0.0.0)
- [x] Fix mentor commands to point to AGENTS.md section 8 (0.0.0)
- [x] Fork the template (0.0.0)
- [x] Choose a project: mall-portal, named GoodBuy (0.0.0)
- [x] Read and analyse all repo files and stakeholder inputs (0.0.0)
- [x] Fix security_check hook for Windows (python fallback) (0.0.0)
- [x] Decide MVP modules and version order; Mini App in first release (0.0.0)
- [x] Decide scope: TZ MVP minus 4 cuts, 3 versions, 12 days (0.0.0)
- [x] Fix hook scripts to read stdin as UTF-8 (0.0.0)
