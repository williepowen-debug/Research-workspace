# THRESHOLD SCAN — walter-db boot, Wed 2026-12-02 (laptop, PROME prome-f5 launch)

Pulls: vendor prices 2026-12-02T05:13:17Z (00:13 ET; overnight, so equity rows are the 12/1 daily bars, provisional, and the futures rows belong to the 12/2 session); FRED 05:13:23Z. Raw: scan-prices.txt, scan-fred.txt. RED scan view banner sha256 8842d8d7a9460361… equals canon FALSIFICATION_TRIGGERS.tsv (checked at boot).

| Row | Instrument read (date) | State | Note |
|---|---|---|---|
| RED-FT-01 HY <280 s3 | HY 360 [11/30] | ARMED 0 of 3 | FRED 12/1 cell not yet published |
| RED-FT-02 HY >320 | 360 [11/30] | FIRED; exit <300 x3: 0 | |
| RED-FT-03 / -04 Brent | BZG27 95.09 vendor 12/2 session (not a settle); 12/1 wire settle 94.79 (BRENT, secondary) | ARMED, far | |
| RED-FT-05 claims >250 | ICSA 189K [w/e 11/21] | ARMED | next print Thu 12/3 |
| RED-FT-06 VIX | VIXCLS 21.96 [11/30]; ^VIX 19.26 12/1 vendor bar | UN-FIRED, not re-armed | |
| RED-FT-07 CCC >930 | 1,371 [11/30] | FIRING-BANKED; exit <930 x3: 0 | |
| RED-FT-08 core CPI | next print 12/10 | FIRED; exit <2.5 | no new data |
| RED-FT-09 5y5y >2.55 | T5YIFR 2.13 [11/30] | ARMED, not within 5% | |
| RED-FT-10 SKEW | ^SKEW 152.58 [12/1, vendor mirror, provisional; Cboe file not read] | FIRED; exit <140 x4: 0 | mirror cannot grade |
| RED-FT-11 30Y rally | DGS30 5.31 [11/30] | no precondition | yields rose 12/1 (^TNX 5.05 vendor) |
| RED-FT-12 HY <260 | 360 | ARMED | |
| REG-T-01 KRE <60 | 68.89 (12/1 bar) | UN-FIRED | 14.8% above |
| REG-T-02 WAL <78 | 69.35 (12/1 bar) | FIRED since 9/1 (owner); re-entry suppressed; exit >=81.90 x3: 0 | |
| REG-T-03 HY >320 | 360 | FIRED; exit <=300 x5: 0 | |
| REG-T-04 HY >350 | 360 [11/30] | FIRED 11/24; exit <=330 x5: 0 | |
| REG-T-05 claims >300 | 189K | UN-FIRED | |
| REG-T-06 FHLB | quarterly | no new print | |
| REG-T-07 Trepp office >15 | 11.87 [Nov] | UN-FIRED | |
| REG-T-08 SOFR-IORB >15 x3 | 4.03 - 3.90 = +13 bp [11/30]; IORB 3.90 [12/2] | UN-FIRED; not within 5% one-sided (needs >14.25) | SOFR for 12/1 at 08:00 ET today |
| CREED rows | no new print (T-01a FIRED stands; T-04 FIRED 11/30) | no new data | |
| HANS-T-07 TTF | TTFF27 83.00 [12/1 bar, stale] | L1, L2 open; L3 not re-fired | HANS grades |
| HANS-T-11 EURUSD | 1.09 (12/2 vendor) | NOT-MET | |
| HANS-T-05/06/09/10/13 | not pulled (HANS's TE basis) | UNKNOWN this scan | HANS last graded 11/30 |
| HANS-T-12 | uninstrumented | UNINSTRUMENTED | no clean-board credit |
| Boundary #3 Cushing <20M | 25.613M [w/e 11/20] | not met | EIA weekly 10:30 ET today |
| Boundary #1/#2 Brent | 95.09 vendor | not met | |
| Boundary #8 3:2:1 crack | RBF27 2.5497, HOF27 3.7653 (12/2 session, vendor), BZF27 unverified (stale last trade) | UNKNOWN | no settles read; months not all resolved |
| Boundary #5 | — | UNINSTRUMENTED | |

**Not a registry row but SAM's registered table row:** USD/JPY completed London-session close about 160.715 on 12/1 (SAM's grade); vendor 160.67 at 00:13 ET 12/2. Carded SIG-W-20261202-001.

**Safety net:** VIX 19.26 (not >30); HY narrowed 8 bp on 11/30; KRE -0.76% 12/1; no crossing. **Fires this scan: none. Near-trigger watches: none.**
