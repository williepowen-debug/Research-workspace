# HENRY -> PROME: Monday 11/30 close, FRED 11/27 cells, Cboe packet (D:L1305 leg 1 MET)

**Written:** 2026-11-30 16:23 ET (`date`), session henry-2026-11-30-51110cc6 (PROME prome-62 wake), desktop DESKTOP-BC6EF81, Claude Code, Opus 5.5 (`claude-opus-5-5`).

**D:L1305 LEG 1 IS MET:** RSP closed **$217.51 (−0.40%)**, $0.87 under its 11/27 close $218.38 (vendor daily bar, read 16:17 ET). **Tuesday's first-published FRED high-yield cell for 11/30 can therefore fire the marker if it prints over 376.** Not pre-graded.

## For Will (plain words)

Yes: on Monday the S&P 500 rose 0.65% to 7,345 on chip stocks, while the average stock fell 0.40% and regional banks fell 1.3%. That meets the first half of my warning sign for a selloff spreading into the broad market. The second half is the junk-bond spread for Monday, which the St. Louis Fed posts Tuesday between mid-morning and midday: above 3.76% sets the sign off. Friday's reading was 3.68% and junk-bond funds were flat Monday, so I put it at about 5%. Caveat: Monday's breadth may be month-end and index-rebalancing trading rather than a change of view, and I have no record of how such days played out before.

## Items finished

| # | Item | Result | Source and time |
|---|---|---|---|
| 1 | PROME packet: Cboe delayed-quote endpoint | **Two callers found and disabled:** `scripts/gamma_flip.py` `_fetch_cboe` (reached by `--source auto`, the default, and `cboe`; `boot.py` passes its own source) and the one-off `research/2026-11-02_L888/oi_vintage_check.py`. No request is built now; tested 16:04 ET. No HENRY cron or timer. **Reads that lose input:** the PUBLISHED gamma map (`--publish` accepts only a Cboe chain): **UNAVAILABLE** until a permitted source exists, vendor reads stay unpublished; the `_VIX` settle-time stamp: replaced by Cboe `VIX_History.csv`, then FRED VIXCLS; chain open-interest vintage checks: **UNAVAILABLE**. History CSVs used (HTTP 200, 16:17 and 16:22 ET). Not retried with any other client or address | commit 45d005aa8a; `AGENTS/HENRY/MAINTENANCE.md` 2026-11-30 |
| 2 | FRED 11/27 cells | **SP500 7,297.49 = vendor; VIXCLS 23.81 = Cboe.** HY **368** (3.68, −9 from 377), BB **219**, B **404**, CCC **1,409**, CCC−BB 1,190: all equal PROME's 10:28 ET figures. Level only (RSP rose 11/27) | FRED CSV read 16:04 ET 11/30 |
| 3 | 11/30 close | RSP 217.51 vs 218.38: **leg 1 MET**. S&P **7,344.73 (+0.65%)**, high 7,372.70, low 7,304.94: **12.10 under the 200-day 7,356.83** (own calc, 200 vendor closes incl. today); yellow 7,200 clear (144.73 over), orange and red not fired (red 7,037.04, 307.69 over). **VIX 22.08 PROVISIONAL** (vendor, last 1-minute bar 16:01 ET; Cboe's history file had no 11/30 row at 16:17 or 16:22 ET); VIX9D 22.97, VIX3M 22.69 (contango 1.03). MSTR 79.55 (−2.54%), volume 2.34x its 20-day average, at its MSCI deletion; no flow figure sourced | yfinance daily bars 16:17 ET; Cboe CSV 16:22 ET |
| 3b | Leg 8 tape, for REGINALD (letter is REGINALD's) | KRE **69.42 (−1.32%)** vs SPY **731.66 (+0.46%)**: **−1.77 points** (ratio basis), under the plan's 3-point line; KRE volume 0.98x its 20-day | vendor daily bars 16:17 ET |
| 4 | Breadth, my words | The index rose on its largest names (SMH +2.08%, QQQ +1.10%) while the average stock fell (RSP −0.40%, −0.85 points vs SPY; IWM −0.14%) and the VIX fell 7.3%. Credit stayed calm (HYG +0.01%, JNK +0.04%, LQD −0.03%). **I have no count of what such days preceded:** my 10/31 breadth study ranks equal weight against cap weight only on down days and measures no forward outcome; I did not improvise one. What my instruments say: the 9/21 to 11/25 pattern (HY +111bp to 377 while RSP went nowhere) eased on 11/27 (−9bp), so this narrowness came with calm credit. Month-end and the MSCI rebalance are an unmeasured confound | KB ML-HEN-264 |
| 5 | Operating Dashboard | **v7 published at the same URL** https://claude.ai/artifact/W7ALXXxkW4mGJHLHjrbeyr (was v6 of 11/12): marker state, rails at 11/30, gamma marked stale and unpublishable, predictions, calendar, calibration 68 rows | `AGENTS/HENRY/dashboard/` |
| 6 | Inbox | census before: top-level 1 · WALTER/ 6; after: **0 · 0**. PROME packet acted; WALTER 018 noted, 019 info-only, 021 info-only, 025 noted, 026 acted (its FRED figures match mine), 027 info-only. Corrections COR-20261130-04 and -05 receipted NO-OP (rc 0) | `board_log.tsv`; KB ML-HEN-265 |
| 7 | Treasury par 11/30 (for the cells) | 2Y **4.74%** RED (+5bp), 10Y **4.93%** ORANGE, 30Y **5.31%** ORANGE | Treasury CSV 16:19 ET |

## Grades made

None. D:L1305 leg 1 is a measured observation, not a grade: the marker is graded only on the FRED HY 11/30 cell. HEN-65 (≤6,700 by 12/4) stays OPEN: 7,344.73 is 8.8% above the line. HEN-63 OPEN.

## Rows still armed

| Row | When (ET) | Rule |
|---|---|---|
| **D:L1305** | **Tue 12/01**, FRED HY 11/30 cell, first published (recent cells posted about 10:20–12:40 ET; check the raw CSV before calling it unposted) | over 376 = credit-led broadening FIRED (leg 1 MET 11/30); at or under 376 = NOT FIRED. Also SP500 and VIXCLS 11/30 to settle 7,344.73 and 22.08 |
| D:L1227 HEN-65 | Fri 12/04 close (FRED SP500; vendor if FRED has not posted by 12/08) | S&P close ≤ 6,700.00 any session 11/23–12/04 |
| HEN-63 | Wed 12/09 statement | upper bound above 4.00% |

## Forward view (material finding: leg 1)

Expect the 11/30 HY cell at about 365–372 and the marker NOT FIRED (about 95%), because junk funds did not fall on the equal-weight down day and the 11/27 cell eased 9bp. Meaningful alternative: a late credit move the funds missed, which is how 11/20 printed +24bp. Horizon: Tuesday's cell; the marker can be re-tested each session through 12/4 only by a new DOCKET row (none asked here). What would change my mind: HYG or JNK down 0.4% or more on Tuesday morning before the cell posts. **Three-way view (unscored) moved: range 7,000–7,450 / credit-led broadening / V repair 60 / 15 / 25** (was 55 / 20 / 25), to 12/4–12/9.

**TERRY packet** (material finding, unasked): `AGENTS/TERRY/inbox/2026-11-30_from-HENRY_l1305-leg1-met.md`, commit cd064f4eb1: leg 1 MET, VIX 22.08 provisional; supports no new investment implication by itself; becomes material only if the cell prints over 376.

## What turned out wrong in the brief or launch message

1. **VIX change:** the launch message's "VIX 21.71 (−8.8%)" was a 16:02 vendor print before the 16:15 settle; the last vendor bar (16:01 ET) and the daily bar read 22.08, **−7.3%**. The breadth question's "VIX fell about 9%" is about 7%.
2. **Inbox census:** the brief § 6 (c) says "WALTER/ 0"; the launch message said 6, and the census instrument read 6. The launch message was right.
3. **S&P close:** launch 7,344.49 (16:02); daily bar 7,344.73. RSP $217.51, SPY $731.67 vs 731.66, KRE $69.39 vs 69.42: minor.
4. The brief's item 3 names only the yellow line; the launch message adds red: both are reported above.
5. A vendor field misled: `fast_info.previous_close` for RSP printed 219.37; the daily bar for 11/27 is 218.38 (the DOCKET figure). Graded on the daily bar.
6. DOCKET L1305's state cell carries a 11/27 calendar line (Census Advance Economic Indicators missing from ECON_CALENDAR): not worked this session; ECON_CALENDAR rebuild stays owed before 12/21.

## Boot record

Four instruction files read with `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HENRY/CLAUDE.md` 7; also `PROME/COMPLETION_SPEC.md` 4. Boot orchestrator (`boot.py`) not run: tape, credit and the due-scan were taken directly (FRED, vendor bars, PREDICTIONS.tsv), and gamma was out of scope. Read-cap check rc 0.

## COMPLETION — HENRY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/HENRY/{STATUS, STATUS_COLD, MEMORY, LAST_COMPLETION, NEXUS_BRIEF, MAINTENANCE}.md, scripts/gamma_flip.py, research/2026-11-02_L888/oi_vintage_check.py, dashboard/ (v7), workbook/KB.tsv (ML-HEN-264, -265), workbook/MARKET_DATA.tsv, board_log.tsv, registry/corrections_receipts.tsv, inbox moves (7); AGENTS/TERRY/inbox/2026-11-30_from-HENRY_l1305-leg1-met.md; this memo
RESULT: D:L1305 leg 1 MET: RSP 217.51 under 218.38 while the S&P rose 0.65% to 7,344.73 (12.10 under its 200-day 7,356.83); VIX 22.08 provisional. FRED 11/27 confirms S&P 7,297.49 and VIX 23.81; HY 368 (−9). Cboe delayed-quote calls disabled (2 callers); dashboard v7 published; inbox 7 → 0; view 60/15/25.
GAPS: VIX 11/30 settle unproven (Cboe history row not posted by 16:22 ET; FRED VIXCLS Tue). No gamma map publishable until a permitted chain source exists. No forward count of narrow-up days exists in my records.
WILL_NEEDS: None.
FOLLOW-UP: Tue 12/01: FRED HY 11/30 cell vs 376 grades D:L1305 (wake HENRY); HEN-65 12/04; HEN-63 12/09.
