# BOND reads, Thursday 2026-12-10 (PROME due-row wake, D:L1500)

Each stamp below is from `date` in the same command as the read.

| Read (ET) | Source | Result |
|---|---|---|
| 13:19:01 | `grade_auction.py --cusip 912810UY2 --frozen-bars registry/auction_bars/2026-12-10_912810UY2.json` (.venv) | REGISTERED CLEAN: indirect 70.78 vs I' 63.89 (+6.89pp), dealer 8.13 (max 14.74), direct 21.09, BTC 2.57 (min 2.30), high yield 5.300. `grade_912810UY2.txt` |
| 13:19:11 | TreasuryDirect TA_WS `securities/search?cusip=912810UY2` (record updatedTimestamp 2026-12-10T13:03:24) | Competitive awarded $21.969B: indirect $15.551B (70.78%), direct $4.633B (21.09%), dealers $1.786B (8.13%); tendered $56.545B, BTC 2.574; high yield 5.300, price 101.109583, coupon 5.375. BOND's own arithmetic matches the grader. `ta_ws_912810UY2.json` |
| 13:19:27 | NY Fed FR2004 via `monitors/fr2004_fetch.py` | Newest as-of 11/25 (long end $153.8B). As-of 12/02 NOT POSTED. Re-read after the usual Thursday 16:15 ET release. |
| 13:19:33 | FRED WMTSECL1; federalreserve.gov `releases/h41/current/` (HTTP 200) | Custody newest 12/02 $2,528.067B; H.4.1 current page is the 12/03 release. As-of 12/09 NOT POSTED (release 16:30 ET). |
| 13:19:42 | federalreserve.gov `monetary20261209a.htm` (HTTP 200) | "raise the target range for the federal funds rate by 1/4 percentage point to 4 to 4-1/4 percent", 12-0 vote. VERIFIED at the primary. |
| 13:19:46-53 | `FORGE/tools/market-data/fetch.py` (vendor, intraday, not a close) | ^FVX 4.77, ^TNX 4.92, ^TYX 5.30 (yield quotes), TLT $81.51 (+0.55%). Intraday 12/10 session. |

No tail is computed: Treasury publishes no when-issued yield. The vendor 30-year near 5.30 at 13:19 ET is a vendor intraday yield after the auction, not a when-issued, and grades nothing.
