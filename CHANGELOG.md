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

## 2026-12-17 — Promotions, Uzbek and Russian, full bot menu, new design (0.2.0)
Source: developer, 2026-12-17 (Stage 2 of docs/STAGES.md)

### Added
- Promotions page with mall-wide and store filters; promotions also on the home page and the store page; expired ones disappear on their own.
- Full Telegram bot menu: find a store, floor map, promotions, about, address and hours, contact, language.
- Mini App sign-in checked on the server with Telegram's signature; it also works in Telegram Web and Desktop.
- Uzbek (Latin) and Russian on the site (Russian under /ru/) and in the bot; the bot remembers the chosen language.
- SEO: robots.txt, sitemap in both languages with hreflang, canonical links, link preview picture, structured data for the mall and each store.
- Laptop design: info strip, menu, search in the big photo, mall promotion band with a countdown, round categories, promotion cards with a discount sticker and a time bar, column footer.
- Store page photo strip (two more photos per store) and "similar and nearby stores" on laptops.
- Floor map names the entrance, escalator and toilet and shows the way: "Entrance · 1st floor → Escalator → 2nd floor → store".
- Bot avatar from the logo icon.

### Changed
- Warm cream, copper and ink colours instead of dark navy; the website stays light, dark only inside a dark Telegram.
- The site fills laptop and tablet screens; the phone layout is unchanged.
- A deploy goes out only after the tests pass in GitHub Actions.

### Fixed
- The map opened zoomed in on the store, hiding the entrance and the other stores; it now shows the whole floor.
- HEAD requests got "405", so uptime monitors would report the site as down.
- Language switch contrast and floor plan labels flagged by Lighthouse accessibility.
- Rate limiting used the wrong visitor IP behind Render's proxies.
- Two stores of one category showed the same card photo.

## 2026-12-16 — Find a store and see it on the floor map (0.1.0)
Source: developer, 2026-12-16 (Stage 1b of docs/STAGES.md)

### Added
- Store catalog with category and floor filters.
- Live search (HTMX) by store name and by what it sells; understands Russian words ("obuv", "kosmetika", "detskiy"), Cyrillic spelling and small typos.
- "Nothing found" state that offers the categories instead.
- Store card: category photo, description, floor, hours with "open now / closed", call, Telegram, share, "show on map".
- Floor map for 2 floors: the store is marked in red, zoom buttons, pinch-zoom on phones, tapping a store opens its card.
- Home page: mall photo, search, 8 category tiles with photos, a card that opens the floor map, address, hours and contact.
- Demo mall data loaded on every deploy: 2 floors, 8 categories, 14 invented stores.
- Free Unsplash photos as WebP with credits in static/img/CREDITS.md.

### Changed
- The home page's large photo is preloaded and lower photos load only when scrolled to (Lighthouse mobile 93 / 100 / 100 / 100).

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
