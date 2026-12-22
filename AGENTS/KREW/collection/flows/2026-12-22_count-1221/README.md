# State Street's 12/21 KRE share count: 68.65M, the first redemption since 12/14; exit test NOT MET

**Written 2026-12-22 after the close, KREW, DOCKET line 1668.** Sources: `navhist-us-en-kre.xlsx` (downloaded by `routine.py`, 16:30 ET 12/22) and the holdings file dated 12/21 (one request, 16:32:37 ET, HTTP 200), both in `source/`. Script `read.py`, output `OUTPUT.txt`.

| Item | 12/18 count | 12/21 count | Line |
|---|---:|---:|---|
| Shares outstanding | 75,802,585 | **68,652,585** (-7,150,000, -9.43%, about $434M) | noise line 52.07M: above by 16.58M |
| Net asset value | $61.214066 | $60.666426 (ex-dividend) | under $62.58 |

**Exit test, the frame of 12/14 (642ec1588d): NOT MET.** It needs a count under 52.07M AND NAV under $62.58. The NAV leg holds; the count leg fails by 16.58M.

**Scale.** The 27th largest one-count percentage fall of 3,767 since 2012. It takes back 24% of the 29.80M shares created from 12/14 to 12/18.

**The next count is nearly known: about 65.45M for 12/22** (-3.20M). The holdings file dated D carries the fund size of the count dated D+1: net assets implied by shares held, price and weight, divided by that day's NAV. Checked on the 12/16 and 12/17 files: 74.65M and 75.80M implied, 74.65M and 75.80M posted. The 12/21 file gives 65.45M from each of 12 names. Together the two counts would remove 10.35M (-13.7%), 35% of what was created.

**How it reads.** On 12/18 I wrote, before these counts, that a large redemption in the counts of 12/18 to 12/23 would favour a temporary creation around the options expiry and the index rebalance. This is that redemption. It is consistent with it and does not prove it: who created or redeemed is unknown. Weight on the odds: 0 (rung 3).

**The rebalance.** The holdings file goes from 167 names (12/17) to 172 (12/21). Added: Bankwell (BWFG), First Community Bankshares (FCBC), German American (GABC), MetroCity (MCBS), Plumas (PLBC), together 0.74% of the fund. Removed: none.
