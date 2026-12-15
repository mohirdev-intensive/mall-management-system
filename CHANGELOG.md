# Changelog

Notable changes to this project. Newest first. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versions: [SemVer](https://semver.org/).

<!--
Every release (end of a stage) gets one entry. The version in parentheses equals the VERSION file.

## YYYY-MM-DD — Short description (X.Y.Z)
Source: <who asked>, <date> (<their words or the reason>)

### Added
- One item per bullet; the first line stands alone.
### Changed
### Fixed
### Removed

Then: git tag -a vX.Y.Z -m "Short description" && git push --tags
-->

## 2026-12-15 — Skeleton live on Render, Telegram bot opens the Mini App (0.0.1)
Source: developer, 2026-12-15 (Stage 1a of docs/STAGES.md)

### Added
- Django 6.1 project: home page with the mall's hours, address, contact and "open now / closed" status.
- Live site on Render free + Neon PostgreSQL: https://goodbuy-kzdm.onrender.com (render.yaml, build.sh).
- `/health/` returns 200 and the app version.
- Telegram bot @GoodBuyMallBot: `/start` replies with a button that opens GoodBuy as a Mini App; menu button.
- Webhook protected by Telegram's secret token (403 without it).
- `manage.py setup_bot --url` sets the webhook, `/start` command and menu button from a laptop.
- Brand: midnight-blue palette, Manrope font (self-hosted), gold map-pin logo, light and dark themes that follow Telegram.
- Home banner "Xarita": an isometric floor map with a route to the gold pin.
- docs/DEPLOY.md with steps, rollback and the cold-start measurement table.

### Fixed
- A Telegram network error no longer prints the bot token.
