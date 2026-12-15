## Now
Phase 3 (planning) started: stack and hosting are decided (Django + HTMX + Neon, bot inside Django, Koyeb free).
Waiting for the developer to approve the Phase 3 plan; then ARCHITECTURE.md, STAGES.md, HTML mockup, README.

## Open
- [ ] Phase 3: ARCHITECTURE.md, STAGES.md, decisions, project README, HTML mockup
- [ ] After the first deploy: measure cold start (3 tries after ≥1 h idle); if above the threshold, move to Railway before submission (OPEN_QUESTIONS #19)
- [ ] Build: test that initData validation rejects a forged or outdated hash (RESEARCH.md §2.3)
- [ ] Build: webhook view returns 200 fast; check getWebhookInfo pending_update_count after deploy (RESEARCH.md §2.5)
- [ ] Make the repo public before submission

## Phases
- [ ] 3. Planning: detailed PRD, docs/ARCHITECTURE.md, docs/STAGES.md, docs/decisions.md, project README
- [ ] 4. Build: stage by stage, VERSION + CHANGELOG + git tag per stage
- [ ] 5. Ship: live URL, docs/DEPLOY.md with rollback steps
- [ ] 6. Reflect: PORTFOLIO.md, ai-log/PROGRESS.md

## Done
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
