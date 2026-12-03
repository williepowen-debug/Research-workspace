# THRESHOLD SCAN — walter-e5 boot, Wed 2026-12-02 evening (Will-launched, desktop; written 2026-12-03T02:25:32Z)

Pulls: vendor 2026-12-03T02:22Z (21:22 ET; daily bars dated 12/02 are the regular-session closes, provisional; futures are evening next-session bars, not settles); FRED 02:22:41Z. Raw: scan-prices.txt, scan-fred.txt. RED scan view banner sha256 f0d31f15615f737c… equals canon FALSIFICATION_TRIGGERS.tsv (sha256sum at boot). Registries RED, REGINALD, CREED, HANS read at 6b (rows listed by header fields; CREED and HANS band_status/state cells read to 70 characters, unchanged since the 00:34Z closeout per git log).

| Row | Instrument read (date) | State | Note |
|---|---|---|---|
| RED-FT-01 / -12 HY <280 / <260 s3 | HY 351 [12/01, FRED] | ARMED 0 of 3 | no 12/02 cell yet |
| RED-FT-02 HY >320 | 351 [12/01] | FIRED; exit <300 x3: 0 | |
| RED-FT-03 / -04 Brent | BZG27 95.51 evening bar (not a settle) | ARMED, far | BZ=F 92.70 is the vendor's 'Brent Last Day Financial' continuous, a different product; not a move |
| RED-FT-05 claims >250 | ICSA 189K [w/e 11/21] | ARMED | next print Thu 12/3 08:30 ET |
| RED-FT-06 VIX <16 s5 | VIXCLS 19.26 [12/01]; ^VIX close 18.38 [12/02] | UN-FIRED, not re-armed; not within 5% | |
| RED-FT-07 CCC >930 | 1,353 [12/01] | FIRING-BANKED; exit <930 x3: 0 | |
| RED-FT-08 core CPI | next print 12/10 | FIRED; exit <2.5 | |
| RED-FT-09 5y5y >2.55 | T5YIFR 2.13 [12/02] | ARMED, not within 5% | |
| RED-FT-10 SKEW | not pulled | FIRED; exit <140 x4 (owner) | |
| RED-FT-11 30Y | DGS30 5.41 [12/01] | classifier, no new window graded | |
| REG-T-01 KRE <60 | 68.45 [12/02 close] | UN-FIRED, 14.1% above | |
| REG-T-02 WAL <78 | 68.73 [12/02 close] | FIRED since 9/1 (owner); re-entry suppressed; exit >=81.90 x3: 0 | |
| REG-T-03 / -04 HY >320 / >350 | 351 [12/01] | FIRED (10/19, 11/24); exits <=300 / <=330 x5 not met | |
| REG-T-05 claims >300 | 189K | UN-FIRED | |
| REG-T-06 / -07 | no new print | UN-FIRED | |
| REG-T-08 SOFR-IORB >15 x3 | SOFR 4.02 [12/01] - IORB 3.90 = +12 bp | UN-FIRED; not within 5% one-sided | SOFR 12/02 publishes 08:00 ET 12/3 |
| CREED rows | no new print | T-01a FIRED stands; T-04 FIRED 11/30 | owner record |
| HANS rows | not pulled on HANS's bases | UNKNOWN this scan | T-12 UNINSTRUMENTED, no clean-board credit |
| Boundary #3 Cushing <20M | 25.023M [w/e 11/27, EIA 12/2] | not met | next print 12/9 |
| Boundary #1/#2 Brent | 95.51 evening bar | not met | |
| Boundary #8 3:2:1 | no settles this scan | UNKNOWN | |
| Boundary #5 | — | UNINSTRUMENTED | |

**Safety net:** outside market hours (21:22 ET), so the resumption refresh is not required; closes read anyway: ^VIX 18.38, S&P 7,401.26 [12/02], ES=F evening 7,416.75. No crossing. **Fires this scan: none. Near-trigger watches: none.**
