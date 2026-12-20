# Decisions

Every decision someone could question later: a library, database, architecture,
hosting, data format, or an approach tried and rejected. Newest first.
Never edit an old entry: add a new one that supersedes it and say so.

<!--
## YYYY-MM-DD — <the decision, one line>
Why: <the reason, with the number or evidence that settled it>
Rejected: <alternatives and why not>
Revisit when: <the condition that would change it>
-->

## 2026-12-21 — Release 0.3.0 without F13a (tenant sends a promotion from the bot)
Why: STAGES.md named F13a "last, first to cut"; Stage 3 took longer (review fixes, picture storage) and five days remain until 26 Dec for the Yakun tasks (README, DEPLOY, portfolio, demo video). The admin already adds promotions for any store.
Rejected: holding the release until F13a is done (the finished work would wait unreleased and untagged).
Revisit when: Yakun tasks are done before 26 Dec, or the stakeholder asks for tenants to post themselves.

## 2026-12-21 — Uploads: at least 600x400, cropped to the 16:10 frame around the sharpest part
Why: the first live upload was a 194x242 thumbnail: it was stretched and looked blurred, and the cover showed only its top. The developer wants the picture to fill the frame. A picture higher than 16:10 is cropped at upload, and the rows with the most fine detail are kept, because the subject is usually in focus. The cover itself had a CSS fault (a grid row grew with the picture, so nothing was centred), fixed for the demo pictures too.
Rejected: the whole picture over a blurred copy of itself (built first, the developer saw it and did not want it, never released); a plain centre crop (cuts a subject that is not in the middle); a crop tool in the admin (more work than Stage 3 allows).
Limits: the choice is a guess and can be wrong; only the cropped version is kept. The promotion card (16:7) and the laptop cover are wider than 16:10 and cut more. Pictures uploaded before this change must be uploaded again. ASSUMPTION: 600x400 is our choice.
Revisit when: an admin complains about a wrong crop, then add the choice top / middle / bottom.

## 2026-12-20 — Uploads: every picture is re-encoded to WebP, own 60-line storage class with boto3
Why: copying only the pixels into a new file removes the GPS location phones hide in photos, refuses files that only pretend to be pictures, and turns a 0.6-10 MB photo into roughly 40-200 KB, which keeps the free 5 GB of monthly traffic enough. Random names: nothing is overwritten and browsers may cache for a year. A replaced, cleared or deleted picture is removed from the bucket after the database commit. Demo pictures stay in static/ and are used when nothing is uploaded.
Rejected: django-storages (PyPI lists Django only up to 5.1, we run 6.1; we need save, delete and an address); serving pictures through Django (two free workers would be busy with files); saving to disk when the bucket is not set up (on Render the picture would silently disappear).
Limits: JPG, PNG, WebP up to 10 MB; HEIC (iPhone's original format) is refused with a message. One picture per store; the gallery is still demo files.
Revisit when: the stakeholder wants several pictures or video per store.

## 2026-12-20 — Uploaded pictures live in Neon Object Storage, in a separate Neon project
Why: Render free loses uploaded files on every restart, and Cloudinary does not accept sign-ups from Uzbekistan. Neon needs no new account, has the Frankfurt region and 5 GB free (RESEARCH.md §3.6). A separate project, because the free 5 GB of monthly traffic is shared by a project's files and database: pictures must not be able to suspend the site's database. Two public_read buckets: goodbuy (Render) and goodbuy-dev (laptop).
Rejected: pictures in a PostgreSQL table (their traffic counts against the database), Supabase (pauses after a week), Cloudflare R2 (checkout, own domain), ImageKit (availability in Uzbekistan unknown).
Revisit when: the first real upload fails or is slow from Uzbekistan, or traffic nears 5 GB a month. The S3 protocol keeps a move mostly a change of settings.

## 2026-12-20 — Hosting stays on Render free, although the cold start is over the 5 s limit
Supersedes the 5-second rule in the hosting entry of 2026-12-15 (move to a paid host when the median is above 5 s).
Why: the developer's decision after three rounds (site: > 26 s, ~40 s, > 40 s): the project stays at $0.
Accepted: the first visit after 15 idle minutes waits about 40 s, and the bot is slow at the same moment. README will say so, and the site should be opened a minute before a demo.
Rejected: Render Starter ($7/month), Railway Hobby ($5/month), keeping the service awake with pings (may count as bypassing the plan's limits, RESEARCH.md §3.5).
Revisit when: a real client uses it, or the wait costs points at the submission.

## 2026-12-20 — Fixes after the independent review: bot limit 30 messages/min per chat, admin file names checked, RECOVER switch for a second superuser
Why: a fresh agent read the auth, webhook, initData and rate-limit code without our notes: 0 high, 2 medium, 7 low. The developer approved fixing seven. (1) The site's limits never covered the bot, so one chat could fill the free database; now 30 messages a minute per chat, the rest get no answer, and bot events share the site-wide limits. (2) A wrong photo name made public pages answer 500 in production; the admin refuses it and the pages fall back to the category photo or the icon. (3) Site-wide analytics counters count accepted events only.
Changed from the reviewer's proposal: it suggested that ensure_admin always skips when a superuser exists. docs/DEPLOY.md uses the same command to get back in after a forgotten password, so that would have locked the developer out. A second superuser now needs DJANGO_SUPERUSER_RECOVER=1.
Limits: one address can still use up the daily analytics quota in about 2.8 hours (120 a minute against 20,000; it was 67 minutes). Only statistics suffer; a longer counter per address would contradict the 1 minute promised on the privacy page. A floor plan that disappears after it was saved still breaks /map/ and /rent/.
Rejected: a middleware that refuses odd characters everywhere (hides which input each view accepts).
Revisit when: real visitors hit the bot limit, or the site gets a custom domain with IPv6 (finding L3).

## 2026-12-20 — Rent section (F18): free units are computed from the floor plans, contact by phone/Telegram, no form
Why: the developer asked for it; the TZ does not. A unit is free when no store (hidden ones included) is bound to its zone, the same rule the map already used, so the list can never disagree with the map and the admin has nothing extra to fill in. No application form: it would collect names and phone numbers (consent, retention, spam protection) right after the privacy page promised we do not.
Rejected: a Unit table with area and price (nobody gave us these numbers; worth it when the stakeholder does); an application form (above); a made-up Telegram username (it could belong to a real person).
Revisit when: the stakeholder gives areas and prices, or wants applications stored in the admin.

## 2026-12-20 — Privacy (F17): chat language kept 12 months, /delete in the bot, no consent banner
Why: TZ §7 asks for a privacy policy and a retention period. The developer approved all three points. The chat id is the only personal data in our tables; 12 months covers a person who visits a mall once or twice a year. No banner: no advertising or tracking cookies, anonymous statistics, no phone numbers collected. The page reads both periods from the code that deletes the data.
Also changed: rate-limit counters now store an HMAC of the address instead of the address, and finished counters are deleted at most once a minute. Before this, Django's DatabaseCache kept expired rows until 100,000 entries, so the page's promise about addresses would have been false.
Rejected: 3 months (the choice is forgotten too often); no limit (against TZ §7); deletion by writing to the admin (slow, manual).
Limits: prune_chats and prune_events run only on deploy, so rows can outlive the period until the next one. The text was not checked by a lawyer (TZ §7 asks for it) and the page says so.
Revisit when: a form collects a phone number (consent goes on that form), or there is a real client with a lawyer.

## 2026-12-20 — Analytics details decided by the developer: 90 days, share apart, result count stored, no "no result" list
Supersedes the ASSUMPTION part of "2026-12-19 — Analytics (F15)" (OPEN_QUESTIONS #31); the rest of that entry stands.
Why: (1) the final search word comes from the browser, with the server limiting length and request rate because browser data can be faked; (2) events are kept 90 days instead of 180: enough to compare a month with the previous one, and the free database stays small. The TZ gives no retention period (checked 2026-12-20); §3 asks for day/week/month reports, which 90 days covers; (3) "share" stays its own column: a caller plans to visit, a sharer shows a friend, and adding them up would inflate contacts; (4) the "words with no result" list is removed from the report for now, but each search stores its number of results (`Event.results`, 0 = nothing found). The top-10 counts all searches, with or without results.
Correction: the 2026-12-19 entry says the no-result data was "not asked by the TZ". The Russian TZ §8 does ask to track the share of successful searches; `results` makes it possible to calculate, the report does not show it yet.
Limit: `prune_events` runs only on deploy, so without deploys rows can stay longer than 90 days.
Rejected: a yes/no "found" field (the count can answer more later for the same cost); 180 days.
Revisit when: the stakeholder wants the share of successful searches or year-on-year comparison, or deploys become rare (then a scheduled job).

## 2026-12-19 — Analytics (F15): own Event table, page views counted on the server, search words and contact clicks by beacon
Why: PRD F15 asks for daily counts and the top-10 words, nothing more. One table plus a GROUP BY in the admin is ~200 lines and keeps everything in our own database. The catalog's live search sends a request every 300 ms ("ki", "kiy", "kiyim"), so the browser sends the final word once (Enter, leaving the box, opening a result, leaving the page) with navigator.sendBeacon to POST /e/; tel: and t.me clicks leave the site, so they come the same way. The server checks every field (type from a fixed list, store must be shown, "found" recomputed by searching). No IP, Telegram id or user agent is stored; the per-address rate-limit counter keeps the address in the cache for at most 61 s. Robots (User-Agent) and HEAD are not counted. Site and Mini App are both "site": a page request cannot tell them apart.
ASSUMPTION (OPEN_QUESTIONS #31, the developer said "Ha, boshla" without picking): beacon for the final search word; events kept 180 days (`prune_events` in build.sh); "share" shown apart from call/Telegram; a "searches with no result" list added (not asked by the TZ, feeds synonyms, decisions 2026-12-16 "Revisit when").
Limits accepted: searches opened from a shared ?q= link or with JavaScript off are not counted; a robot that pretends to be a browser is counted; per-day counts, not unique visitors.
Rejected: Google Analytics / Plausible (third-party script, cookies, consent banner; more than "simple"); logging every HTMX search request (garbage top-10); merging prefixes on the server (needs to recognise the visitor by IP or cookie = personal data).
Revisit when: the stakeholder wants weekly/monthly reports or unique visitors (TZ §3 full), or traffic outgrows one table (then daily rollups).
Independent review (fresh agent, code only, 2026-12-19) found: (1) HIGH per-address limit alone lets one IPv6 host (a whole /64) or many addresses fill Neon's 0.5 GB and push the admin-login counters out of the shared cache → fixed: site-wide 300/min and 20 000/day checked first, IPv6 counted by /64; (2) MEDIUM other websites could fire /e/ from their visitors' browsers (beacons need no preflight) → fixed: Sec-Fetch-Site / Origin must be ours (403); (3) MEDIUM a cache failure in the rate-limit check would turn the card, promotions and map pages into a 500 → fixed: allowed() and record() never raise, test; (4) MEDIUM floor tabs and filter chips counted as new opens → fixed: only an open without ?floor= / ?kind= counts; (5) LOW NodeList.forEach missing in old WebViews → fixed; (6) LOW comment claimed shared ?q= links were counted → fixed, documented above; (7) LOW chunked body skips the 1 KB size check → accepted, Django's 2.5 MB limit stays; (8) style.

## 2026-12-19 — First production admin created by `ensure_admin` in build.sh from DJANGO_SUPERUSER_* env vars
Why: the developer could not log in to the live admin: no user existed in the production database, and the login page cannot register one. Render's free plan has no Shell for `createsuperuser`. The command creates the superuser only if that username does not exist, runs Django's password validators, never changes an existing password and never prints it; with no variables set it does nothing. The password lives only in the Render Environment and should be removed after the first login.
Rejected: running `createsuperuser` locally with the production DATABASE_URL (puts the production database address on the laptop, against decisions 2026-12-15); a data migration with a fixed password (a password in git); a sign-up page (F12: one admin, no registration).
Revisit when: there is a paid plan with Shell, or several admins need accounts (then create them inside the admin).

## 2026-12-18 — Audit log (F14) = Django's own LogEntry, shown read-only in the admin
Why: Django's admin already writes a LogEntry (user, time, object, which fields) on every add, change and delete, so F14 needs no new model or library, only a page. The page refuses add, change and delete even to a superuser, and only users with the view_logentry permission (the superuser) see it.
Limits (known, accepted for the demo): it records changes made through the admin only, not `seed_demo`, the Django shell or a future bot flow (F13a must write its own LogEntry); it names changed fields, not old and new values; someone with direct database access can still edit rows (a tamper-proof log would need an append-only table or an external log service).
Rejected: django-simple-history or django-auditlog (old/new values for every model, extra tables and migrations; more than TZ §3 asks); a custom AuditEvent model (duplicates LogEntry).
Revisit when: the stakeholder needs old/new values or tenants change data outside the admin (F13).

## 2026-12-18 — Admin login rate limit: 5 failures per address+username and 20 per address in 15 min, own code
Why: PRD F16 and AGENTS.md §7. The counter already existed for /tg/auth/ (goodbuy/ratelimit.py, PostgreSQL cache shared by both workers). Failures are counted from Django's user_login_failed signal; a wrapper on /admin/login/ refuses a POST with 429 before the password is checked, so the right password does not reveal itself once blocked. The numbers are an ASSUMPTION (the TZ gives none): 5 tries leaves room for typos, 20 per address stops trying many usernames.
Rejected: blocking by username alone (anyone could lock the real admin out by typing its name five times); django-axes (own tables, migrations and many settings for one admin); a CAPTCHA (third-party service, worse UX for one admin).
Revisit when: there are several admins or tenant logins (F13), or blocked addresses must be listed in the admin (then django-axes).
Independent review (fresh agent, code only, 2026-12-18) found: (1) MEDIUM the pre-check keyed the raw username while Django counts the NFKC-normalized one, so fullwidth "ａdmin" skipped the 5-try limit → fixed (NFKC + casefold, test); (2) MEDIUM DatabaseCache culls a third of its rows past MAX_ENTRIES=300, counters included → fixed (MAX_ENTRIES 100 000, test); (3) LOW read-then-write race, at most ~2x tries with 2 workers → accepted, documented; (4) LOW client_ip trusts the measured Render hop count (OPEN_QUESTIONS #26) → accepted, re-check after any proxy/CDN change; (5) LOW an attacker behind the same NAT/CGNAT as the admin can block the admin for 15 min; IPv6 /64 rotation gives fresh per-address counters → accepted for one demo admin; (6) LOW receivers registered only via urls.py import → fixed (StoresConfig.ready).

## 2026-12-17 — Demo floor plans get one free unit per floor (f1-a8, f2-b8), shown as "Ijaraga" / "Сдаётся"
Why: all 14 zones were taken by the 14 demo stores, so the admin's zone list was empty and PRD F11 ("the admin adds a new store and binds it to a zone") could not be shown. The SVG keeps its 400x300 size (the map CSS fixes a 4:3 ratio): floor 1's top row went from 4 units of ~86 px to 5 of 68 px, floor 2's 130 px unit f2-b5 was split in two. Every store name still fits at 360 px (checked in the browser). Developer approved, 2026-12-17.
Rejected: a wider plan (aspect ratio, map CSS and zoom change); freeing a zone by deleting a demo store (the demo loses a store); a unit of a hidden store shown as for rent (hidden = closed for a while, the unit is still taken).
Revisit when: the stakeholder sends the real floor plans (OPEN_QUESTIONS #2).

## 2026-12-17 — Demo store galleries as static files found by name, no database field
Why: The developer wanted 1–2 more photos on store pages and approved downloading them. 28 Unsplash photos (2 per store, 2.1 MB) live in static/img/store/gallery/<slug>-1.webp, -2.webp; the view finds them with staticfiles finders (cached). Real photo upload is planned for 0.3.0 and will need its own model (several photos per store, order, alt text); adding a JSON field now would be a migration we would replace soon.
Rejected: a JSONField/CharField on Store (a migration to throw away in 0.3.0); a StorePhoto model now (that is the 0.3.0 upload work); showing the strip only on laptops (the developer asked for more photos, and phones are the main users).
Revisit when: 0.3.0 adds admin photo upload; then delete the gallery folder and _gallery().

## 2026-12-17 — Laptop design C and warm palette C; supersedes "two-column laptop layout" and palette B
Why: The developer rejected the two-column laptop layout ("betartib") and picked mockup C (docs/design/desktop-variants/c-aksiya.html) from three. On 1024 px+ everything is stacked full width: info strip, menu header, photo hero with search, mall-wide promotion as a band with a countdown, round categories, store promotions as big cards with a sticker and a time bar, mall info | map, column footer; store page: wide cover, floating card, similar stores. The developer asked for City Mall-like colours instead of dark navy: cream #F8F3EF, copper accent #8F523F, slate ink #1C2331 (City Mall's site uses cream + copper #BC7D6B + ink #1A212F; ours are our own shades, accent darkened so text is 5.5:1 on cream). AI decision: on the web the site is always light (malls' sites are light); dark stays only inside Telegram when Telegram is dark. The sticker shows a number only when the title contains one (no invented discounts).
Rejected: keep two columns (developer disliked it); copy City Mall's exact colours and logo style (another brand's identity); keep dark mode on the web (a dark OS made the site dark navy, which the developer did not want).
Revisit when: the client gives brand colours, or users ask for a dark web theme.

## 2026-12-17 — Responsive layout: phone layout stays the base, two CSS breakpoints (768 px, 1024 px) for tablet and laptop
Why: the developer saw the site as a 560 px column on a laptop (1366 px). The TZ asks "mobile-first, works on a laptop too" (PRD non-functional). Mobile-first CSS keeps the phone and the Telegram Mini App (Telegram Desktop opens it in a narrow window) exactly as tested; wider screens only add `@media (min-width: …)` rules. Three wrapper divs (`.home-cols`, `.store-cols`, `.map-cols`) are plain blocks on phones and become CSS grids at 1024 px. The hero `sizes` now asks for the 1280 px photo on wide screens.
Rejected: a separate desktop template (two copies of every page to keep in sync); a CSS framework such as Bootstrap/Tailwind (a rewrite of 250 lines of working CSS for two breakpoints); a top navigation bar for desktop (more work, the pages already link to each other; revisit after the client sees it).
Revisit when: the client asks for a desktop navigation menu, or screens wider than 1440 px look empty.

## 2026-12-17 — Map from a store card opens on the whole floor with landmarks and a text route; no drawn path, no "you are here"
Why: the developer found (2026-12-17, phone) that the 2x zoom on the store hid the entrance and the other shops, so the map did not answer "how do I get there". The red zone already pulses, so the whole floor still shows the store at once. Landmarks (entrance, escalator, toilet) get names drawn by the page (`data-kind` in the plan, gettext), so they follow the language; the route is a short text from the entrance floor ("Kirish · 1-qavat → Eskalator → 2-qavat → store"). Developer chose option A (half a day, inside the TZ).
Rejected: B — a drawn dashed path along corridors (needs a corridor graph and path finding, 1–2 days, not in the TZ; OPEN_QUESTIONS #29 for the client); "you are here" (a phone does not know its position indoors; QR navigation is TZ §9 phase 2); keeping the zoom with a smaller factor (still hides the entrance on a 360 px phone).
Revisit when: the client answers #29, or real plans with several entrances arrive (the route then needs the nearest entrance).

## 2026-12-17 — SEO (F10): Django sitemaps with hreflang, absolute addresses from SITE_URL, JSON-LD built in Python, one JPEG preview image
Why: `django.contrib.sitemaps` with `i18n`, `alternates` and `x_default` writes both language versions and their hreflang twins itself (tested), so the 2-5 choice of language-in-URL pays off here. Every absolute address (sitemap, canonical, og:image, JSON-LD) comes from `SITE_URL`, not the Host header, same rule as the store share link. JSON-LD is built as a dict and escaped like `json_script`, so a "</script>" typed in the admin stays data (test). Preview image: one 1200x630 JPEG (156 KB) cut from the hero photo, because link previews read JPEG everywhere and WebP is not certain. Canonical drops the query: `/stores/?q=obuv` and `/map/?store=x` are views of one page.
Rejected: a hand-written sitemap template (easy to break the hreflang XML); `django.contrib.sites` (one more table for one domain we already have in SITE_URL); og:title/og:description (Django cannot render the title block twice; previews fall back to `<title>` and the description); a per-store preview image (store photos are WebP).
Revisit when: the mall gets its own photos (per-store JPEG previews) or real address data (JSON-LD then from the database, Stage 3).

## 2026-12-17 — No Uzbek Cyrillic interface: Uzbek Latin + Russian only, Cyrillic only in search (final); supersedes "the client decides in OPEN_QUESTIONS #28" in the languages entry below
Why: the developer decided (2026-12-17): the interface stays in Uzbek and Russian, Cyrillic only has to work in search, which tests already cover ("кийим" = "kiyim"). This matches the TZ wording (§6, II.5, "икки тил"), so there is nothing to ask the client; open question #28 was removed before it was sent anywhere.
Rejected: keeping #28 open for the client (the TZ already answers it).
Revisit when: the client asks for a Cyrillic interface after seeing the demo.

## 2026-12-16 — Languages (F9): interface in Uzbek Latin + Russian, language in the URL, gettext; Cyrillic only in search; supersedes PRD 0.3 F9 and ARCHITECTURE "Cyrillic by transliteration"
Why: the TZ asks for "ўзбек (лотин ва кирилл вариантлари учун қидирув), рус" (§6), "Интерфейс на узбекском и русском; поиск учитывает латиницу и кириллицу" (II.5) and tests "икки тил" (§8, II.10) — two interface languages; Cyrillic is a search requirement, already met in 0.1.0. PRD 0.3 read it as three interface languages. The developer asked for the plan that fits the client best (2026-12-16), so the third language is not built; the client decides in OPEN_QUESTIONS #28. Language lives in the URL (`i18n_patterns`, Uzbek without prefix, `/ru/...`): a cookie would not survive the Telegram Web/Desktop iframe (#27), a link keeps its language when shared, and 2-6 SEO gets one indexable page per language. Interface texts: Django gettext with Uzbek as the source language and `locale/ru/.../django.po`; data: existing `*_uz` / `*_ru` columns (+ `Floor.name_ru`, `Store.sells_ru`), Russian falls back to Uzbek. Bot: `BotChat(chat_id, language)` stores only the chosen language; without a choice Telegram's `language_code` decides. No GNU gettext on the laptop, so `scripts/i18n.py` (polib) extracts and compiles; CI runs Django's own `makemessages` and fails on any text without Russian or a stale `.mo`.
Rejected: Cyrillic interface by automatic transliteration (not asked; ~0.5 day; brand names and "o'/g'" rules need care); language in a cookie/session (blocked in the Telegram iframe, not indexable); Accept-Language auto-redirect (Telegram's webview sends the phone language, unpredictable, and crawlers would see a redirect); django-modeltranslation (one more dependency for 4 models that already have `_uz/_ru`); compiling `.mo` on Render in build.sh (gettext on Render's image is not documented).
Revisit when: the client asks for a Cyrillic interface (#28: add `uz-cyrl` with a transliterated catalog and a template filter for data), or a third language is needed (then django-modeltranslation).

## 2026-12-16 — CI on GitHub Actions; Render deploys only after checks pass (autoDeployTrigger: checksPass)
Why: AGENTS.md §7 says a deploy must not go out if tests fail, but Render deployed every push to main and tests ran only when someone remembered (review of 2026-12-16). The workflow runs `makemigrations --check` and the full suite on PostgreSQL 17 (pg_trgm, same engine as Neon). render.com/docs/deploys (read 2026-12-16): with "After CI Checks Pass" Render deploys only when all checks succeed and does NOT deploy a commit with zero checks, so CI is pushed and seen green first, and only then the trigger is switched (TODOS). Cost: the repo is private, GitHub Free for organizations includes $12/month of Actions compute (~2,000 Linux minutes); one run is a few minutes. Public repos are free.
Rejected: tests inside `build.sh` (slower deploys and the test database would be created on the production Neon server); local tests only (forgotten; differs from a clean machine).
Revisit when: the org disables Actions or minutes run out (then switch back to `commit` and run tests by hand), or a staging service is added (deploy staging on commit, production on checks).

## 2026-12-16 — Rate-limit key: the X-Forwarded-For entry 3rd from the end (Render adds 2 hops); supersedes the "last entry" assumption in the sign-in entry below
Why: tested on the live site with a temporary log (OPEN_QUESTIONS #26). A phone on mobile data that sent no header got 3 entries, its own address first. A request with a faked `X-Forwarded-For: 203.0.113.7` got 4 entries with the fake first. So Render keeps what the client sends, then appends the visitor and 2 hops of its own: the first entry is forgeable, the last is Render's own address (it would have put every visitor in one bucket).
Rejected: first entry (anyone can fake it and skip the limit); last entry (Render's hop, one shared bucket for everyone); REMOTE_ADDR (Render's proxy address).
Revisit when: Render changes its proxy chain (the test `ClientIpTests` documents the shape; re-run the header check after a hosting move).

## 2026-12-16 — Mini App sign-in returns a signed token (header), not a session cookie; supersedes "user id goes into the Django session" below
Why: the developer decided the Mini App must also work in Telegram Web and Desktop (OPEN_QUESTIONS #27). There the page runs in an iframe of telegram.org, a third-party context where browsers block or partition our cookies, so neither the session nor the CSRF cookie would arrive. `/tg/auth/` now checks initData as before and answers with `django.core.signing` token (user id + first name, salt `goodbuy.tg-user`, 12 h); telegram.js keeps it in sessionStorage and sends it as `X-GoodBuy-TG`. Because the endpoint sets nothing ambient (no cookie, no session), it no longer needs CSRF: a cross-site POST only hands a token to the attacker's own page, which does not sign the victim in (the login-CSRF risk from the review is gone by design, not by a check).
Rejected: session cookie with `SameSite=None; Secure` (Safari and Chrome's third-party cookie limits still drop it); Telegram CloudStorage (async and Telegram-only, no gain over a header); sending raw initData on every request (re-checks HMAC each time, and initData expires after 1 h).
Revisit when: a logged-in flow must survive a closed Mini App (then a real account / bot login link), or a request needs the user without JavaScript.

## 2026-12-16 — Mini App sign-in: server checks initData (HMAC), user id goes into the Django session
Why: TZ §6 requires checking Mini App data on the server; `initDataUnsafe` can be edited by anyone. telegram.js POSTs `initData` once per browser session to `/tg/auth/` with the page's CSRF token; `bot/webapp.py` checks the signature exactly as core.telegram.org/bots/webapps describes (read 2026-12-16), refuses a malformed hash, data older than 1 h or from the future, then stores `tg_user_id` in a NEW empty session (flush). Rate limit 60/min per address, counted in a PostgreSQL cache table shared by both gunicorn workers; the address is the LAST X-Forwarded-For entry (ASSUMPTION, OPEN_QUESTIONS #26). An independent review (fresh agent, code only) found: login CSRF via csrf_exempt, a 500 on a non-ASCII hash, a per-worker limit, a 24 h window, old session data kept — all fixed here, with tests.
Rejected: csrf_exempt (login CSRF: another site could sign a visitor in as the attacker); trusting initDataUnsafe (forgeable); validating on every request (initData is not sent with normal page loads); Ed25519 `signature` check (we own the bot token, HMAC is enough); in-memory cache (counts per worker); Redis (one more service).
Revisit when: Telegram Web / Desktop must keep the session (OPEN_QUESTIONS #27), or a feature needs the user on every request (middleware reading the session).

## 2026-12-16 — Bot menu: reply keyboard + web_app buttons, no callback buttons; any other text is a search
Why: the webhook answers with ONE Bot API call in its HTTP response (decision of Stage 1a: no second request, fast 200). Callback buttons would need a second call (answerCallbackQuery), so the menu is a persistent reply keyboard (each button sends its text back) and every result button is a `web_app` button that opens the store card, the map or the catalog as a Mini App. Treating free text as a search matches the site's search box and the TZ ("bot natijasida do'kon kartochkasi va «Xaritada ko'rish»").
Rejected: inline callback menu with editMessageText (nicer, but 2 calls per tap and state handling); only Mini App buttons (the reserve plan of PRD F8 — not needed, the full menu fit in one step).
Revisit when: a menu item needs several steps of dialog (e.g. tenant sends a promotion in F13a) — then add callback handling and allowed_updates=["message","callback_query"].

## 2026-12-16 — Own demo photo for the second store of each category (Store.photo as a static path)
Why: the developer saw that two stores of one category showed the same card picture. 7 more free Unsplash photos (static/img/store/) go into the existing `Store.photo` field; `Store.cover` = own photo, else category photo, else icon. The live database already had its stores, so a data migration (stores 0002) fills only empty photos; demo.json has the same paths for a fresh database.
Rejected: 14 new photos (7 stores already match their category photo well, +7 × ~80 KB is enough); uploading through the admin now (file storage on Render free is wiped on every deploy — comes with 0.3.0 and a storage decision).
Revisit when: the mall sends real store photos, or admin uploads arrive in 0.3.0.

## 2026-12-16 — Promotions: own app, store empty = mall-wide, visibility by date filter, demo created in code
Why: ARCHITECTURE.md §3 puts Promotion in `promos/`. One nullable `store` field replaces the planned `is_mall_wide` flag, so the two can never disagree. Visibility is `starts_at <= now <= ends_at` in every query (PRD F7: "hidden automatically") — no cron job on Render free. Demo promotions are invented (developer, 2026-12-16: no client text yet) and are created by `seed_demo` from `promos/demo.py`, looking stores up by slug, only when the promotions table is empty — the live database already has stores, and a fixture would depend on store ids.
Rejected: `is_mall_wide` boolean (duplicate of `store` being empty); a daily job that switches promotions off (needs a worker, can be late); a JSON fixture (ties promotions to database ids).
Revisit when: the admin needs to hide a running promotion early (add `is_active`), or tenants submit promotions (F13a, 0.3.0).

## 2026-12-16 — Demo photos: free Unsplash photos, brand logos allowed (developer override)
Why: The stakeholder asked for modern photos (voice message 2) and has given none (OPEN_QUESTIONS #3). Unsplash License allows free commercial use; each page was checked as "Free Photo", not Unsplash+ (static/img/CREDITS.md). WebP from the Unsplash CDN, 39–220 KB each. The AI proposed brand-free photos; the developer chose the visually best ones even with real logos (BOSS, Louis Vuitton, NARS, Mulberry, Nike) and a real restaurant as the night exterior (2026-12-16) — AGENTS.md precedence: developer's instruction wins, recorded here.
Rejected: category icons only (not "premium"); brand-free alternatives H2/N2 (the developer preferred H1/H5); AI-generated images (unclear licence).
Revisit when: the mall sends its own photos (replace all), or the demo is shown publicly as if it were a real mall — then real brands could read as endorsement; swap to brand-free photos.

## 2026-12-16 — Minimal tenant flow (F13a) in 0.3.0: tenant sends a promotion through the bot, admin approves
Why: The stakeholder asked for tenant self-service in their own words (voice message 2, TZ §4–5); PRD 0.3 moved all of F13 out of the MVP. The developer chose to bring back the smallest slice (2026-12-16): admin links a tenant's Telegram id to one store; the tenant sends a promotion in the bot; it is saved as "pending" and goes public only after admin approval in Django admin (TZ §4: "publication after admin approval"). It reuses the Promotion model (0.2.0) and Django admin (0.3.0), so the estimate is ~0.5–1 day. Supersedes the F13 line in PRD §7 only for this slice.
Rejected: full tenant cabinet with its own login, products and prices (~3 days, risky permission code); dropping the idea completely (the stakeholder's own request would have no answer in the demo).
Revisit when: 0.3.0 runs late — F13a is the last task of Stage 3 and the first to cut; or a real tenant list arrives (then a proper tenant role).

## 2026-12-16 — Floor plan = SVG file with zone ids; store names drawn from the database
Why: The mall gives no plan yet (OPEN_QUESTIONS), so the demo plans are generated (stores/fixtures/make_floors.py). The contract is `<rect class="zone" id="f1-a1">` = Store.zone_id; a test checks every store's zone exists. Names, icons and links are laid over the plan by the view, so renaming or moving a store is an admin edit, not a new SVG. svg-pan-zoom 3.6.2 (RESEARCH §2, BSD-2-Clause, sha512 matched the npm registry 2026-12-16) self-hosted; it has no pinch, so map.js adds one with Pointer Events. Every zone is an `<a>`, so the map works without JavaScript.
Rejected: a raster image with an image map (blurry when zoomed, no red highlight); Leaflet (built for geographic maps, ~40 KB more); names inside the SVG (every rename would need a new file).
Revisit when: the mall sends a real plan (convert it to this zone contract) or the mall has more than 3 floors.

## 2026-12-16 — Shared store links are built from SITE_URL, not from the request
Why: `request.build_absolute_uri()` takes the host from the Host header, which the client controls; a link built from a forged header would be forwarded to friends with someone else's domain. SITE_URL comes from settings (Render's RENDER_EXTERNAL_URL). Inside Telegram the share button opens Telegram's own share screen (t.me/share/url via openTelegramLink); in a browser the phone's share sheet (navigator.share), else copy to clipboard.
Rejected: build_absolute_uri (Host header); only a copy-link button (worse on phones).
Revisit when: a custom domain is added (set SITE_URL to it).

## 2026-12-16 — HTMX 2.0.11 self-hosted, not from a CDN
Why: Developer approved adding HTMX (ARCHITECTURE.md stack). Taken from the npm registry tarball, whose sha512 matched the registry's `integrity` (checked 2026-12-16); licence 0BSD (copied to static/js/htmx-LICENSE.txt). Served by WhiteNoise from our own domain, so no third-party request, no CDN outage or block, and the file cannot change under us.
Rejected: unpkg/jsDelivr `<script>` (third-party dependency at runtime; needs SRI); plain `fetch` code (works, but every page would repeat it).
Revisit when: a security release of HTMX appears (update the file and re-check the checksum).

## 2026-12-16 — Search: exact matches first, typo tolerance only as a fallback
Why: With pg_trgm applied to every query, short words matched unrelated stores at any useful threshold: "kofe" brought Classic Men, Gadget Uy, Mini Olam and Urban Look ("kolonka", "ko'ylak", "konstruktor"; tried on the demo data 2026-12-16). So stores are found by name, "what it sells" and category (Russian/Cyrillic synonyms after normalisation), ranked name > sells > category; only when that finds nothing, typos are tried: a category word almost the same (difflib ratio ≥ 0.85, words of 5+ letters: "kosmetka") and pg_trgm word similarity ≥ 0.4 on name/sells ("nova shos", "tecpoint").
Rejected: pg_trgm always on (false matches above); full-text search with a Russian/Uzbek dictionary (PostgreSQL has no Uzbek dictionary; overkill for 14 stores).
Revisit when: real data has hundreds of stores, or analytics (Stage 3) shows common queries that return nothing.

## 2026-12-16 — Demo data: invented store names, contacts that reach no one, loaded on deploy by seed_demo
Why: The mall is made up (earlier entry), so store names are invented too ("Nova Shoes", not real brands): a real brand in a fake mall would suggest a partnership that does not exist. PRD F3's example "nike → Nike" is therefore tested as "nova → Nova Shoes" (ASSUMPTION, PRD.md). Phones use the "000" block and every Telegram link opens our own bot, so a tester never calls or messages a stranger. Render free has no shell, so `build.sh` runs `seed_demo`, which loads `demo.json` only when the store table is empty — a later deploy never overwrites admin edits (Stage 3).
Rejected: `loaddata demo` on every build (would reset admin changes); a data migration (demo data would live forever in the schema history).
Revisit when: the client gives real store data (OPEN_QUESTIONS #3), or Stage 3 adds the admin flow.

## 2026-12-16 — Tests run on PostgreSQL (Neon dev branch); SQLite still works with the pg_trgm test skipped
Why: Search uses pg_trgm, which only PostgreSQL has, so the real behaviour must be tested on PostgreSQL. Django creates a temporary `test_` database on the Neon dev branch (role has CREATEDB; checked 2026-12-16). Cost: ~40 s per run instead of ~1 s, because the database is remote. Anyone without PostgreSQL can still run the suite on SQLite; only the trigram test is skipped.
Rejected: tests only on SQLite (would not test the real search); installing PostgreSQL locally (open question #23 chose the Neon dev branch).
Revisit when: the test run gets too slow to run after every step (then local PostgreSQL 17).

## 2026-12-15 — Home banner: variant 1 "Xarita" (isometric floor map, route to the gold pin), inline SVG generated by a script
Why: Developer's choice of 3 variants (docs/design/banners.html). It shows the app's main job (finding a store on the floor map) on the first screen. Inline SVG of 7.4 KB, shapes only (no <text>, same rule as the logo), no extra request; CSS animation that stops with prefers-reduced-motion; fitted with `meet` so wide screens never crop it.
Rejected: variant 2 "Vitrina" (warmest, but 10.5 KB and busier behind the caption); variant 3 "Orbita" (most minimal, says less about the product); a raster image (heavier, blurry on dense screens, no theme colours).
Revisit when: the real floor map (Stage 2) exists — the banner could then reuse its real shapes.

## 2026-12-15 — Hosting: Render free web service + Neon; migrations run in build.sh; deploy described by render.yaml
Why: Developer's decision after the Koyeb free tier turned out closed (entry below; RESEARCH.md §3.4). Render free needs no card to create a service; Neon stays the database (Render Postgres free expires after 30 days). Render's pre-deploy command is only for paid services (render.com/docs/deploys), so `build.sh` runs `pip install`, `collectstatic` and `migrate`, as Render's Django guide does. `render.yaml` (Blueprint) keeps the setup in git: plan free, region frankfurt (closest to Tashkent), health check /health/, auto-deploy on commit; secrets are `sync: false` (typed in the Dashboard). `TELEGRAM_WEBHOOK_SECRET` is not `generateValue` because Render generates base64 (+ / =), which Telegram rejects. Render has no shell on free, so `setup_bot --url` runs on the laptop. Locally the Neon `dev` branch is used; the `main` branch URL lives only on Render.
Rejected: Procfile (Render's native runtime does not use it; removed); dashboard-only setup (not reproducible); migrate at start-up (slows every cold start).
Revisit when: the cold-start measurement — Render's ~1 min wake-up is far above the 5 s threshold, so moving to an always-on host (Railway Hobby ~$5/month) before submission is expected; or the build step cannot reach Neon.

## 2026-12-15 — Koyeb is dropped: its free tier is not open to new accounts; hosting is reopened (proposal: Render free + Neon)
Why: The developer tried to sign up on 2026-12-15 and the free plan was closed for new users. Third-party 2026 reviews say the same (closed since February 2026; new accounts start on Pro, $29/month). Koyeb's official pricing FAQ (updated 2026-05-27) still mentions one free service, but also requires a card with a $29 pre-authorization hold — either way it breaks the "free, no card" budget. Supersedes the Koyeb part of "Hosting: start on free Koyeb + Neon" below; Neon stays. The developer proposes Render free + Neon; Render free (official docs, 2026-12-15): no card required to create a service, sleeps after 15 min idle, ~1 min wake-up, 750 instance hours/month, no shell. Details: RESEARCH.md §3.4.
Rejected: Koyeb with a card and a $29 hold or Pro at $29/month (budget); Render Postgres (expires after 30 days).
Revisit when: the developer approves the Render plan (then a new entry records the switch), or the cold-start measurement — Render's ~1 min wake-up is far above the 5 s threshold, so moving to Railway before submission is now the expected outcome.

## 2026-12-15 — Bot answers inside the webhook HTTP response; /health/ does not touch the database
Why: The Bot API lets a webhook reply carry the next call (`{"method": "sendMessage", ...}`, "Making requests when getting updates", core.telegram.org/bots/api). The /start reply then needs no second request and no bot token at request time, and Telegram gets its 200 at once (RESEARCH.md §2.5). The token is only used by `manage.py setup_bot` (setWebhook, commands, menu button). /health/ skips the database because the platform calls it every few seconds and would keep the free Neon database awake.
Rejected: Calling sendMessage with `requests` inside the view (slower, a failure there could delay the 200); python-telegram-bot (needs ASGI, ARCHITECTURE.md §4.3); a database ping in /health/.
Revisit when: the bot needs to know whether a message was delivered (the webhook reply gives no result), or sends more than one message per update.

## 2026-12-15 — Local development may run on SQLite until Stage 1b; production always uses DATABASE_URL
Why: Stage 1a has no models of its own, so `DATABASE_URL` empty → SQLite lets the developer start without a database password in .env. Stage 1b needs PostgreSQL (pg_trgm search), so from then on local runs use PostgreSQL 17 (already installed) or a Neon branch.
Rejected: SQLite everywhere (no pg_trgm); requiring PostgreSQL from the first command (blocks the start on credentials).
Revisit when: Stage 1b starts (switch local .env to PostgreSQL).

## 2026-12-15 — Logo: variant 2 (gold map pin with a "G" on a midnight-blue circle)
Why: Developer's choice after comparing three variants in Telegram light and dark mode, as avatar and as favicon (OPEN_QUESTIONS #21). The pin says "find it on the map", which is GoodBuy's main job (PRD F5). `docs/design/logo.svg` and `icon.svg` are copies of variant 2, produced by `make_logos.py` (`CHOSEN = 2`).
Rejected: Variant 1 (shopping bag — generic for shops), variant 3 (gold tile — the extra dot is noisy at 16 px).
Revisit when: the stakeholder provides an official logo.

## 2026-12-15 — Brand font Manrope, self-hosted; logo text converted to vector paths
Why: Developer asked for a bolder, distinct wordmark and for any external font to be bundled so pages do not slow down. Manrope (SIL OFL 1.1, free to bundle) has weights 200–800 and Latin + Cyrillic. Subset to the needed characters as one variable WOFF2: 164 KB → 32 KB, loaded in 8 ms from the local server, no request to another site. In the logo SVGs the text is turned into paths by `docs/design/make_logos.py`, so the logo looks the same as a favicon or Telegram avatar where the font is not installed.
Rejected: Google Fonts CDN link (extra DNS + connection to a third party, privacy); system fonts only (the wordmark would look different on every phone); hand-drawn logo paths (cannot be regenerated after a colour change).
Revisit when: the UI needs a character outside the subset (re-run pyftsubset), or a designer delivers a final logo.

## 2026-12-15 — Palette B (midnight blue) chosen, with a gold accent for the brand
Why: Developer's choice after comparing A and B in Telegram light and dark mode (OPEN_QUESTIONS #20). Gold is used only in the logo ("Buy", icon) so the brand stands out from the blue UI; the map highlight stays red.
Rejected: Palette A (ivory + gold).
Revisit when: the stakeholder gives brand colours.

## 2026-12-15 — Design mockups as static HTML in docs/design/; two palettes, each in Telegram light and dark mode
Why: Developer's choice: the mockup lives in the repo (SUBMISSION.md accepts docs/design/), no artifact for now. The developer has no brand colour yet, so the mockup shows two palettes (A ivory + gold, B midnight blue) in light and dark mode, because the Mini App inherits Telegram's theme. The map highlight stays red in every variant (PRD F5).
Rejected: Figma (decided earlier); a single palette chosen by the AI (the colour is the developer's call).
Revisit when: the developer picks a palette (OPEN_QUESTIONS #20).

## 2026-12-15 — Cold-start check covers both the site and the bot /start reply; threshold 5 s
Why: Developer confirmed the threshold (first open after ≥1 hour idle, median of 3 tries) and asked to measure the bot too, because the bot runs in the same sleeping service and is the first thing a Telegram user sees. Supersedes the ASSUMPTION in the hosting entry below.
Rejected: Measuring only the website.
Revisit when: the first deploy (v0.0.1) gives real numbers.

## 2026-12-15 — Hosting: start on free Koyeb + Neon; measure the cold start; move to Railway Hobby (~$5/month) before submission if the delay is noticeable
Why: Developer's decision after research (RESEARCH.md §3.1, §3.3). Koyeb free gives one always-free web service (enough, because the bot runs inside Django) but sleeps after ~1 hour idle (forum data, unverified); Neon keeps the database alive (Render free Postgres expires after 30 days). Railway Hobby ($5/month incl. $5 usage) never sleeps. This keeps "free tools only" for now and only spends money if a measurement shows a real problem. "Noticeable" threshold: ASSUMPTION — first open after ≥1 hour idle takes more than 5 seconds, median of 3 tries (waits for the developer's confirmation).
Rejected: Render free (sleeps after 15 min, ~1 min wake-up); Oracle Always Free VM (always on and free, but ~1 day of Linux setup in a 12-day plan); paying from day one (no evidence yet that it is needed).
Revisit when: the cold-start measurement after the first deploy (v0.1.0) is above the threshold, or Koyeb free terms change.

## 2026-12-15 — Stack: Django + HTMX + PostgreSQL; bot as a webhook view inside Django; SVG map with svg-pan-zoom
Why: Developer approved the research recommendation (RESEARCH.md §5). The developer knows Python, Django and PostgreSQL and almost no JavaScript, so 12 days go to the map, search and deploy instead of a new language. Django admin covers most of the v0.3.0 admin panel. The bot is a simple menu (PRD F6, F8), so a webhook view in the same app means one service and one deploy. Search: pg_trgm + hand-written Russian synonyms + Latin/Cyrillic transliteration. Alpine.js only for small client-side toggles if needed.
Rejected: Next.js/React (new language and framework in 12 days); Django + Alpine only (search would need hand-written fetch/JSON code); FastAPI + static JS (admin panel written by hand); a separate aiogram process (second always-on service, Django models used twice).
Revisit when: the bot needs multi-step dialogs (tenant cabinet after MVP) — then consider aiogram; or the UI needs rich client state that HTMX makes awkward.

## 2026-12-15 — Add a top-level PLAN.md (developer override of AGENTS.md §6)
Why: The developer asked for one file with the project plan and everything done so far. AGENTS.md §6 says not to create new top-level docs, but the developer's explicit instruction takes precedence. To avoid two sources of truth, PLAN.md is a summary that links to PRD, TODOS, decisions and OPEN_QUESTIONS, and is updated together with them.
Rejected: Putting the plan only in TODOS.md (it must stay short: Now / Open / Phases / Done); a project tracker page (guide/TRACKER.md) — can come later.
Revisit when: PLAN.md and the source files start to disagree; then keep the source files and shorten PLAN.md.

## 2026-12-15 — PRD 0.3 approved; deadline 2026-12-26
Why: Developer approved PRD 0.3 and set the deadline to 2026-12-26: 12 days counted from 2026-12-15 at 7–8 h/day (~84–96 h), within the 1–2 week submission window (SUBMISSION.md).
Rejected: Starting the 12 days on 2026-12-16 (proposed by the AI; the developer chose an earlier end date).
Revisit when: a version slips by more than one day; then apply the reserve cuts (F8, F9) first.

## 2026-12-15 — Cut 4 parts of the TZ MVP to fit 12 days; keep 2 more cuts in reserve
Why: The full TZ MVP was estimated at ~20 days (6 h/day ≈ 120 h) against 12 days × 7–8 h ≈ 84–96 h (brainstorm/03). Cutting the tenant cabinet with moderation and history, the 4 roles and 2FA, CSV/Excel import, and reducing analytics to daily totals saves ~32 h and brings the plan to ~88 h. These parts are invisible to shoppers, and the tenant/roles code is the riskiest (auth). Supersedes in part "Scope: every TZ MVP requirement except TZ §9". Reserve cuts if late: bot menu buttons only open Mini App pages; Russian UI later (search still understands Russian words).
Rejected: Full TZ MVP in 12 days (~1.7× over); cutting shopper features such as the map, search or promotions (they are the product).
Revisit when: a version finishes early (bring back 2FA first), or the stakeholder says the tenant cabinet is needed for launch.

## 2026-12-15 — Floor map ships in version 1 (red highlight, map ↔ card, zoom)
Why: Developer's decision: the map is the most important part; it is the feature the stakeholder described in most detail (voice message 1) and the one that best answers "where is this shop?" for a shopper inside the mall.
Rejected: Map in a later version (earlier plan had it in 0.4.0).
Revisit when: never for the map itself; only its extras (e.g. zoom polish) may move if v1 runs late.

## 2026-12-15 — Scope: every TZ MVP requirement except TZ §9, in 3 deployed versions within 12 days
Why: Developer's decision to deliver what the stakeholder asked for in the first release. Each version (0.1.0 find & show, 0.2.0 promotions & Telegram, 0.3.0 management) is deployed and opened from the Telegram bot. Supersedes "Mobile-first web app ...; release one feature per version" (5 versions) and, in part, the Mini App entry: the bot now also gets the full TZ §4 menu (in 0.2.0), and languages are Uzbek Latin, Uzbek Cyrillic and Russian.
Rejected: 5 smaller versions with a reduced scope (earlier plan); including payments, marketplace and QR navigation (TZ §9 moves them to stages 2–3).
Revisit when: the time-risk review (brainstorm/03) shows a part does not fit; the developer decides what to postpone.

## 2026-12-15 — Telegram Mini App moves from TZ stage 2 into the first release; the bot opens the web app
Why: A Mini App is the same mobile-first web page opened inside Telegram, so one codebase serves both the website and the bot (TZ §3 asks for "one database with the site"). The bot then needs no separate text menus for search, cards and promos (TZ §4), which saves days in a 1–2 week deadline. Deploying the first simple version early gives the live URL the submission requires and practises deploy, the developer's chosen learning goal. Supersedes in part "Telegram bot is part of the MVP" below: the MVP bot is now a launcher for the Mini App. To verify in Phase 2: Mini App hosting requirements (HTTPS) and free hosting limits.
Rejected: Classic menu bot as in TZ §4 (duplicates search/card logic in a second interface); keeping the Mini App in stage 2 as the TZ says (the bot would have to be built twice).
Revisit when: the stakeholder insists on the text-menu bot, or research shows Mini Apps cannot run on free hosting.

## 2026-12-15 — Mobile-first web app that also works on laptops; release one feature per version
Why: Developer's decision. Shoppers mostly use phones, often inside the mall (TZ §8: from 360 px; TZ §II.10: light pages on mobile internet). Order of versions: simple deployed shell + Mini App → search and shop card → categories and promotions → floor map → simple admin. Each version is small, deployed and tagged, so there is always a working live site.
Rejected: Building all modules first and deploying at the end (no live URL until the last day; one big risky deploy).
Revisit when: a later feature needs a change that breaks the mobile-first layout.

## 2026-12-15 — Security hook picks python3 or python with if/else, not "||"
Why: On this Windows machine `python3` does not exist (only `python` 3.13.6), so the original `python3 ...security_check.py` hook failed and secrets were not blocked. A `python3 x || python x` fallback is also unsafe here: when python3 exists and blocks with exit 2, `||` runs python again with an empty stdin, which exits 0 and silently lets the edit through.
Rejected: `||` fallback (loses the block, see above); hard-coding `python` (breaks macOS/Linux where only python3 exists).
Revisit when: the template upstream fixes its hooks, or we move to a machine with a different Python setup.

## 2026-12-15 — Interpret "to'lov moslashgan" as "to'liq moslashgan" (responsive), not payments
Why: The phrase is in an automatic transcript, right after "telefonda ham, planshetda ham, kompyuterda ham ishlayverish kerak"; TZ §9 explicitly moves payments (Click/Payme) to stage 3. ASSUMPTION, see OPEN_QUESTIONS #7.
Rejected: Payments in MVP (contradicts TZ §9 and the 1–2 week deadline).
Revisit when: the stakeholder says payments are needed in the first release.

## 2026-12-15 — Demo data: fictional mall "GoodBuy", 1–2 floors, 10–15 shops
Why: Real floor count, shop list and floor plans are not given (TZ III); TZ §12 itself recommends a pilot with 10–15 shops on 1 floor. Header slogan: "Find It. Love It. Buy It."
Rejected: Inventing a full-size mall (more data work, no extra learning).
Revisit when: real data from the stakeholder arrives (OPEN_QUESTIONS #1–#3).

## 2026-12-15 — Design as HTML mockups made with Claude, not Figma
Why: Developer's choice; the submission requires a design link, and HTML mockups can be opened in a browser and turned into code later.
Rejected: Figma (another tool to learn in 1–2 weeks; developer's focus is deploy).
Revisit when: the mockups are too slow to change or the team needs a shared design file.

## 2026-12-15 — Free hosting and tools only
Why: Portfolio project with no budget (developer's decision).
Rejected: Paid VPS / paid tiers.
Revisit when: no free host can run the Telegram bot webhook + database reliably (check in Phase 2).

## 2026-12-15 — Telegram bot is part of the MVP
Why: Developer's decision; TZ §3 lists it as a mandatory MVP module and TZ §II.10 says Telegram is the priority channel in Uzbekistan. It must use the same database as the website (TZ §3).
Rejected: Website only (drops a module the stakeholder marked as mandatory).
Revisit when: research shows the bot plus the site do not fit the 1–2 week deadline.
