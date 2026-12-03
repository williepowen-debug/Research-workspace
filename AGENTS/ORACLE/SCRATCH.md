# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-03 (Thu) 16:2x ET (`date` 16:26) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · In-session spawn from PROME prome-58 (Claude Code, Opus 5.5; launched from `PROME/`, so all four boot files read explicitly, bounded reader). C9 commission: pre-payroll read. Prior: 12/01 19:02 ET (desktop, session 2be30797).

## CHANGES SINCE 12/01 19:02 ET

- **Iran pause markets BROKE 12/02 15:30–16:30 ET:** by 11/30 96.65 → 54.2 (CLOB), 53.1 now; by 12/31 98.45 → 77.55, 80.25 now. Cause not established (INFERRED: NYT US launch-site strikes report). VX-ORC-07 CRITICAL. KB-ORC-186.
- Fed 12/9 unmoved: PM +25 94.0, Kalshi 95, futures +26.4bp. January PM 59.5 (64.5 on 12/02), Kalshi 62. Shutdown by 12/12 down to 18 on both venues.
- 12/03 10:15 ET routine read on BOTH boxes (laptop's kept, WQ-823 A).

## WHAT I DID (12/03)

- Inbox 4 of 4 consumed: DAEDALUS sweep 4 (3 FIX + 1 ALREADY-DEFINED, VX-ORC-12 letter clarified, reply packet) · FALCON 12/02 (UNKNOWN stands; folded into KB-ORC-186) · PROME collision (desktop rows NOT kept; SCHEDULED_RUNS limit recorded; fix needs the routine to push = Contract 1, Will's; proposed do-nothing unless it recurs) · WALTER 20261202-014 (item 4 = thin duplicate 5.3% leg, KB-ORC-188; item 1 "expected hike" = ORACLE's 94 to 95).
- Pulls 21:16Z logged (PM 51, Kalshi 11; spread SERIES ENDED). KB-ORC-183 Fed · 184 jobs/U-3 vs HENRY classes · 185 shutdown · 186 Iran break · 187 Nvidia (no filing market) · 188 10Y duplicate. VX-ORC-12 (reads 12/02 94.1, 12/03 95.2: ALERT HELD), -07 (Critical), -06 (11.9).
- Packets: HENRY, BOND, TERRY (tradeability, 3 findings), FALCON (event-grade ask), HAWK, BRENT, DAEDALUS. Memo `PROME/inbox/2026-12-03_from-ORACLE_pre-payroll-read.md`. Commits in the memo.
- NOT done: coverage sweep (due, last 11/26); combination reviews owed since 11/30; Hormuz/10Y December re-search; no new prediction registered (reason in the memo).

## NEXT SESSION (dated, priority-flagged)

- **🔴 Fri 12/4 (PROME re-spawns near 08:30 ET):** short pre-print re-read, then the 10:15 ET routine row is the first post-print gate read. Grade VX-ORC-12 on it; compare each venue to the forward view in the 12/03 memo (hot / in-line / cold, HENRY's classes). Read FALCON's answer on the launch-site strikes; by-11/30 pause leg earliest YES about 15:29 ET.
- **🔴 Every boot:** band scan; an UNKNOWN span is not clean (grade from CLOB). Grade touches on the VX row, route, bump Updated (UTC from `date -u`).
- **🟠 12/07–12/08:** gate reads; shutdown re-read (KB-ORC-185); $110 oil relist check by 12/8 (KB-ORC-180). **12/09:** FOMC; VX-ORC-12 retires either way; pin nothing new for December. **12/10:** November CPI (Kalshi >3.6 68 / >3.7 26 at 12/03). **12/11–12/12:** funding lapse.
- **🟠 Maintenance:** coverage sweep (overdue from 12/03); re-pin the 10Y ladder to the 5.4% market (KB-ORC-188); retire Hormuz November legs when Gamma closes them; re-search December 10Y/30Y/Hormuz/Brent legs.
- **🟡 Combination reviews (overdue from 11/30):** strike-vs-oil, diplomacy-drift (blockade end −14 in 7d), ai-unwind-read; then 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction (jobs 12/4 is a point) · 12/15 ai-unwind-read.
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Still unowned:** WQ-599 daily-grading owner. Band-scan repair 327035ec7f independent read = PROME's DOCKET L1332 (due 12/04); fixtures 13 ALL PASS on 12/03.

## CARRY-FORWARD

- **Push state:** 12/01 commits pushed (receipt "Pushed. CONFIRMED: HEAD 48ea484f20 is on origin/master (fresh fetch)."). **12/03 commits are LOCAL ONLY: PROME holds the session and said do not push;** PROME's closeout push carries them. Hashes in `PROME/inbox/2026-12-03_from-ORACLE_pre-payroll-read.md`.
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
  - v5 at $110 since 9/24 (WQ-260); last segment `v5-nov26-icewti110` ENDED 11/30 (last valid +97.85). VX-ORC-04 LAPSED, option A (PROME class C3, 12/01 14:36 ET; Will may undo by naming it). If a monthly $110 ladder relists: pin, bump REGIME, clear `SERIES_ENDED` in the spread tool, entry read. While set, the spread tool prints SERIES ENDED and exits 0 (no row; the routine stays OK).
  - PM "ceasefire"/"pause" = no qualifying US strike landing on Iran's LAND or INTERNAL WATERS (territorial sea and airspace excluded); completion waits a 3-day reporting buffer after day 14 (KB-ORC-179; 111, 145). A resolution applies the market's rule; FALCON owns the event grade.
  - A later pull on the same ET date is context (O3). Holiday and weekend pulls are context.
  - Hormuz legs resolve on the IMF PortWatch PRINT (KB-ORC-079). Recession venues use different definitions (KB-ORC-099).
  - NEH: strikes don't count, only a land offensive (KB-ORC-150).
  - Three published σ remain retracted (KB-ORC-064). CME is unreachable: do NOT re-attempt; use Yahoo plus NY Fed EFFR.
  - Polymarket trades: `data-api.polymarket.com/v2/trades?condition=<conditionId>&limit=500`. `prices-history`: `curl -A "research-bot/1.0"` with startTs/endTs (honest name tested 2026-11-29: HTTP 200, 73 hourly points on the December +25 leg; WQ-735 switch, PROME packet 11/26).
  - Never `pull --log --force` to log new pins (new 11/26 pins log at the next routine pull). Kalshi `pull` has no double-log guard.
  - **Never type a clock stamp from narrative.** This session wrote stamps 10 to 20 minutes ahead four times, all caught before commit. Run `date` in the same command.
  - **A "nominated"/"sent" note is not a packet:** git-log the recipient's inbox (the 11/04 Russian diesel item, KB-ORC-161). Same for inbound: a peer's "committed" claim with no hash gets `git log -1 -- <path>` before consuming (PROME's 12/01 packet was staged only).
  - Git: commit with a pathspec only; the shared index held RED's staged files today.

## OPEN HYPOTHESES

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 is still 70 against 96 on the same letter (11/26). Tested by 12/9 and 12/17.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades NVDA's distance to its −50% condition** (timing matches 11/23 and 11/25 Nvidia news). VULCAN can test it by measuring the distance.
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=2):** next points are November U3 (12/04) and November CPI (12/10).
