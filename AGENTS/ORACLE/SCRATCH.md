# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-01 (Tue) 19:02 ET (closeout; earlier fold 14:2x ET) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · Session 2be30797: Claude Code, Opus 5.5, launched at `AGENTS/ORACLE` with the COMPLETION_SPEC boot brief (boot 14:14 ET). Prior: 11/30 17:5x ET (desktop, PROME prome-62 brief).

## CHANGES SINCE 11/30 17:5x ET

- **12/01 gate read (routine 15:15Z, OK, 56 PM rows, 13 Kalshi).** Live pull 19:15Z.
- **Iran pause by 11/30 recovered** 58.0 → 91.5 (CLOB, 11/30 17:30Z → 12/01 10:30Z); 90.5 at 19:15Z. Cause of the drop still unknown.
- **WTI $110 November resolved NO** (12/01 00:02Z); no December ladder. 10Y/30Y November ladders and Hormuz weekly resolved. Kalshi Brent 11/30 finalized.
- **BoJ December** 97 on both venues, about $1.1K traded in 24h.

## WHAT I DID (12/01)

- **Band-scan repair DONE** (PROME packet 11/30 action + DAEDALUS residue): commit `327035ec7f` (routine_check.py, test_band_scan.py 13 fixtures ALL PASS). Same commit: spread tool ended-leg guard (it logged rows against the resolved NO leg; three 12/01 rows marked NOT A READING, one a duplicate from my own re-run).
- Graded: VX-ORC-07 CRITICAL held (pause +33.5 CLOB; BoJ +16.6 Alert); VX-ORC-12 ALERT HELD (read 95.05); VX-ORC-04 UNKNOWN; VX-ORC-06 unchanged. KB-ORC-178 (Fed, WQ-671 form), 179 (pause terms; answers WALTER), 180 (oil leg ended), 181 (BoJ), 182 (combo:diplomacy-drift, blockade end 39.5). Records commit `1b41e56f24`; CLOB evidence 3 files under `domain/sources/2026-12-01_*`.
- Retired with resolution records: 6 Polymarket pins, 2 Kalshi pins. WALTER SIG-W-20261130-031 consumed.
- Packets: FALCON `4e736849b0` (terms + ask), HAWK `fcfa855f09`, BRENT `b8d1935b66`. PROME memo `PROME/inbox/2026-12-01_from-ORACLE_band-scan-repair-and-12-01-read.md` (repair diff for re-read; VX-ORC-04 substitute = Will's call, rec lapse).
- **After 14:2x (PROME C3 ruling on VX-ORC-04):** applied option A (lapse) to VX.tsv, STATUS, SCRATCH, MAINTENANCE; spread tool `SERIES_ENDED` switch (prints SERIES ENDED, exits 0, no row); PROME's reply packet was staged but in no commit: committed as consumed at `inbox/processed/` (`4a5a136d4d`) and SendMessage'd PROME to check that batch. Tracking sweep 18:41 ET: STATUS roll-watch and band-scan flags brought current (`4bf1666320`); NEXUS_BRIEF re-folded after it (`48ea484f20`). Memory: n=22 instance on `finding_record_of_an_action_is_not_the_action`.
- NOT done (bounded session): combination reviews owed since 11/30 (strike-vs-oil, diplomacy-drift, ai-unwind-read); shutdown and CoreWeave depth re-reads; December yield/Hormuz/Brent re-search (they list about the 3rd).

## NEXT SESSION (dated, priority-flagged)

- **🔴 Every boot:** band scan; an UNKNOWN span is not clean: grade it from CLOB prices-history. Grade touches on the VX row, route, bump Updated (UTC stamp from `date -u`).
- **🔴 Through Fri 12/4 15:29 ET:** Iran pause by 11/30 resolution (earliest YES then, KB-ORC-179); read FALCON's reply on the 11/29 incident positions; retire the leg with a resolution record when Gamma closes it.
- **🔴 Wed 12/2:** Hormuz normal by 11/30, avg daily end-Nov and any-day by 11/30 resolve (⏳0d on 12/01): retire with records. Re-search December 10Y/30Y ladders, Hormuz December legs, Kalshi Brent December (list about the 3rd). PROME's re-read of `327035ec7f` is registered (DOCKET L1332), NOT yet read (desktop short of memory): repair is IMPLEMENTED and TESTED by ORACLE only; fix at the diff when it returns.
- **🟠 Thu 12/3:** coverage sweep due; BoJ thin-print re-check ends (KB-ORC-181). **By 12/8:** re-check a December/January $110 listing (KB-ORC-180); VX-ORC-04 lapsed (A, C3). **12/04:** November U3 (Kalshi >4.1 37 / >4.2 8 at 12/01). **12/09:** FOMC; VX-ORC-12 retires either way. **12/10:** November CPI (Kalshi >3.6 68 / >3.7 20). **12/11–12/12:** funding lapse (KB-ORC-175; re-read the week of 12/7).
- **🟡 Combination reviews (overdue from 11/30):** strike-vs-oil, diplomacy-drift (KB-ORC-182 added), ai-unwind-read. Then 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction · 12/15 ai-unwind-read (CoreWeave, KB-ORC-176).
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). Bank-failure relist: F-1 row at resolution. **Before 2027-01-01:** add 2027 NYSE holidays to `NYSE_CLOSED` in `tools/routine_check.py`.
- **🟡 Still unowned:** WQ-599 daily-grading owner (open by Will's C ruling, 11/06).

## CARRY-FORWARD

- **Push state:** all 12/01 commits through `48ea484f20` pushed (receipt 18:4x ET: "Pushed. CONFIRMED: HEAD 48ea484f20 is on origin/master (fresh fetch)."). This closeout's SCRATCH + memory commit is pushed by the same script; its receipt is in the session report.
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
