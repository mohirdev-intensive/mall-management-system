## Now
Phase 3 (planning): palette B and logo variant 2 (map pin) are chosen; design is in docs/design/.
Waiting for the developer to approve ARCHITECTURE.md and STAGES.md; then Phase 3 closes and Stage 1a (0.0.1) starts.

## Open
- [ ] Phase 3: developer approves ARCHITECTURE.md and STAGES.md
- [ ] Stage 1a: favicon from docs/design/icon.svg; bot avatar PNG (640x640) from it for BotFather
- [ ] Stage 1a: Django 6.1 project, stores and bot apps, requirements.txt, .env.example
- [ ] Stage 1a: settings from .env, DEBUG off in production, WhiteNoise, /health/
- [ ] Stage 1a: base.html and home page skeleton in the chosen palette
- [ ] Stage 1a: Neon database and Koyeb deploy from GitHub
- [ ] Stage 1a: bot /start with Mini App button, setWebhook with secret_token, webhook tests
- [ ] Stage 1a: docs/DEPLOY.md with rollback; VERSION 0.0.1, CHANGELOG, tag v0.0.1
- [ ] After the first deploy: measure cold start of the site and of the bot /start reply (3 tries after ≥1 h idle); if the median is above 5 s, move to Railway before submission
- [ ] Build: test that initData validation rejects a forged or outdated hash (RESEARCH.md §2.3)
- [ ] Build: webhook view returns 200 fast; check getWebhookInfo pending_update_count after deploy (RESEARCH.md §2.5)
- [ ] Make the repo public before submission

## Phases
- [ ] 3. Planning: detailed PRD, docs/ARCHITECTURE.md, docs/STAGES.md, docs/decisions.md, project README
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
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
