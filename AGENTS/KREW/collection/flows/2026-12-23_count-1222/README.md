# State Street's 12/22 KRE share count: 65.45M, the second redemption in a row; exit test NOT MET

**Written 2026-12-23 16:38 ET, KREW, DOCKET line 1668.** Sources: `navhist-us-en-kre.xlsx` (downloaded by `routine.py`, 16:33 ET 12/23) and the holdings file dated 12/22 (one request, 16:34 ET, HTTP 200), both in `source/`. Script `read.py`, output `OUTPUT.txt`.

| Item | 12/21 count | 12/22 count | Line |
|---|---:|---:|---|
| Shares outstanding | 68,652,585 | **65,452,585** (-3,200,000, -4.66%, about $194M) | noise line 52.07M: above by 13.38M |
| Net asset value | $60.666426 | $60.617521 | under $62.58 |

**Exit test, the frame of 12/14 (642ec1588d): NOT MET.** The NAV leg holds; the count leg fails by 13.38M.

**Yesterday's implied figure was right:** 65.45M implied, 65,452,585 posted.

**The next count: about 60.2M for 12/23** (about -5.25M). Yahoo has dropped its 12/22 bars, so the usual price method had 0 of 12 names. Two other routes agree:
- Shares held per name, 12/22 file over 12/21 file: median 0.9196 across 172 names (range 0.9192 to 0.9202), times 65.45M = 60.19M.
- Western Alliance: 650,265 shares at $62.27 (Nasdaq's 12/22 close, read by REGINALD) at a 1.109573% weight, over NAV $60.6175 = 60.20M.

**Against the 29.80M created 12/14 to 12/18:** 10.35M has gone back (35%); 15.6M (52%) if the next count is as implied. Weight on the odds: 0 (rung 3). Who redeemed is unknown.
