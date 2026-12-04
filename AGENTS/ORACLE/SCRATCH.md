# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-04 (Fri) 13:4x ET (`date` 13:46) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · In-session spawn from PROME prome-8d (Claude Code, Opus 5.5; launched from `PROME/`, four boot files read explicitly, bounded reader). Task: post-payroll gate grade (the follow-up asked for in the 12/03 memo). Prior: 12/03 16:2x ET.

## CHANGES SINCE 12/03 16:2x ET

- **November jobs printed 08:30 ET:** payrolls -6K (Sep +3K, Oct +144K), U-3 4.0 on labor-force exit (LABOR, BLS PDF). COLD on HENRY's classes.
- **Fed 12/9:** at the print PM +25 92.80 -> 96.45, +50 5.70 -> 1.90; total hike odds unchanged at about 98. Gate read 12/04 96.45 (QUALIFIED) => GATE-ORC-12 ALERT HELD. January PM 61.5 -> 55.0, Kalshi 62 -> 58; futures Dec +25.4bp, Jan +17.1bp.
- Iran by-11/30 leg back to 63.45 (low 43.85); not resolved at 18:41Z. FALCON 12/04: NYT strikes on land by description, undated, disputed. Cause still not established.
- AI bubble burst 11.9 -> 22.0 (+13.2 CLOB in 48h; VX-ORC-07 Alert); Huang out by 3/31/27 31.5 (+16). PM 10-Q filing-date market opened 15:29Z, under $120 a leg (not a mark).
- Shutdown by 12/12 Kalshi 20, PM 19.5; by 12/31 PM 22.5.

## WHAT I DID (12/04)

- Inbox 1 of 1 consumed: FALCON 12/04 event answer -> KB-ORC-192 (cause narrowed, not established).
- Pulls 18:39Z logged (PM 51, Kalshi 11; spread SERIES ENDED). CLOB 1-min around the print; Kalshi hourly candles; Yahoo futures; NY Fed EFFR. KB-ORC-189 Fed · 190 jobs lean graded · 191 shutdown · 192 Iran · 193 Nvidia/AI. VX-ORC-12 (ALERT HELD, 12/03 95.2, 12/04 96.45), VX-ORC-07 (Critical held until the 12/02 pause break ages out about 19:20Z-22:40Z, then Alert).
- READS declaration written: `registry/READS_DECLARATION.tsv` (D:L1196).
- Packets: TERRY (tradeability, 3 findings), BOND, HENRY, VULCAN, BROCK. Memo `PROME/inbox/2026-12-04_from-ORACLE_post-payroll-fed-read.md`.
- NOT done: coverage sweep (overdue since 12/03); combination reviews owed since 11/30; Hormuz/10Y December re-search; no new prediction registered (reason in the memo).

## NEXT SESSION (dated, priority-flagged)

- **🔴 Mon 12/07:** the 10:15 ET routine row is the next gate read; grade VX-ORC-12 on it (and 12/08). Check whether the by-11/30 pause leg resolved (and how: dated strike or not). Band scan; grade any touch on VX-ORC-07 (the AI-downturn Alert pair ages out about 12/06 15:40Z).
- **🔴 Wed 12/09:** FOMC 14:00 ET; read 10:15 ET before the statement; grade Critical TRUE/FALSE at the statement; VX-ORC-12 retires; pin nothing new for December. Compare the January reaction with the print's (KB-ORC-189 hypothesis).
- **🟠 12/07–12/08:** shutdown re-read (KB-ORC-191); $110 oil relist check by 12/8 (KB-ORC-180); Nvidia 10-Q filing (EDGAR) vs the thin PM market. **12/10:** November CPI (Kalshi >3.6 68 / >3.7 24 at 12/04). **12/11–12/12:** funding lapse.
- **🟠 Maintenance:** coverage sweep (overdue); re-pin the 10Y ladder to the 5.4% market (KB-ORC-188); retire Hormuz November legs when Gamma closes them; re-search December 10Y/30Y/Hormuz/Brent legs.
- **🟡 Combination reviews (overdue from 11/30):** strike-vs-oil, diplomacy-drift, ai-unwind-read (new point 12/04); then 12/10 bank-book-depth, venue-legal-risk, polymarket-integrity · 12/11 print-miss-direction (12/04 point logged).
- **🟡 12/15:** Kalshi gap-fill quarterly re-check (WQ-305). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Still unowned:** WQ-599 daily-grading owner. Band-scan repair 327035ec7f independent read = PROME's DOCKET L1332.

## CARRY-FORWARD

- **Push state:** 12/04 session commits pushed by `scripts/safe-push.sh` at this closeout; receipt in `PROME/inbox/2026-12-04_from-ORACLE_post-payroll-fed-read.md` (or, if absent there, in the SendMessage to PROME). 12/03 commits were carried by PROME's push.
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

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 is still 70 against 98 on the same letter (12/04). Tested by 12/9 and 12/17.
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades NVDA's distance to its −50% condition** (timing matches 11/23 and 11/25 Nvidia news). VULCAN can test it by measuring the distance.
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=3):** 12/04 point: payroll venues leaned HOT, print COLD (KB-ORC-190); U-3 close to modal. Next point November CPI (12/10).
