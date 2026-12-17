# Lessons

One line per mistake that was corrected or gotcha that was found, plus the rule
that prevents it next time. Newest first.

<!--
- YYYY-MM-DD — <what happened> → Rule: <what we do from now on>
  e.g. 2026-12-20 — Deploy failed because .env was missing on the server → Rule: every new env var goes into .env.example in the same commit.
-->

- 2026-12-17 — The map from a store card zoomed 2x on the store; tests checked the red mark (`data-target`), but on a phone the entrance and other shops were off screen and the developer could not see how to get there. Rule: for every screen, check the user's whole path on a 360 px phone ("I came from the card — can I find my way?"), not only that the element is present.

- 2026-12-16 — With LANGUAGE_CODE="uz", Django printed `{{ 20.0 }}` as `20,0` inside SVG attributes; the browser dropped every label (tests passed, the console showed it). Rule: numbers that go into SVG/JS/CSS are formatted in Python (`f"{v:g}"`) or with `|unlocalize`, and a test checks there is no `\d,\d` in them.

- 2026-12-15 — The hero with `aspect-ratio` + `max-height` shrank in width on a 560px screen: when the height hits its limit the browser derives the width back from the ratio → Rule: an element that has `aspect-ratio` and `max-height` also gets `width: 100%`.
- 2026-12-15 — `setup_bot` hit a network timeout and the `requests` traceback printed the Bot API URL, which contains the bot token → Rule: every call whose URL holds a secret catches `requests.RequestException` and re-raises a clean error `from None`; a test checks the token is absent. A secret that was printed anywhere is rotated.
- 2026-12-15 — `setup_bot` crashed after its Telegram calls had succeeded: the Windows console (cp1251) cannot print an emoji → Rule: management command output stays ASCII; emoji only in text sent to Telegram or the browser.
- 2026-12-15 — RESEARCH.md recommended Koyeb's free tier from its pricing FAQ and third-party pages; at sign-up the free plan was closed for new users → Rule: before choosing a hosting/SaaS free tier, open its sign-up page (or ask the developer to) and record the date; a pricing FAQ is not proof that new accounts get the plan.
- 2026-12-15 — Tests failed with "Missing staticfiles manifest entry": Django runs tests with DEBUG=False, and WhiteNoise's manifest storage needs collectstatic → Rule: tests use the plain StaticFilesStorage (settings.TESTING); production keeps the manifest storage.
- 2026-12-15 — The browser pane opened mockup.html as a snapshot without a base URL, so the bundled font failed to load and looked like a bug → Rule: check pages with local files (fonts, images) through a local HTTP server, not file://.
- 2026-12-15 — RESEARCH.md v1 said no Tashkent mall site has an interactive map; tcmall.uz/ru/scheme has one, but it is rendered by JavaScript, so search snippets and plain HTML fetches missed it → Rule: check claims about competitors' features in a real browser before writing them as facts.
- 2026-12-15 — ai-log/raw saved "TZ §9" as "TZ В§9": log_prompt.py reads stdin in the Windows code page, so non-ASCII text (§, Cyrillic) gets garbled → Rule: hook scripts must read stdin as UTF-8 (fixed in all 3 hook scripts; old garbled raw lines stay as they are, raw logs are never edited by hand).
- 2026-12-15 — security_check hook silently failed on Windows because `python3` is not installed (only `python`) → Rule: every hook command must work with both `python3` and `python`; for blocking hooks use `if/else`, never `||` (a second run gets empty stdin and exits 0).
- 2026-12-16 — A Render deploy failed with "internal system error" (platform side, not our code) → Rule: read the error line first; for a platform error, run the tests locally to rule out our code, then redeploy the same commit instead of changing code.
- 2026-12-16 — Stock photos chosen from small thumbnails had real brand logos (BOSS, Louis Vuitton, NARS) and one "mall" photo was a real restaurant → Rule: check every stock photo at the size it will be shown before choosing it; reject visible brand names and real businesses in a demo of an invented mall.
- 2026-12-16 — On the live site the page took 12.9 s to paint, but 12.8 s of that was waiting for the server; the page itself painted 60 ms after the HTML arrived → Rule: split a slow page into server time (TTFB) and front-end time before optimising; on Render free tier the server time dominates.
- 2026-12-16 — The dev server crashed when the network dropped (Neon host could not be resolved) and kept answering nothing after the network came back → Rule: after a network drop, check `preview_logs`; touching a .py file makes the autoreloader start the server again.
- 2026-12-16 — I wrote "7-yangacha" (suffix on a shortened month); the developer pointed out this is wrong Uzbek → Rule: a suffix goes only on the full month name ("7-yanvargacha"); short names ("7-yan") only stand alone, e.g. in a date range.
- 2026-12-16 — I made the Mini App sign-in endpoint csrf_exempt ("no CSRF inside Telegram"); an independent review showed it allowed login CSRF, because the page is ours and has a token → Rule: never csrf_exempt a view that changes the session; exempt only machine-to-machine endpoints with their own secret (like the bot webhook).
- 2026-12-16 — A session cookie was planned for a page that Telegram Web/Desktop show in a third-party iframe, where browsers block cookies. Rule: before relying on a cookie, check where the page runs; inside someone else's iframe, pass a signed token in a header instead.
- 2026-12-16 — Assumed the last X-Forwarded-For entry is the visitor; on Render it is the proxy's own hop (the visitor is 3rd from the end), and the first entry is forgeable. Rule: check proxy headers on the real host with a faked header before trusting any position.
- 2026-12-16 — Render deployed every push while tests ran only when someone remembered; AGENTS.md §7 ("deploy must not go out if tests fail") was not enforced for two releases → Rule: a release rule is enforced by the pipeline (CI check + Render `checksPass`), not by memory; when adding such a gate, push the check first and see it green, then switch the gate on.
- 2026-12-16 — PRD 0.3 promised three interface languages; the TZ asks for two (Uzbek, Russian) and Cyrillic only in search. The extra language was found only when the developer asked "does this match the client?" before Stage 2-5 → Rule: before starting a stage, quote the TZ lines it implements in the plan; a PRD sentence is an interpretation, the client's words are the source.
