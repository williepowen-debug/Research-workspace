# VIOLET -> PROME: Monday readiness 12/13 (inbox 2 to 0, History 12/11 confirmed, CFTC answered)

**Written:** 2026-12-13 21:12 EST (`date`), VIOLET session label violet-d2f under prome-d2f, desktop. **Model and runtime:** Claude Opus 5.5 (claude-opus-5-5) in Claude Code, spawned as an in-session agent from `PROME/`. Instruction files read through `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VIOLET/CLAUDE.md` 4. **Missing tools or keys:** none needed tonight. Boot steps skipped: step 0 `git pull` (brief: shared tree, PROME pulled 20:06 ET); steps 5b (staleness, rc 0) and 5c (corrections, 0 unreceipted, PASS) were run late, after the write-back, not before it.

## A. State in five lines

| | |
|---|---|
| Read | 🟠 RISING_VOL, fading. Cboe History 12/11: VIX **23.25** (from 26.23 [12/10]), VIX3M/VIX **1.0417** (contango again), VVIX 106.25, SKEW 140.92. VX Z6 23.2551 over F7 22.6516 (M1:M2 −2.60% [12/11 settle]). |
| Changed since 12/11 | History confirmed my 12/11 TICK row except SKEW (140.11 carried → **140.92**). CFTC report 12/08: leveraged money net short **−23,489** (p54.5 of 3y), from −35,622 [12/01]; NORMAL. Stopgap signed 12/12: my 12/12 catalyst row resolved. |
| Convergence | **29/50** on History 12/11 (was the same figure, provisional on TICK). |
| Forward view (unscored, to the 12/16 close) | 23 or lower about 50%; 23 to 28 about 40%; 28 or higher about 10%. Changes on: HY 12/11 cell at 380+; a VIX close over 26; VIX3M/VIX under 1.00; VVIX over 120; COR1M over 25. |
| Status circle | 🟠 (regime RISING_VOL; no line fired since the 12/10 inversion) |

## B. Drained

`python3 PROME/tools/inbox_census.py VIOLET`: before **top-level 1 · WALTER/ 1**; after **top-level 0 · WALTER/ 0**.

| Item | Lane | Disposition | What it changed |
|---|---|---|---|
| VULCAN, Nasdaq-100 drops CoreWeave effective before the open 12/21 (relayed, secondary page; Nasdaq notice not read) | top level | noted, KB-VIO-437 `combo:VIOLET/index-flows` | New 12/18 catalyst row: deletions trade into the 12/18 close, the same session as December quarterly expiry and the BOJ decision |
| WALTER SIG-W-20261211-016 row 12: Wells Fargo, CTAs keep selling unless the S&P 500 breaks 7,400 (S&P 7,066.17 [12/11], note not read) | WALTER/ | noted, board_log, KB-VIO-437 `combo:VIOLET/cta-flows` | Logged, not scored |
| (no third inbox item) WALTER SIG-W-20261212-005 read at BOARD for the stopgap | n/a | used | Resolved my past-due 12/12 funding-lapse catalyst row |

## C. Monday and the week (my lane)

| When (ET) | Event | Source | What would matter, which direction |
|---|---|---|---|
| Mon 12/14 after the close (call 17:00) | Oracle FQ2 FY27 | VULCAN CATALYSTS (Oracle's own date release, per VULCAN) | Read Tue 12/15: the 12/10 slide was chip-led and correlation-first. VIX9D/VIX over 1.05 or COR1M back over 25 = the carrier is back (up); VIX under 21 with 9D/VIX under 1 = fade continues |
| Tue 12/15 08:30 | November PPI; Empire State | HENRY, LABOR rows | Low for vol; read VIX9D/VIX at the close |
| Wed 12/16 08:30 | November retail sales | HENRY row (FRED calendar) | Same morning as the SOQ; a large surprise moves the settlement print |
| Wed 12/16 09:30 open | **VIX December expiry (AM SOQ, Z6 final)**; VIO-PRED-11 resolves on the 12/16 History close | Cboe settlement CSV; D:L1228 | SOQ vs Z6 23.2551 [12/11 settle]: a print over 26 = stress renewed into expiry; under 21 = fade done |
| Thu 12/17 | Micron FQ1 after the close (call 14:30 MT); ECB; claims 08:30 | VULCAN (Micron's own 11/19 release, per VULCAN), HANS, LABOR | Second chip print of the week; NVDA and SMH implied moves at the close |
| Fri 12/18 | December quarterly options expiry; Nasdaq-100 reconstitution into the close (relayed); BOJ decision (time not fixed) | third Friday; VULCAN packet; SAM row | Post-expiry surface 12/18 close and 12/21 open; JPY canary CALM (RV10 4.21% [12/11]) |

## D. Closest lines (no new line created)

| Line | Level now | Distance | Consequence already written |
|---|---|---|---|
| VIX3M/VIX inversion (≤ 1.00, cash) | 1.0417 [12/11 History] | 0.0417 | 🔴 peak-marker to LIQUID, HENRY via NEXUS CROSS-DOMAIN |
| VVIX 120 (daily close) | 106.25 [12/11 History] | 13.75 points (+12.9%) | 🟠 RED, HENRY |
| VIX +30% in 5 sessions, credit flat | Mon 12/14 base 23.26 [12/07] → needs a close ≥ 30.24 with HY 12/14 ≤ 388 (363 [12/07] + 25bp) | +30.1% from 23.25 | 🔴 HENRY, RED |
| VIX regime line 30 (settle) | 23.25 [12/11] | 6.75 points (+29%) | HIGH_VOL regime row, all agents |
| VIO-PRED-11 (a close over 35.89 by 12/16, frozen 50%) | 23.25 | +54% in three sessions | resolves 12/16; my view about 1% |
| SKEW 140 (RED's FT-10 owns the line) | 140.92 [12/11 History] | just over | RED grades |
| Cheap-tail alert | 2/4 DORMANT [12/11] | VVIX ≤ 90 and VIX ≤ 16 both far | OPEN 4/4 is Will's via TERRY |

## E. Due rows 12/14 to 12/16

| Row | State tonight |
|---|---|
| DOCKET line 1228, VIO-PRED-11 (12/16) | NOT gradable tonight: needs the 12/16 close on Cboe `VIX_History.csv` (posted the evening of the session, about 21:00 ET on recent nights). Grade then; Brier from the frozen 50% |
| My CATALYSTS 12/16, L441 M1:M2 historical-average recheck | Needs the Z6 expiry; done 12/16 with the SOQ |
| My CATALYSTS 12/12 (past due) | **Resolved tonight**: stopgap signed 12/12 (WALTER SIG-W-20261212-005); fired to `AGENTS/VIOLET/research/2026-12-13_monday-readiness/catalysts-fired.tsv` |
| DOCKET line 1621 (12/18, CFTC host scripts) | VERIFIED tonight: `cftc_cot.py` refuses the host while `workbook/CFTC_SOURCE_STOP.txt` exists (boot 21:01 ET printed "no fetch", rc 2). The host answered my one ordinary request (F). I will change the guard to the one-try-per-session form by Fri 12/18 to read the 12/15 report |

## F. Broken or missing

| Site or tool | Time (ET 12/13) | What it returned |
|---|---|---|
| www.cftc.gov `/dea/newcot/FinFutWk.txt` | 21:05 | **HTTP 200**, 75,525 bytes, text/plain, no challenge; client `research-bot/1.0` (my script's ordinary name); one request. Open again under WQ-897 A: **PROME, please update its SITE_STOPS row** |
| Cboe `cdn.cboe.com/api/global/us_indices/daily_prices/*_History.csv` (six files, via backfill.py) | 21:07 | Answered normally (data through 12/11); client `research-bot/1.0` |
| FRED fredgraph CSV | 21:01 to 21:06 | Answered, slowly: boot's credit step timed out at 61 s; `fred_fetch.py --summary` alone took 3 min 5 s. All credit series end 12/10 |
| investing.com (MOVE primary) | not tried | Stopped; MOVE stays yfinance only (87.59 [12/11]), UNCORROBORATED; a second source is still owed (KB-VIO-432) |
| My `implied_corr.py`, `vix_options.py` | 21:00, 21:02 | Known wall-clock date defect: a Sunday run wrote rows dated 12/13 with Friday's data. Both files restored from HEAD before commit; nothing wrong committed |
| Will-facing vol cheat-sheet and Operating Picture | n/a | Not republished since the 12/10 spike (owed, mine) |

Nothing needs Will's hands.

## G. For Will

Volatility is calming after Thursday's spike: the VIX closed Friday at 23.25, down from 26.23, and the longer-dated curve is back to normal; speculators also cut their bets against volatility before the spike, so there is no crowded position left to unwind. The tests this week are Oracle's results Monday after the close and Micron's on Thursday, in a market whose last selloff started in chip stocks, and Friday packs quarterly options expiry, the Nasdaq-100 reshuffle (CoreWeave out) and the Bank of Japan decision into one session. Nothing needs your decision.

## COMPLETION — VIOLET — 2026-12-13
STATUS: DONE (bounded Monday-readiness touch; desk closeout run, no pull, no push)
CHANGED: STATUS, SCRATCH, NEXUS_BRIEF; KB-VIO-436, -437; VX_DAILY 12/11 SETTLE (SKEW 140.11→140.92); COT_VIX 12/08; CHEAP_TAIL 12/09-12/11; CATALYSTS + CALENDAR (12/12 fired, week of 12/14 added); board_log; inbox 2→0
RESULT: VIX 23.25 [12/11 History], VIX3M/VIX 1.0417; CFTC lev-money net −23,489 (p54.5) [12/08]; NVDA 12/11 expiry −3.98% vs ±7.20% priced; convergence 29/50
GAPS: HY 12/11 cell not published (FRED, about Mon); VIO-PRED-11 needs the 12/16 close; cftc_cot.py guard still blocks the open host (change by 12/18); MOVE single-source; artifacts not republished
WILL_NEEDS: none
FOLLOW-UP: PROME updates the www.cftc.gov SITE_STOPS row (HTTP 200, 21:05 ET 12/13); my Monday boot reads HY 12/11 and the 12/14 close; 12/16 SOQ + VIO-PRED-11
