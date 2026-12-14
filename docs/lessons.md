# Lessons

One line per mistake that was corrected or gotcha that was found, plus the rule
that prevents it next time. Newest first.

<!--
- YYYY-MM-DD — <what happened> → Rule: <what we do from now on>
  e.g. 2026-12-20 — Deploy failed because .env was missing on the server → Rule: every new env var goes into .env.example in the same commit.
-->

- 2026-12-15 — security_check hook silently failed on Windows because `python3` is not installed (only `python`) → Rule: every hook command must work with both `python3` and `python`; for blocking hooks use `if/else`, never `||` (a second run gets empty stdin and exits 0).
