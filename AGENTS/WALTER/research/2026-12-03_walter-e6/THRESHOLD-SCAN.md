# THRESHOLD SCAN — walter-e6 boot (step 6c), Thu 2026-12-03 intraday

Pulls: vendor 2026-12-03T15:44:07Z (10:44 ET, regular session in progress: equity figures are intraday, NOT closes; futures are about 10 minutes behind); FRED 15:44:19Z. Raw: scan-prices.txt, scan-fred.txt. Partial scan: the RED, REGINALD, CREED and HANS registries were not re-read row by row at this boot (carried from the walter-e5 scans of 12/02 to 12/03, research/2026-12-02_walter-e5/); rows below are the ones the scan read.

| Row | Read (date, basis) | State |
|---|---|---|
| Safety net VIX >30 or +5 intraday | ^VIX 19.32 (+5.11%, +0.94 points vs 18.38 close) [12/03 10:44 ET intraday]; high this session about 20.0 (pre-open read 20.06 at 09:24 ET) | not met |
| RED-FT-06 VIX <16 s5 | VIXCLS 18.38 [12/02] | not near |
| REG-T-08 SOFR minus IORB >15 bp x3 | SOFR 3.99 [12/02] minus IORB 3.90 = +9 bp | UN-FIRED, not within 5% |
| RED-FT-05 claims >250K; REG-T-05 >300K | ICSA 181,000 [w/e 11/28, first published 12/03] | not met; 69K and 119K away |
| RED-FT-01/-02/-12, REG-T-03/-04 (HY OAS) | HY OAS 3.48 [12/02] (from 3.51 on 12/01) | unchanged class; no new fire. Intake lane suppresses the still-true >280 X1-reading key (not a fresh onset) |
| REG-T-01 KRE <60 (regular-session close) | KRE 66.29 (-3.16%) [12/03 intraday] | not met; 6.29 (9.5%) above, not within 5%; graded on the close |
| REG-T-02 WAL <78 (regular-session close; exit WAL >=81.90 x3) | WAL 66.05 (-3.90%) [12/03 intraday] | below 78. Cycle 2 fired 2026-09-01 at 77.26 (REG_THRESHOLDS_FIRED_LOG); no exit row logged since, so a sub-78 close today is a RE-ENTRY inside the fired state, not a fire (STATE RULE). State is REGINALD's to grade at the instrument |
| RED-FT-03/-04, Boundary #1 (Brent >=120 x3) and #2 (<=75 x3) | Brent February BZG27 93.16 (-2.28%) [12/03 day session, not a settle] | far from both |
| ⚠️ Roll artifact | continuous BZ=F 90.59 (-4.97%) is on the March contract (BZH27 90.58); its change compares against the February close. Use BZG27 | MONTHS MISMATCHED on BZ=F; not gradable |
| CL WTI | CLF27 84.88 (-2.43%) [day session] | no WTI-keyed row near |
| Cushing <20M | 25.023M [w/e 11/27, EIA 12/02, card 20261202-017] | above the line; next print 12/09 |
| HANS, CREED rows | not re-pulled this boot | UNKNOWN this boot (carried from 12/02) |
| Boundary #8 Brent 3:2:1 | not pulled | UNKNOWN this boot |

**Fires: none. Near-trigger watches: none within 5%.** Position-facing context: KRE is down 3.2% intraday with no bank-specific cause found (card 20261203-001).
