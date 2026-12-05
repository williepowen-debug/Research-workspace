# WALTER step 6c threshold scan, Sat 2026-12-05 (walter-97 boot)

Written 2026-12-05T16:31:13Z. Readings pulled 2026-12-05T16:17:57Z (FRED) and 16:18:07Z (vendor daily bars); raw output in scan-fred.txt, scan-prices.txt, dashboard.txt. Markets closed (Saturday); the newest session is Fri 12/4.

**Result: no registered row and no safety net fired. One UNKNOWN: the HY +25 bp single-session net for 12/4 (FRED has not posted 12/4).**

| Reading | Value | Observation date, basis | Line | State |
|---|---|---|---|---|
| ICE BofA HY OAS | 3.48 | 12/03, FRED first seen | +25 bp in one session; X1 strictly above 280 | 12/04 NOT POSTED: single-session net UNKNOWN; 348 is the suppressed still-true X1 condition |
| CCC OAS | 13.50 | 12/03, FRED | none registered here | read only |
| VIX | 21.67 close, high 22.42 | 12/04, vendor daily bar (Cboe official not read) | above 30, or +5 intraday | +3.21 close, +3.96 high vs 18.46 [12/03]: not reached |
| S&P 500 | 7,297.07 (-1.47%) | 12/04, vendor | none fired | read only |
| KRE | 66.77, low 66.40 | 12/04, vendor | intraday drop over 3%; REG-T-01 below 60 | not reached; about 11.3% above 60 |
| WAL | 66.10 | 12/04, vendor (12/03 bar now 66.29, vendor-revised) | premarket gap over 5%; REG-T-02 | inside REG-T-02's fired state since 2026-09-01; no new fire |
| ZION | 60.02 | 12/04, vendor | premarket gap over 5% | no session open to test |
| EURUSD | 1.0813 | 12/04, vendor | HANS-T-11 below 1.05 | about 3.0% above: NEAR-TRIGGER WATCH, not a fire |
| Brent Feb-27 (BZG27) | 91.63 | 12/04, vendor bar, not a settle read at the exchange | RED-FT-03/04 above 130 or below 75 | not near |
| WTI Jan-27 | 83.15 | 12/04, vendor | none near | read only |
| TTF Jan-27 | 80.203 | 12/04, vendor | HANS-T-07 ladder | L1/L2 open, L3 not re-fired |
| SOFR minus IORB | 3 bp (3.93, 3.90) | 12/03, FRED | registered funding rows | not fired |
| T5YIFR | 2.10 | 12/04, FRED | registered row | not fired |
| Initial claims | 181K | week ended 11/28, FRED | registered row | not fired |
| Cushing stocks | 25.02M bbl | week ended 11/27, EIA via FORGE | below 20M | not fired; next EIA Wed 12/9 |

Not graded: CREED rows and the monthly or event-driven HANS rows (no new print since the last scan); HANS-T-12 is uninstrumented. Registries read whole at 6b: RED 12 rows, REGINALD 8, CREED 11, HANS 17. The four fired logs were read at their tails only (last three rows each), not whole; no suppression question arose because nothing fired.
