# THRESHOLD SCAN — walter-77 boot 2 (after /clear), 2026-12-01

Pulls: vendor prices 21:44:53Z to 21:44:58Z (16:44 ET, after 16:15 ET, so these are provisional daily bars, not official closes); FRED 21:45:08Z to 21:45:17Z; SKEW, TTF, EURUSD 21:45:33Z; Cushing (EIA) about 21:46Z. Raw output: scan-prices.txt, scan-fred.txt, scan-other.txt. RED scan view banner sha256 8842d8d7… equals canon FALSIFICATION_TRIGGERS.tsv.

| Row | Instrument read (date) | State | Note |
|---|---|---|---|
| RED-FT-01 HY <280 s3 | HY 360 [11/30] | ARMED 0 of 3 | no FRED cell for 12/1 yet |
| RED-FT-02 HY >320 | 360 [11/30] | FIRED; exit <300 x3: 0 | |
| RED-FT-03 / -04 Brent | BZG27 94.50 vendor bar 12/1 (not a settle) | ARMED, far | |
| RED-FT-05 claims >250 | ICSA 189K [w/e 11/21] | ARMED | |
| RED-FT-06 VIX | VIXCLS 21.96 [11/30]; ^VIX 19.26 12/1 vendor | UN-FIRED, not re-armed | |
| RED-FT-07 CCC >930 | 1,371 [11/30] | FIRING-BANKED; exit <930 x3: 0 | |
| RED-FT-08 core CPI | next print 12/10 | FIRED; exit <2.5 | no new data |
| RED-FT-09 5y5y >2.55 | T5YIFR 2.13 [11/30] | ARMED, not within 5% | |
| RED-FT-10 SKEW | ^SKEW 148.46 [11/30, mirror, stale] | FIRED; exit <140 x4 | mirror cannot grade |
| RED-FT-11 30Y rally | DGS30 5.31 [11/30], 5.33 [11/27] | no precondition | yields rising (^TNX 5.05 12/1 vendor) |
| RED-FT-12 HY <260 | 360 | ARMED | |
| REG-T-01 KRE <60 | 68.89 (12/1 bar) | UN-FIRED | 14.8% above the line |
| REG-T-02 WAL <78 | 69.35 (12/1 bar) | FIRED since 9/1 (owner); re-entry suppressed; exit >=81.90 x3: 0 | REGINALD STATUS |
| REG-T-03 HY >320 | 360 | FIRED; exit <=300 x5: 0 | |
| REG-T-04 HY >350 | 360 [11/30] | FIRED 11/24; exit <=330 x5: run 0 | |
| REG-T-05 claims >300 | 189K | UN-FIRED | |
| REG-T-06 FHLB | quarterly | no new print | |
| REG-T-07 Trepp office >15 | 11.87 [Nov] | UN-FIRED | |
| REG-T-08 SOFR-IORB >15 x3 | 4.03 - 3.90 = +13 bp [11/30] | UN-FIRED; not within 5% one-sided (needs >14.25) | SOFR 12/1 due 08:00 ET 12/2 |
| CREED rows | Trepp graded today by CREED (T-01a FIRED stands, no exit clause) | no new data | |
| HANS-T-07 TTF | TTFF27 83.00 bar, 274 min old (frozen feed warning) | L1, L2 open; L3 not re-fired | HANS grades |
| HANS-T-11 EURUSD | 1.09 (12/1 bar) | NOT-MET | |
| HANS-T-05/06/09/10/13 (Bund, gilts, BTP, OAT) | not pulled (TE pages, HANS's registered basis) | UNKNOWN this scan | HANS last graded 11/30 |
| HANS-T-12 | uninstrumented | UNINSTRUMENTED | no credit toward a clean board |
| Boundary #3 Cushing <20M | 25.613M [w/e 11/20] | not met | EIA weekly Wed 12/02 |
| Boundary #1/#2 Brent | 94.50 vendor | not met | |
| Boundary #8 3:2:1 crack | not computed (no settles read) | UNKNOWN | |
| Boundary #5 | — | UNINSTRUMENTED | |

**Safety net:** VIX 19.26 (not >30, not +5); HY narrowed 8 bp on 11/30; KRE -0.76%; no crossing. **Fires this scan: none. Near-trigger watches: none.**

## Session-end scan addendum (closeout, written 2026-12-01T23:40:05Z)

New readings on registered rows since the boot pulls at 21:44Z to 21:46Z: **Brent February settled 94.79 (+4.81%)**, a wire settle relayed by BRENT (secondary, card 042). RED-FT-03 and -04 and Boundaries #1 and #2 stay far from their lines; no other registered instrument printed a new value in the session (FRED 12/1 cells, SOFR 12/1, EIA weekly and Cushing all post 12/2). USD/JPY 160.84 on the vendor's 12/1 daily bar (usdjpy.txt) is SAM's grade, not a RED, REGINALD, CREED or HANS row. **Fires: none. Near-trigger watches: none. Safety net: no crossing.** No re-pull at closeout (after hours, no new publication expected before 08:00 ET 12/2).
