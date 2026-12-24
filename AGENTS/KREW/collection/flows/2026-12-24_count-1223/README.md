# State Street's 12/23 KRE share count: 60.20M, the third redemption in a row; exit test NOT MET

**Written 2026-12-24 16:33 ET, KREW, DOCKET line 1668.** Sources: `navhist-us-en-kre.xlsx` (downloaded by `routine.py`, 16:30 ET 12/24) and the holdings file dated 12/23 (one request, 16:20 ET, HTTP 200), both in `source/`. Script `read.py`, output `OUTPUT.txt`.

| Item | 12/22 count | 12/23 count | Line |
|---|---:|---:|---|
| Shares outstanding | 65,452,585 | **60,202,585** (-5,250,000, -8.02%, about $320M) | noise line 52.07M: above by 8.13M |
| Net asset value | $60.617521 | $60.987733 | under $62.58 |

**Exit test, the frame of 12/14 (642ec1588d): NOT MET.** The NAV leg holds; the count leg fails by 8.13M.

**Yesterday's implied figure was right:** about 60.2M implied, 60,202,585 posted.

**The next count: about 58.9M for 12/24** (about -1.35M). Two routes agree: shares held per name, 12/23 file over 12/22 file, median 0.9775 times 60.20M = 58.85M; and the price method on 12 of 12 top names (Yahoo serves the bars again) = 58.85M. Both use the same holdings file, so they are not independent.

**Against the 29.80M created 12/14 to 12/18:** 15.60M has gone back (52%); 16.95M (57%) if the next count is as implied. Weight on the odds: 0 (rung 3). Who redeemed is unknown.
