# Threshold scan, walter-c7 boot (step 6c), Fri 2026-12-04
Reads: FORGE fetch.py 14:53:16Z, 15:00:00Z, 15:08:24Z (vendor, intraday, not closes); yfinance 1-minute bars 14:53:30Z (session high/low); FRED 14:54:56Z. RED scan view banner hash f0d31f15… matches canon FALSIFICATION_TRIGGERS.tsv.

| Row | Line | Reading (basis, time) | State |
|---|---|---|---|
| Bypass KRE intraday drop >3% | 3% below 12/3 close 67.02 = 65.01 | low 66.98 at 09:52 ET; 67.11 at 10:00 ET | no fire |
| Bypass WAL/ZION premarket gap >5% | | WAL open area 67.1 vs 66.32; ZION high 60.75 | no fire |
| Safety net VIX >30 or +5 intraday | 18.52 vendor / 18.46 VIXCLS 12/3 | high 21.53 (+3.07 vs VIXCLS), 19.74 at 10:00 ET | no fire |
| Safety net HY OAS +25 bp single session | FRED | ends 12/02 3.48; 12/03 not posted at 14:54:56Z | UNKNOWN |
| RED-FT-01/02/12, REG-T-03/04 (HY OAS) | | latest 12/02 3.48 (348 bp) | FT-02/REG-T-03/REG-T-04 fired states held (owner exits not met); FT-01 <280 and FT-12 <260 0-of-3 |
| RED-FT-05 claims >250K, REG-T-05 >300K | | ICSA w/e 11/28 181K | not met |
| RED-FT-06 VIX <16 | | VIXCLS 12/03 18.46 | un-fired, not re-armed (owner) |
| RED-FT-07 CCC >930 | | 12/02 13.46 = 1,346 bp | FIRING-BANKED (owner state) |
| RED-FT-09 5y5y >2.55 | | T5YIFR 12/03 2.11 | not met |
| RED-FT-03/04 Brent >130 / <75 (settle) | | BZG27 90.93 at 15:08Z (vendor, about 10 min behind, contract label UNKNOWN) | not met |
| REG-T-01 KRE <60 close | | 67.11 intraday | not met (11.8% above) |
| REG-T-02 WAL <78 close | | 66.24 intraday | inside the fired state since 2026-09-01 (exit WAL >=81.90 x3 not met); re-entry, no new fire |
| REG-T-08 SOFR-IORB >15 bp | | SOFR 12/03 3.93 - IORB 3.90 = 3 bp | not met |
| HANS-T-11 EURUSD <1.05 | | 1.08 at 15:08Z (vendor rounded) | not met; NEAR-TRIGGER WATCH (within 5%, about 3% above) |
| HANS-T-07 TTF | L1 >60, L2 >66 open; L3 re-fires >100 | TTFF27 79.57 (quote 71 min old) | no change |
| Boundary #3 Cushing <20M | | EIA 11/27 week 25.023M (12/2 release); next Wed 12/9 | not met |
| CREED, other HANS rows | monthly/event | no new print read this boot | not graded |
Payroll and UMich prints: no registered line in the four families keys on them (LABOR's own card grades payrolls).
