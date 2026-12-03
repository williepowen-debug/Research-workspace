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

## Closing read, 2026-12-03 16:10 ET (21:10Z), on PROME prome-58's relay of Will's 16:09 ET word

Basis: vendor (yfinance) daily bars for 12/03 pulled 16:10 ET, after the 16:00 ET cash close; vendor closes, not the exchanges' official prints. Raw: close-read.txt. Cboe's own VIX_History.csv still ends at 12/02 (18.38) at 16:10 ET. FRED HY OAS ends at 12/02 (3.48); the 12/03 value publishes next business morning.

| Trigger (FILTER_SPEC Pre-Gate, ROUTING_OVERLAYS safety net) | Close and session extreme | State |
|---|---|---|
| KRE 1-day drop >3% intraday | close 66.99 (-2.13% vs 68.45); session low 66.01 (-3.56%, 09:45 ET) | CROSSED in the morning; LATE FLASH 010 sent; nothing new at the close |
| VIX >30 or +5 intraday | close 18.52 (vendor; +0.14); high 21.87 (+3.49 vs 18.38) | not met; Cboe official 12/03 row not yet posted |
| HY OAS +25 bp single session | 12/03 not published (12/02 3.48) | UNKNOWN until FRED posts 12/03 (12/04 morning) |
| WAL or ZION premarket gap-down >5% on an earnings miss | no earnings event; closes WAL 66.32 (-3.51%), ZION 60.10 (-2.44%) | not applicable |
| Iran kinetic interdiction of a US naval vessel | no new item in this window's intake (not a fresh sweep) | not found by my search |
| Held-position liquidity drop (bid-ask) | not measured | UNKNOWN (no spread feed) |
| Correlation break | not run | UNKNOWN |
| Will explicit FLASH flag | none | not met |

Registered close-basis rows: REG-T-01 KRE <60 close: 66.99, 11.6% above, not met. REG-T-02 WAL <78 close: 66.32, re-entry inside cycle 2, not a new fire (REGINALD grades; its own close read 16:30 ET). HANS-T-11 EURUSD <1.05: 1.0819 at 21:09Z (low 1.0811), 3.0% above, near-trigger watch carried, not a fire. Brent BZG27 92.78 is a bar read after the 14:30 ET evening open, not a settle; far from either line. S&P 500 7,405.98 (+0.06%).

**Fires at the close: none. No card.**

**Addendum 2026-12-03T22:41:39Z (additive; the table above is unchanged):** the vendor revised KRE's 12/03 close from 66.99 (read 16:10 ET) to **67.02** (re-pulled 17:4x ET; flagged by HENRY henry-82). Change -2.09% (not -2.13%); REG-T-01 margin 11.7% (not 11.6%). No state changes: no fire either way. My 16:1x ET message to PROME carried 66.99.
