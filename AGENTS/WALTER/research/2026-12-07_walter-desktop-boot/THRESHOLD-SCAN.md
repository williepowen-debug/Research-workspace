# WALTER step 6c threshold scan, Mon 2026-12-07 (desktop boot, Claude Code Opus 5.5)

Written 2026-12-07T14:32:41Z. Readings: fetch.py price pull 14:26:03Z (pre-open), FRED pull 14:26:20Z, yfinance one-minute bars 14:26:57Z (pre-open) and 14:31:11Z (first minute after the 09:30 ET open). Raw: scan-prices.txt, scan-fred.txt, open-read.txt in this folder.

**Result: no registered row and no safety net fired. HY OAS for 12/04 is still not on FRED at 14:26:20Z: the single-session +25 bp net for 12/04 stays UNKNOWN. One near-trigger watch carried (EURUSD vs HANS-T-11), now a little further away.**

| Reading | Value | Observation, basis | Line | State |
|---|---|---|---|---|
| ICE BofA HY OAS | 3.48 | 12/03, FRED | +25 bp one session; RED-FT-02 / REG-T-03 / REG-T-04 exits | 12/04 NOT POSTED: UNKNOWN. Fired states FT-02, REG-T-03, REG-T-04 stand (348 above every exit) |
| CCC OAS | 13.50 | 12/03, FRED | RED-FT-07 >930 | FIRING-BANKED (owner state), no new event |
| VIX | 22.67 last, high 22.91, low 21.33 | 12/07 vendor bars to 08:16 ET (index session bars, pre-open quotes); VIXCLS 18.46 [12/03] | >30, or +5 intraday | +1.24 at the high vs 21.67 [12/04 vendor close]: not reached |
| S&P 500 | 7,238.35 (-0.80%) | 12/07 09:31 ET vendor one-minute bar | none registered here | read only |
| KRE | 67.12 (+0.52%) | 12/07 09:30 ET first bar; premarket 66.84 | intraday drop >3%; REG-T-01 <60 | not reached |
| WAL | 66.54 (+0.67%); premarket 67.62 (+2.30%) | 12/07 | premarket gap-down >5%; REG-T-02 | no gap-down; inside REG-T-02's fired state (since 2026-09-01), no new fire |
| ZION | 60.23 (+0.35%); premarket 60.67 | 12/07 | premarket gap-down >5% | not reached |
| EURUSD | 1.09 (vendor two-decimal display), +0.49% | 12/07 14:26Z | HANS-T-11 <1.05 | about 3.7% above: near-trigger watch carried, moving away |
| USDJPY | 160.43 | 12/07 14:26Z | SAM intervention leg (owner) | read only; SAM owns |
| Brent Feb-27 (BZG27) | 92.22 | 12/07 09:16 ET vendor bar, about 10 min delayed, contract identity UNRESOLVED by the probe (name cut) | RED-FT-03 >130, FT-04 <75 | not near |
| WTI Jan-27 (CLF27) | 83.33 | 12/07 09:16 ET vendor | none near | read only |
| TTF Jan-27 (TTFF27, the named front from 12/01) | 76.35 (-4.80%) | 12/07 08:25 ET vendor bar, flagged possibly frozen (61 min old at fetch) | HANS-T-07 L1 >60 / L2 >66 / L3 >100 | L1 and L2 open (owner), L3 not near |
| SOFR minus IORB | 1 bp (3.91 [12/04] minus 3.90) | FRED | REG-T-08 >15 | not fired |
| T5YIFR | 2.10 | 12/04, FRED | RED-FT-09 >2.55 | not fired |
| Initial claims | 181K | week ended 11/28, FRED | RED-FT-05 >250, REG-T-05 >300 | not fired; next Thu 12/10 |
| Cushing stocks | 25.02M bbl | week ended 11/27 (EIA via FORGE, prior read) | <20M | not fired; not re-read (no new EIA print since; next Wed 12/9) |

Registries read at 6b this boot: RED scan view 12 rows (banner sha256 f0d31f15... matches FALSIFICATION_TRIGGERS.tsv), REGINALD 8 rows whole, CREED 11 rows (state cells read; monthly and quarterly, nothing gradable today), HANS 17 rows (rotated 12/05 by HANS; HANS-T-12 UNINSTRUMENTED, not counted). Fired logs: WALTER's two read at the tail (last four rows each), CREED's and HANS's at the tail; nothing fired, so no suppression question arose. Limit: fired logs not read whole.

Not graded: CREED rows and the monthly or event-driven HANS rows (no new print); HANS daily rows (Bund, gilts, BTP, OAT) not pulled by WALTER today (owner reads TE).
