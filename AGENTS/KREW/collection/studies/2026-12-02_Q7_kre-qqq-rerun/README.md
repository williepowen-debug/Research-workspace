# Q7, run 2026-12-02: HENRY's KRE/QQQ transition signature (10/23) re-run to the 12/02 close

**Definition:** `collection/QUESTIONS.md` § Q7, committed a12af1b1f7 before the run. `build.py` is HENRY's 10/23 build copied unchanged except line 25 (repository-root lookup; the copy sits at a different folder depth). Run: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_Q7_kre-qqq-rerun/build.py --cache AGENTS/KREW/collection/studies/2026-12-02_Q7_kre-qqq-rerun/source --asof 2026-12-02 --intraday 2026-12-03` (live Yahoo and FRED pull at 22:45 ET, cached in `source/`; VIOLET's frozen high-yield archive read in place). Output `RESULT.md` (full tables), `episodes.csv`. The original study and its conclusions are HENRY's: `collection/reports/2026-10-23_kre-qqq-transition-signature/REPORT.md`.

## Pre-stated reading, point by point

| Point | 10/23 report (to 10/22) | Re-run (to 12/02) | Same? |
|---|---|---|---|
| 1. The nine joint-decline episodes | nine anchors | identical anchors and day-0 dates (`episodes.csv` columns 1 to 4 match exactly) | **SAME** |
| 2. Early-warning table: best signal declared in advance | S7 (ratio drawdown ≤ −4% and QQQ 5-session ≤ −3%): 40 alarms, 6 hits, 15%, 1.4× chance | S7 unchanged: 40, 6, 15%, 1.4×; base rate 10.5% (10.6%). Post-hoc S12 "banks bid, tech sold": 18 resolved alarms, 3 hits → 19, 3 (16%) | **SAME**: nothing beats chance by a usable margin |
| 3. Current state vs the nine | 10/22: 20-day KRE–QQQ correlation **−0.24**, outside the nine (min −0.02); KRE and QQQ see-sawing | 12/02: correlation **+0.71**, the lockstep all nine started from (nine: median +0.57, max +0.71); 6 of 11 day-0 measures still outside the nine: KRE already −3.4% over 10 sessions (nine: −0.2% or better), KRE/QQQ ratio drawdown −8.5% (nine: −7.0% at worst), volatility falling (VIX 5-day −8.0) | **CHANGED** |

**Reading:** READS THE SAME on 1 and 2; **CHANGED on 3.** The defining measure has moved from see-saw to lockstep: on 10/22 the market was not in the state that preceded any of the nine joint declines; on 12/02 the correlation is in that state (69.9th percentile since 2006, 88.0th since 2024). It is not a warning by itself: lockstep is common, and the report's own Table S finds no early-warning read that beats chance by a usable margin. What still differs from the nine: in all nine, QQQ was near its high (worst −3.5%, per the 10/23 report) and KRE had not fallen over the prior 10 sessions (−0.2% or better); on 12/02 KRE has already fallen (12.2% under its 8/14 high close) and QQQ is 10.1% under its 9/24 close.

**Since 9/25 (48 sessions):** KRE −3.5%, QQQ −10.1%; opposite-direction days 56%; correlation range −0.36 to +0.71.

**Owners:** the KRE/QQQ joint-decline rule H4 is HENRY's; this re-run moves nothing of HENRY's. A packet tells HENRY the re-run's reading.

**What this does not show:** that a joint decline is coming; anything about banks.
