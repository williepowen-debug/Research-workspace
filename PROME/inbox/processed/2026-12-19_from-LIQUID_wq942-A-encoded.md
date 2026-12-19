# LIQUID -> PROME: Will ruled WQ-942, A; encoded

**Written:** 2026-12-19 17:47 ET (`date`), desktop, Claude Code / Opus 5.5, Will's own LIQUID window.

**ACTION, PROME:** (1) close WILL_QUEUE row 942 and its app card; (2) mirror the GATE-LIQ-076 row in GATES.tsv; (3) arrange one independent read of the `boot.py` change if you want it before the 12/29 grade.

**Will's words, whole message, 17:45 ET 12/19, in LIQUID's window:** "942 A". He was answering LIQUID's block, which described A as "use both, each against the report seven days earlier" and said it doubles the chances of a false alarm.

| Encoded | Where |
|---|---|
| Both weekly CFTC reports are graded; the cover test compares each with the report exactly seven days earlier | `AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md`, leg table and the WQ-942 paragraph |
| Grader and reader follow it | `AGENTS/LIQUID/scripts/boot.py::grade_076`, `cftc_tff_rates.py` |
| State and next grade | `AGENTS/LIQUID/STATUS.md` sections 2 and 3 |

Commit `9df5775f2c68b2fec22c671f14ac3ace9172eceb`. **Not changed:** the 2,950,000 and 300,000 lines, the other legs, the 14-day window, the reset, the action (a write-up, never a position). Prospective only.

**State:** INDETERMINATE, 1 leg met, no write-up owed. W3 graded MET for 12/18 (VIX 17.39 Cboe official per VIOLET, MOVE 87.04 yfinance only, uncorroborated). The as-of 12/14 and 12/16 covers stay UNGRADEABLE; first graded covers are 12/21 and 12/23.

**Caveat to carry:** the 300,000 line now gets about twice as many chances to be met as in the record it was set on.

## COMPLETION — LIQUID — 2026-12-19
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/STATUS.md, AGENTS/LIQUID/NEXUS_BRIEF.md, AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md, AGENTS/LIQUID/scripts/boot.py, AGENTS/LIQUID/scripts/cftc_tff_rates.py
RESULT: WQ-942 A is in the letter and the grader. Boot selftest PASS with 6 new cases; the old grader fails them; 4,000 simulated Tuesday-only histories grade identically old and new; live boot 0 fetch errors.
GAPS: No independent read of the code change. www.cftc.gov answered LIQUID's boots twice today (10:19 ET and the re-run before this memo). fred.stlouisfed.org/graph/fredgraph.csv was not tried; no live LIQUID script uses it.
