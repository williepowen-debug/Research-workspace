# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-11-29 (Sun) 23:3x ET · **Box:** laptop `WilliePOwen`, Kalshi UNSIGNED (`status` rc=3; public reads worked) · Session: Claude Code, Opus 5.5, spawned by PROME prome-54 for one bounded Sunday-night session (brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md`; Will 22:37 ET). Prior sessions: 11/29 13:4x ET (desktop, fix-now), 11/26.

## CHANGES SINCE 11/29 13:4x ET

- **Context pull 2026-11-30T04:02Z** (23:02 ET Sunday; not a gate read): December +25 95.5 (liq $1.6M); Kalshi 5 / 92 / 3; futures +24.7bp. Iran pause by 11/30 88.5; WTI $110 Nov 0.2; spread +97.7. BoJ December +25 87.5 (PM) / 89 (Kalshi) after Ueda's Nagoya text (10:05 JST 11/30), thin flow. First shutdown read: by 12/12 25.5 (PM) / 25 (Kalshi, OI 359K).
- **December WTI $110 still not listed** at 04:1xZ 11/30. Hormuz end-December ladders DID list ("7-day average ship traffic ... on December 31", $9.9K vol; "Highest 7-day average ... by December 31", $11.2K vol): a different question from the November "avgpt end of month" event, not pinned yet.

## WHAT I DID (11/29 night)

- Inbox 3/3 drained (census 1 + 2 to 0 + 0): PROME grade check (DOCKET L1328 item 2) done: the VX-ORC-07 CLOB pair re-read and saved as `domain/sources/2026-11-30_clob-pause-by-1130_prices-history.tsv`; reproduces exactly; grade stands; KB-ORC-172; VX-ORC-07 restated. WALTER 010 (item 9, Mullin: Kalshi 43 from 49; KB-ORC-171) and 011 (Starlink correction, FALCON's; noted).
- Reads: KB-ORC-167 (Fed), 168 (Iran re-read against WALTER's 11/30 sweep; closes the 11/11 carry on PROME's NOW page), 169 (shutdown), 170 (BoJ, pre-press-conference).
- DAEDALUS band-scan review (arrived 23:10 ET, a fourth inbox item): findings 1-3 fixed in `tools/routine_check.py`, fixture test `tools/test_band_scan.py` ALL PASS.
- Packets: TERRY (shutdown and BoJ, tradeability read), SAM (BoJ odds), DAEDALUS (fix diff). STATUS targeted; NEXUS_BRIEF refreshed. Commits: see `PROME/inbox/2026-11-29_from-ORACLE_sunday-night.md`.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Every boot:** `tools/routine_check.py` BAND-SCAN. Grade each touch on its VX row, route it, bump Updated.
- **🔴 Mon 11/30 (after the 10:15 ET routine pull):** grade the 11/30 read on VX-ORC-12 (Alert held; de-alert needs 2 consecutive reads < 50.0) and VX-ORC-07 (save any CLOB pair that carries the band under `domain/sources/`, KB-ORC-172 practice). Read BoJ after Ueda's press conference (00:00 ET 11/30, not read tonight) from that pull.
- **🔴 Mon 11/30 – Tue 12/1:** retire with resolution records the November $110 leg, Hormuz normal by 11/30, the pause by 11/30 (run completes about 15:29 ET 12/1, INFERRED), the Hormuz weekly and any-day ladders, the November yield ladders (end 12/1) and Kalshi Brent month-end.
  - **Re-search December WTI $110** (absent through 11/30 04:1xZ). If still absent at the 12/1 session, VX-ORC-04 goes UNKNOWN and the spread series ends; a substitute leg is Will's call (proposal to PROME, KB-ORC-160).
  - Decide the Hormuz end-December pins (listed 11/30, thin); re-search December yield ladders and Kalshi Brent December.
- **🟠 Thu 12/3:** coverage sweep due. **12/04:** November U3 (Kalshi >4.1 39 / >4.2 11 at 11/30). **12/09:** FOMC; VX-ORC-12 retires either way. **12/10:** November CPI (Kalshi >3.6 72 / >3.7 22). **12/11–12/12:** funding lapse (KB-ORC-169; re-read in the week of 12/7).
- **🟡 Combination reviews:** 11/30 strike-vs-oil, diplomacy-drift, ai-unwind-read · 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction.
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). Bank-failure relist: add its F-1 row at resolution.
- **🟡 DAEDALUS routine_check review ANSWERED 11/29 23:10 ET; findings 1-3 fixed the same night** (MAINTENANCE 2026-11-29 night; IMPLEMENTED · TESTED, diff offered to DAEDALUS for a re-read). **Before 2027-01-01:** add the 2027 NYSE holidays to `NYSE_CLOSED` in `tools/routine_check.py`.
- **🟡 Still unowned:** WQ-599 daily-grading owner (open by Will's C ruling, 11/06).

## CARRY-FORWARD

- **Push state:** 11/29 night commits are LOCAL ONLY by PROME's brief (no pull, no push; PROME pushes after the wave). Hashes are in `PROME/inbox/2026-11-29_from-ORACLE_sunday-night.md`; the 13:4x ET set is in `PROME/inbox/processed/2026-11-29_from-ORACLE_fix-now.md`.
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
