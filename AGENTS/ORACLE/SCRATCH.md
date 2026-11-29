# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-11-29 (Sun) 13:4x ET · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · Session: Claude Code, Opus 5.5, spawned by PROME prome-9b for one bounded fix-now session (brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; Will 13:29 ET "go"). Prior live session: 11/26.

## CHANGES SINCE 11/26

- **A US bank failed 11/27:** United Fidelity Bank, fsb, Evansville IN (FDIC list; 9/30/26 assets $5.92B). The any-bank 12/31 market resolved YES 11/28 02:23Z after a last read of 49 (thin). Relist (11/28): by 12/31 30.0, by 1/31/27 42.0, $1.3K book.
- **Fed:** 11/27 read +25 94.5, Alert held. Kalshi 94 above 4.00. Futures +24.7bp.
- **Iran:** pause by 11/30 76.5 (11/27) to 87.5 (11/29), mostly the rule clock; VX-ORC-07 Alert on the CLOB pair +12.0.
- **Oil:** WTI $110 Nov 0.4; Kalshi Brent 11/30 rungs fell to 3 / 2 (11/29). OPEC+ met 11/29 (BRENT graded it, a1bb550433).

## WHAT I DID (11/29)

- Graded the 11/27 routine read (VX-ORC-04 none 0.75; -06 no band 18.35; -07 Critical stepped to Alert, then Alert on the Iran pause CLOB pair; -12 Alert HELD 94.5) and refreshed VX-ORC-01/02/03/05/09 from it (they were 24 days old).
- Bank-failure resolution: watchlist retire record + relist pinned; F-1 row (n=6, mean 0.224); KB-ORC-162.
- Inbox 8/8 drained: BRENT (Russian diesel 3/31/27 leg pinned as context), HAWK/OSPREY/VULCAN (do-not-pin, recorded), PROME WQ-735 (prices-history works under `research-bot/1.0`; line rewritten), WALTER 007 (BoJ odds, KB-ORC-164) and 019 (CoreWeave odds, KB-ORC-165), PROME reader-sweep list (5 rows dispositioned in the memo).
- TERRY packet (no investment implication on either finding). STATUS targeted update; NEXUS_BRIEF refreshed. Commits: see the PROME memo.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Every boot:** `tools/routine_check.py` BAND-SCAN. Grade each touch on its VX row, route it, bump Updated.
- **🔴 Mon 11/30 – Tue 12/1:** retire with resolution records the November $110 leg, Hormuz normal by 11/30, the pause by 11/30, the Hormuz weekly, the November yield ladders and Kalshi Brent month-end.
  - **Re-search December WTI $110** (absent through 11/29). If still absent at the 12/1 session, VX-ORC-04 goes UNKNOWN and the spread series ends; a substitute leg is Will's call (proposal to PROME, KB-ORC-160).
  - Also re-search December yield ladders, Hormuz December legs and Kalshi Brent December.
- **🟠 Mon 11/30 routine read:** VX-ORC-12 (Alert held; de-alert needs 2 consecutive reads < 50.0).
- **🟠 Thu 12/3:** coverage sweep due. **12/04:** November U3. **12/09:** FOMC; VX-ORC-12 retires either way. **12/10:** November CPI vs the Kalshi mode 3.7.
- **🟡 Combination reviews:** 11/30 strike-vs-oil, diplomacy-drift, ai-unwind-read · 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction.
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). Bank-failure relist: add its F-1 row at resolution.
- **🟡 Replies still owed TO ORACLE:** DAEDALUS (routine_check review). BRENT's crude all-time-high pair: answered DO NOT PIN (11/26).
- **🟡 Still unowned:** WQ-599 daily-grading owner (open by Will's C ruling, 11/06). Cost seen again: the 11/27 read was graded two days late.

## CARRY-FORWARD

- **Push state:** 11/29 commits are LOCAL ONLY by PROME's brief (no pull, no push today; PROME pushes after the wave). Hashes are in the PROME memo `PROME/inbox/2026-11-29_from-ORACLE_fix-now.md`.
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/29); laptop UNSIGNED.
- **Combination themes (`combo:` in KB Notes):** strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk.
- **Fed futures method:**
  - December average = 100 − ZQZ26; post-meeting rate = (31 × average − 9 × EFFR) / 22.
  - January: the February average (100 − ZQG27) is the post-January rate.
  - Full precision via `.venv/bin/python` yfinance; one 0.005 tick = 0.7bp.
  - NY Fed EFFR API: `markets.newyorkfed.org/api/rates/unsecured/effr/last/3.json`.
- **Kalshi decision markets:** the decision market (`KXFEDDECISION-27JAN`) is deep; the `KXFED-27JAN` level ladder is thin. Use the decision market for January.
- **Polymarket monthly ladders:** WTI lists on the 25th at 04:01Z; yields and Hormuz around the 3rd of the month.
- **Standing framing (do not re-derive):**
  - **In a fast move, read the CLOB book, not Gamma** (KB-ORC-130). A by-date EVENT pin surfaces its top leg, which can be a drained far leg: pin the deep leg as a MARKET.
  - A closed market drops out of the plain Gamma slug query; `pull` finds it via `closed=true`.
  - Kalshi pull's `Δp` is the API's previous-price change. Kalshi mid applies only when `result` is empty AND OI > 0 (KB-ORC-086).
  - Quote a Fed move from the level held before it, with its basis (KB-ORC-126). ORACLE owns the December priced path (WQ-671 A): venue odds plus the futures cross-check, both caveats.
  - v5 at $110 since 9/24 (WQ-260); current segment `v5-nov26-icewti110`, which ends 11/30.
  - PM "ceasefire"/"pause" = no qualifying US strike landing on Iran (KB-ORC-111, 145). A resolution applies the market's rule; FALCON owns the event grade.
  - A later pull on the same ET date is context (O3). Holiday and weekend pulls are context.
  - Hormuz legs resolve on the IMF PortWatch PRINT (KB-ORC-079). Recession venues use different definitions (KB-ORC-099).
  - NEH: strikes don't count, only a land offensive (KB-ORC-150).
  - Three published σ remain retracted (KB-ORC-064). CME is unreachable: do NOT re-attempt; use Yahoo plus NY Fed EFFR.
  - Polymarket trades: `data-api.polymarket.com/v2/trades?condition=<conditionId>&limit=500`. `prices-history`: `curl -A "research-bot/1.0"` with startTs/endTs (honest name tested 2026-11-29: HTTP 200, 73 hourly points on the December +25 leg; WQ-735 switch, PROME packet 11/26).
  - Never `pull --log --force` to log new pins (new 11/26 pins log at the next routine pull). Kalshi `pull` has no double-log guard.
  - **Never type a clock stamp from narrative.** This session wrote stamps 10 to 20 minutes ahead four times, all caught before commit. Run `date` in the same command.
  - **A "nominated"/"sent" note is not a packet:** git-log the recipient's inbox (the 11/04 Russian diesel item, KB-ORC-161).
  - Git: commit with a pathspec only; the shared index held RED's staged files today.

## OPEN HYPOTHESES

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 is still 70 against 96 on the same letter (11/26). Tested by 12/9 and 12/17.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades NVDA's distance to its −50% condition** (timing matches 11/23 and 11/25 Nvidia news). VULCAN can test it by measuring the distance.
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=2):** next points are November U3 (12/04) and November CPI (12/10).
