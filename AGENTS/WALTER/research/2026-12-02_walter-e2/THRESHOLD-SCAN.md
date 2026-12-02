# THRESHOLD SCAN — walter-e2 boot, Wed 2026-12-02 (desktop, Will-launched, 5 minutes after the walter-b7 Tier 2 closeout)

Pulls: vendor 2026-12-02T18:40:39Z (13:40 ET, intraday, provisional, not closes); FRED 18:40:41Z. Raw: scan-prices.txt, scan-fred.txt, RESUMPTION-REFRESH.txt. RED scan view banner sha256 f0d31f15615f737c… equals canon FALSIFICATION_TRIGGERS.tsv (sha256sum at boot). Registries RED, REGINALD, CREED, HANS read whole; none changed since the walter-1e boot scan (git log since 12:00 ET empty).

| Row | Instrument read (date) | State | Note |
|---|---|---|---|
| RED-FT-01 / -12 HY <280 / <260 s3 | HY 351 [12/01, FRED, latest-revised pull] | ARMED 0 of 3 | |
| RED-FT-02 HY >320 | 351 [12/01] | FIRED; exit <300 x3: 0 | |
| RED-FT-03 / -04 Brent | BZG27 95.10 vendor intraday (contract identity UNKNOWN on probe; not a settle) | ARMED, far | |
| RED-FT-05 claims >250 | ICSA 189K [w/e 11/21] | ARMED | next print Thu 12/3 |
| RED-FT-06 VIX <16 s5 | VIXCLS 19.26 [12/01]; ^VIX 18.43 at 18:39Z | UN-FIRED, not re-armed; not within 5% | |
| RED-FT-07 CCC >930 | 1,353 [12/01] | FIRING-BANKED; exit <930 x3: 0 | |
| RED-FT-08 core CPI | next print 12/10 | FIRED; exit <2.5 | no new data |
| RED-FT-09 5y5y >2.55 | T5YIFR 2.13 [11/30] | ARMED, not within 5% | |
| RED-FT-10 SKEW | ^SKEW 152.58 [12/01, vendor mirror, stale] | FIRED; exit <140 x4: 0 | mirror cannot grade |
| RED-FT-11 30Y | DGS30 5.31 [11/30] | no precondition | |
| REG-T-01 KRE <60 | 68.83 intraday | UN-FIRED | 14.7% above |
| REG-T-02 WAL <78 | 69.19 intraday | FIRED since 9/1 (owner); re-entry suppressed; exit >=81.90 x3: 0 | |
| REG-T-03 / -04 HY >320 / >350 | 351 [12/01] | FIRED (10/19, 11/24); exits <=300 / <=330 x5 not met | 351 is a re-entry inside the fired state, not a fire |
| REG-T-05 claims >300 | 189K | UN-FIRED | |
| REG-T-06 / -07 | no new print | UN-FIRED | |
| REG-T-08 SOFR-IORB >15 x3 | SOFR 4.02 [12/01] - IORB 3.90 = +12 bp | UN-FIRED; not within 5% one-sided (needs >14.25) | SOFR 12/02 publishes 08:00 ET 12/3 |
| CREED rows | no new print | T-01a FIRED stands; T-04 FIRED 11/30 | owner record |
| HANS-T-07 TTF | TTFF27 87.44 (vendor, last trade 108 min old, feed may be frozen) | L1, L2 open; L3 not re-fired | HANS grades |
| HANS-T-11 EURUSD | 1.08 (vendor intraday) | NOT-MET | |
| HANS-T-05/06/09/10/13 | not pulled (HANS's basis) | UNKNOWN this scan | |
| HANS-T-12 | — | UNINSTRUMENTED | no clean-board credit |
| HANS-T-16 | EA core 2.4 [Nov flash] | below 2.5 watch | final 12/17 |
| Boundary #3 Cushing <20M | 25.023M [w/e 11/27, EIA 12/2] | not met | |
| Boundary #1/#2 Brent | 95.10 vendor intraday | not met | |
| Boundary #8 3:2:1 | no settles this scan | UNKNOWN | |
| Boundary #5 | — | UNINSTRUMENTED | |

**SAM's table row (not a registry row):** USD/JPY 160.78 (vendor, 18:40Z).

**Safety net / resumption refresh:** ^VIX 18.43 (1m range since 18:15Z 18.35 to 18.45; not >30, not +5); HY no new cell beyond 12/01; KRE -0.08%, WAL -0.23% (no gap-down). **Fires this scan: none. Near-trigger watches: none.**
