# THRESHOLD SCAN — walter-41 boot 2 (Will's window, after /clear), Thu 2026-12-03 boot

Pulls: vendor 2026-12-03T19:35:56Z (14:35 ET; 5-minute bars, regular session in progress: intraday, NOT closes; ^VIX on Cboe Chicago time, last 13:20 CT = 14:20 ET; futures bars to 14:25 ET; TTFF27 last bar 10:20 ET, stale). FRED same pull. Named Feb-27 crack legs pulled after. Raw: scan-prices.txt. Registries read this boot: RED scan view (banner sha256 f0d31f15… matches canon), REGINALD THRESHOLDS.tsv whole, CREED and HANS rows (state columns), WALTER fired logs. Written 2026-12-03T19:39:04Z.

| Row | Read (date, basis) | State |
|---|---|---|
| FILTER_SPEC bypass, KRE 1-day drop >3% intraday | session low 66.01 vs 68.45 = -3.56%; last 67.00 (-2.11%) | CROSSED 09:32 ET; LATE FLASH SIG-W-20261203-010 already sent; no new event |
| Safety net VIX +5 intraday or >30 | session high 21.87 (overnight) vs 18.38 = +3.49; last 18.66 (14:20 ET) | not met |
| RED-FT-06 VIX <16 s5 | VIXCLS 18.38 [12/02] | UN-FIRED, not near |
| RED-FT-01/-12 HY <280 / <260; RED-FT-02 >320 | HY OAS 3.48 [12/02], 3.51 [12/01], 3.60 [11/30] | FT-02 inside fired state (exit <300 x3, 0 of 3); FT-01/-12 far |
| REG-T-03 >320 x3 / REG-T-04 >350 x3 | 348 [12/02] | both inside fired states (T-04 fired 11/24 at 363, exit <=330 x5); 348 is a re-entry, not a fire |
| RED-FT-07 CCC >930 | 13.46 = 1,346 bp [12/02] | FIRING-BANKED, unchanged |
| RED-FT-09 5y5y >2.55 x5 | T5YIFR 2.13 [12/02] | not near |
| RED-FT-10 SKEW >=150 (exit <140 x4) | ^SKEW pull EMPTY | UNKNOWN today |
| REG-T-08 SOFR-IORB >15 bp x3 | 3.99 [12/02] - 3.90 = +9 bp | not met |
| RED-FT-05 claims >250K; REG-T-05 >300K | ICSA 181,000 [w/e 11/28] | not met |
| REG-T-01 KRE <60 close | 67.00 intraday, low 66.01 | not met (11.7% above at last) |
| REG-T-02 WAL <78 close | 66.68 intraday (-2.98%), low 65.87 | below 78, cycle-2 re-entry; REGINALD grades |
| Brent #1 >=120 x3, #2 <=75 x3; RED-FT-03/-04 | BZG27 93.08 intraday (-2.36%) [14:25 ET, not a settle] | far |
| Boundary #8 Brent 3:2:1 >$50 x3 (G27 matched: BZG27/RBG27/HOG27) | vendor daily bars, not settles: 12/02 = $29.08; 12/03 intraday = $27.53 | far; months matched (G27 all legs) |
| Cushing <20M | 25.023M [w/e 11/27] | above; next print 12/09 |
| HANS-T-11 EURUSD <1.05 watch | 1.0823 at 19:35Z (intraday, not a close), low 1.0811 | **NEAR-TRIGGER WATCH: 3.1% above the line** (HANS last graded 1.0972 [11/27]); not an auto-fire |
| HANS-T-07 TTF L1 >60 / L2 >66 open; L3 re-fires >100 | TTFF27 81.64 (10:20 ET bar, -6.73%, stale, not a close) | L1/L2 open, L3 not near |
| HANS-T-05/-06/-09/-10/-13 (Bund, gilts, BTP, OAT) and -08 gas storage | not pulled (TradingEconomics / AGSI, HANS's basis) | UNKNOWN today; HANS last graded 11/27 to 12/02 |
| CREED rows | monthly/quarterly/qualitative; last owner grades 11/25 to 12/01 | no scheduled print elapsed today |

**Fires: none new. Near-trigger watch: HANS-T-11 EURUSD 1.0823 vs <1.05 (intraday).** Context: S&P 7,392.25 (-0.12%), CRWV 54.86 (+5.28%), NVDA 149.21 (-1.65%), OZK 46.67 (-1.54%), ZION 60.17 (-2.32%).
