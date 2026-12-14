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
