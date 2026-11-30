# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-11-30 (Mon) 17:5x ET · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · Session `oracle-2026-11-30-51110cc6`: Claude Code, Opus 5.5, spawned by PROME prome-62 for one bounded evening session (Will 17:41 ET). Prior: 11/29 23:3x ET (laptop, Sunday-night).

## CHANGES SINCE 11/29 23:3x ET

- **11/30 gate read (routine 15:15Z, OK, 57 PM rows, 13 Kalshi).** The 13:15/16:15 ET slots exit silently by design (one read per ET day); they wrote no rows.
- **Evening context pull 22:46Z** (PM 57 rows, Kalshi 13; spread +97.8pp). Fed December unmoved (PM +25 96.55 gate / 95.05 evening; Kalshi decision H25 95; futures +26.8bp). BoJ December 96 / 95 (+15 in 48h, thin). Shutdown 25.5 / 26 unchanged. CoreWeave bankruptcy by end-2027 17.0, flat on the loan launch.
- **Iran pause markets broke intraday:** by 11/30 89.5 -> 58.0 (11:10 -> 12:30 ET) -> 79.5; by 12/31 94.5 -> 78.0 -> 88.5. VX-ORC-07 CRITICAL. Cause not established.

## WHAT I DID (11/30 evening)

- KB-ORC-173 (Fed), 174 (BoJ), 175 (shutdown), 176 (CoreWeave, first read), 177 (Iran pause break). VX-ORC-12 graded (Alert HELD as of 11/30); VX-ORC-07 graded Critical on direct CLOB reads (not on the boot scan line). CLOB evidence saved under `domain/sources/` (3 files).
- Packets: TERRY (Iran + BoJ, tradeability read), SAM (BoJ), HAWK / BRENT / FALCON (Iran pause). Memo `PROME/inbox/2026-11-30_from-ORACLE_evening-odds-read.md`.
- Inbox 2/2 consumed (DAEDALUS re-read, PROME independent read of the band scan). Repair NOT done tonight; scheduled below.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Tue 12/1 (PROME ACTION, packet 11/30):** repair `tools/routine_check.py` band scan: (1) print UNKNOWN where a market has no pair inside 48h (weekend, missed day); (2) read `Updated` stamps as UTC, not ET; (3) group by slug AND logged leg so event-pin leg switches do not print as moves; plus DAEDALUS residue: count CANNOT-EVALUATE lines separately from touches. Fixtures in `tools/test_band_scan.py`; send the diff for a re-read. Until fixed: a "0 touches" line across a gap = UNKNOWN.
- **🔴 Every boot:** band scan (read as above), grade touches on the VX row, route, bump Updated.
- **🔴 Tue 12/1:** Iran pause by 11/30: watch the resolution; re-read cause with HAWK/FALCON (KB-ORC-177). Re-check BoJ thin print through 12/3 (KB-ORC-174). Retire with resolution records the November $110 leg, Hormuz normal by 11/30, the November yield ladders (end 12/1), Hormuz weekly and any-day ladders, Kalshi Brent month-end. Re-search December WTI $110; absent at 12/1 => VX-ORC-04 UNKNOWN, substitute leg is Will's call (proposal to PROME, KB-ORC-160). Decide the Hormuz end-December pins; re-search December yield ladders and Kalshi Brent December.
- **🟠 Thu 12/3:** coverage sweep due. **12/04:** November U3 (Kalshi >4.1 38 / >4.2 11 at 11/30 22:46Z). **12/09:** FOMC; VX-ORC-12 retires either way. **12/10:** November CPI (Kalshi >3.6 66 / >3.7 20). **12/11–12/12:** funding lapse (KB-ORC-175; re-read in the week of 12/7).
- **🟡 Combination reviews:** 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction · 12/15 ai-unwind-read (CoreWeave contracts, KB-ORC-176). 11/30 strike-vs-oil, diplomacy-drift, ai-unwind-read reviews NOT run tonight (bounded brief): carry to 12/1.
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). Bank-failure relist: add its F-1 row at resolution. **Before 2027-01-01:** add 2027 NYSE holidays to `NYSE_CLOSED` in `tools/routine_check.py`.
- **🟡 Still unowned:** WQ-599 daily-grading owner (open by Will's C ruling, 11/06).

## CARRY-FORWARD

- **Push state:** 11/30 evening commits are LOCAL ONLY by PROME's brief (no pull, no push; PROME pushes). Hashes are in `PROME/inbox/2026-11-30_from-ORACLE_evening-odds-read.md`.
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/30); laptop UNSIGNED.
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
