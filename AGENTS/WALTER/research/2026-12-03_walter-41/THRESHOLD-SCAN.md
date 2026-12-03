# THRESHOLD SCAN — walter-41 (Will's window), Thu 2026-12-03 midday re-run

Pulls: vendor 2026-12-03T17:09:54Z (12:09 ET; 5-minute bars, regular session in progress: intraday, NOT closes; futures bars to 11:55 ET; ^VIX bars on Cboe Chicago time, last 10:50 CT = 11:50 ET). FRED 17:09:59Z. Raw: scan-prices.txt, scan-fred.txt. Same partial row set as walter-e6's 10:44 ET scan (research/2026-12-03_walter-e6/THRESHOLD-SCAN.md); HANS, CREED, Boundary #8 not pulled (UNKNOWN).

| Row | Read (date, basis) | State |
|---|---|---|
| FILTER_SPEC bypass, KRE 1-day drop >3% intraday | session low 66.01 (09:45 ET) vs 68.45 close = -3.56%; last 66.96 (-2.18%) | CROSSED earlier; LATE FLASH SIG-W-20261203-010 already sent (walter-e6's 10:44 scan read -3.16% and did not flag it) |
| Safety net VIX +5 intraday or >30 | session high 21.87 (overnight) vs 18.38 = +3.49; last 18.66 | not met |
| RED-FT-06 VIX <16 s5 | VIXCLS 18.38 [12/02] | not near |
| REG-T-08 SOFR minus IORB >15 bp x3 | SOFR 3.99 [12/02] minus IORB 3.90 [12/03] = +9 bp | not met |
| RED-FT-05 claims >250K; REG-T-05 >300K | ICSA 181,000 [w/e 11/28] | not met |
| HY OAS rows (RED-FT-01/-02/-12, REG-T-03/-04) | 3.48 [12/02] | unchanged; still-true X1 reading suppressed in the intake lane |
| REG-T-01 KRE <60 close | 66.96 intraday; low 66.01 | not met; 10.3% above at last |
| REG-T-02 WAL <78 close | 66.75 intraday (-2.88%); low 65.87 | below 78; cycle 2 re-entry, REGINALD grades (unchanged from 10:44) |
| Brent Boundaries #1 >=120 x3, #2 <=75 x3 | BZG27 94.48 (-0.89%) [day session 11:55 ET, not a settle] | far from both |
| Cushing <20M | 25.023M [w/e 11/27] | above; next print 12/09 |

**Fires: none new. Near-trigger watches within 5%: none.** Context: CRWV 56.77 (+8.94%), NVDA 152.07 (+0.23%) during the Huang hearing; ZION low 59.45.
