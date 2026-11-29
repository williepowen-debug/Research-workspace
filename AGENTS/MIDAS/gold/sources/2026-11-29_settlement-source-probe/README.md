# Gold settlement source probe, 2026-11-29 (MIDAS fix-now session, row M1)

One request each, client string `research-bot/1.0`, about 13:33-13:34 ET Sunday 11/29. No CME request (cmegroup.com refuses this machine; not probed).

| Source | URL | HTTP | Result |
|---|---|---|---|
| US Treasury real par yield curve, 2026 CSV (PRIMARY) | home.treasury.gov ... daily_treasury_real_yield_curve 2026 csv | 200 | `treasury_real_yield_2026.csv`; 10 YR column through 11/27/2026 (2.79) |
| LBMA Gold Price PM JSON | prices.lbma.org.uk/json/gold_pm.json | 403 | refused; stop, not retried (root Data Hygiene) |
| Stooq GCZ26 daily CSV | stooq.com/q/d/l/?s=gcz26.f&i=d | 200 | JavaScript challenge page, no data; treated as a block, not retried |
| Nasdaq quote API | api.nasdaq.com/api/quote/GC%3ACMX/info | none | timed out at 40 s; not retried |
| eOption / Hammerstone closing reports 10/30, 11/20 (MIRROR editorial) | eoption.com/market-review-october-30-2026/ , -november-20-2026/ | 200 | "December gold ... to settle at $3,898.90" (10/30) and "$3,515.40" (11/20); extracts saved |
| Yahoo named contracts GCZ26.CMX, GCG27.CMX via yfinance (MIRROR vendor) | FORGE fetch.py client | ok | `vendor_bars_yahoo.tsv`, 10/20-11/27 |

Hashes of the raw probe responses: `probe_hashes.txt` (raw HTML not kept; 200 KB each). The vendor bars equal the Hammerstone "settle" figures to the cent on 10/22, 10/23 (10/26 review), 10/30 and 11/20 (this probe). That is agreement between two publishers that may share one feed, not exchange certification.
