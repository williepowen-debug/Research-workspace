# WALTER step 6c threshold scan, Tue 2026-12-08 (desktop boot walter-27, Claude Code Opus 5.5)

Readings: vendor yfinance daily and five-minute bars pulled 2026-12-08T14:15:16Z (scan-prices.txt, pre-open); FRED via fetch.py 14:15:24Z (scan-fred.txt); one-minute bars 14:18:09Z (open-read.txt, pre-open). Registries: no commit to RED, REGINALD, CREED or HANS registries or WALTER's fired logs since the 12/07 desktop boot read (git log since 2026-12-07 08:00); RED scan banner sha256 f0d31f15... matches FALSIFICATION_TRIGGERS.tsv; rows counted RED 12, REGINALD 8, CREED 11, HANS 17 (HANS-T-12 UNINSTRUMENTED, not counted).

**Result: no registered row and no safety net fired. HY OAS for 12/07 not yet on FRED: the +25 bp one-session net for 12/07 stays UNKNOWN.**

| Reading | Value | Basis | Line | State |
|---|---|---|---|---|
| VIX | 22.65 at 09:03 ET (high 22.74, low 21.87) | vendor, pre-open index bars; prior close 23.26 (12/7 vendor) | >30 or +5 intraday | not reached |
| S&P 500 futures (ES) | 7,246 at 09:05 ET | vendor; cash S&P last 7,222.54 (12/7) | none | read only |
| KRE | 65.83 pre-market 08:17 ET (+0.2% vs 65.72) | vendor | drop >3%; REG-T-01 <60 | not reached |
| WAL | 63.55 pre-market 08:48 ET (-1.5% vs 64.52) | vendor | premarket gap-down >5%; REG-T-02 <78 | no gap-down; inside REG-T-02 fired state (since 2026-09-01), no new fire |
| ZION | 59.23 (04:55 ET, stale) vs 59.21 | vendor | gap-down >5% | not reached |
| HY OAS | 3.55 [12/04] | FRED; 12/07 not posted at 14:15Z | +25 bp; FT-02, REG-T-03/04 | UNKNOWN for 12/07; fired states stand (355 above every exit) |
| CCC OAS | 13.58 [12/04] | FRED | FT-07 >930 | FIRING-BANKED (owner state), no new event |
| SOFR minus IORB | 1 bp (3.91 [12/07] minus 3.90) | FRED | REG-T-08 >15 | not fired |
| T5YIFR | 2.13 [12/07] | FRED | FT-09 >2.55 | not fired |
| VIXCLS | 21.67 [12/04] | FRED | FT-06 <16 | not fired |
| Initial claims | 181K [w/e 11/28] | FRED | FT-05 >250, REG-T-05 >300 | not fired; next Thu 12/10 |
| EURUSD | 1.086 at 09:15 ET | vendor | HANS-T-11 <1.05 | about 3.4% above: near-trigger watch carried |
| USDJPY | 160.7 | vendor | SAM's | read only |
| Brent BZG27 / WTI CLF27 | 90.24 / 81.89 at 09:05 ET | vendor, named contracts, identity not probed | FT-03 >130, FT-04 <75 | not near |
| TTF TTFF27 | 75.57 (12/7 11:50 ET, stale) | vendor | HANS-T-07 L1/L2 open (owner), L3 >100 | not near |
| Cushing | 25.02M bbl [w/e 11/27] | prior read | <20M | not re-read; EIA Wed 12/9 |
