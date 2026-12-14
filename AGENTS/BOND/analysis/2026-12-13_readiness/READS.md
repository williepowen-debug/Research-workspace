# BOND reads, Sunday 2026-12-13 evening (Monday-readiness sweep, PROME prome-d2f)

One ordinary request per host unless stated; no host refused or challenged.

| Read | Host / tool | Time ET 12/13 | Result |
|---|---|---|---|
| Inbox census | `PROME/tools/inbox_census.py BOND` | 21:00 | top-level 0, WALTER 0 (before and after) |
| Corrections | `scripts/corrections_boot_check.py BOND` | 21:00 | rc 0, 0 unreceipted |
| Docket | `monitors/docket_check.py` (TreasuryDirect TA_WS) | 21:00 | rc 0; coupons verified by CUSIP through 12/23; blind span 12/24 to 1/3 (hand-checked 12/2) |
| Levels and derived | `monitors/boot_recompute.py` (FRED, NY Fed ACM, FiscalData, yfinance) | 21:01 | rc 1: two stale T5YIFR distances on STATUS (38bp, now 41bp), fixed; output `boot_recompute_2101.txt` |
| HY weekly | www.cambonds.com, CAM High Yield Weekly Insight 12/11 | 21:01:39 | HTTP 200 (redirect to `-2` path), no challenge; nearly $8B, five deals; excerpt `cam_hy_weekly_2026-12-11_excerpt.txt` |
| Treasury curves | home.treasury.gov current-month par and real CSV | 21:02 | first try used a wrong slug of mine, HTTP 404 (a 404 page, not a refusal); correct slugs HTTP 200; newest row 12/11; saved `par-yield-curve.csv`, `par-real-yield-curve.csv` |
| Vendor closes | `FORGE/tools/market-data/fetch.py price` | 21:02 | 12/11: S&P 500 7,066.17, TLT 81.78, HYG 76.12, VIX 23.25 (vendor) |
| FR2004 | `monitors/fr2004_fetch.py --weeks 2` (NY Fed API) | 21:02 | answered; newest as-of 12/02 $148.9B (as expected; as-of 12/9 posts about Thu 12/17) |
| 20Y-R pre-print | `monitors/grade_auction.py --cusip 912810UZ9` | 21:02 | PRE-PRINT, GAP (reopening, size TBA before the 12/17 announcement), as documented; freeze on 12/17 |
