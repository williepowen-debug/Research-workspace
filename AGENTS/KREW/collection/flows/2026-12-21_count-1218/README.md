# State Street's 12/18 KRE share count: 75.80M, inside the range fixed 12/18; exit test NOT MET

**Written 2026-12-21 16:33 ET (`date`), KREW, DOCKET line 1668.** Source: State Street `navhist-us-en-kre.xlsx`, downloaded by `routine.py` at 16:31 ET 12/21 (copy in `source/`, sha256 printed in this session's log). Its last row is dated 18-Dec-2026.

| Item | 12/17 count | 12/18 count | Line |
|---|---:|---:|---|
| Shares outstanding | 74,652,585 | **75,802,585** (+1,150,000, +1.5%) | refill line 54.75M: above by 21.05M |
| Net asset value | $61.256569 | $61.214066 | under $62.58 |

**Against the expectation fixed 12/18 (75.1M to 76.5M, about 85%): INSIDE**, 0.00M from the 75.8M the 12/17 holdings file implied (five of five pairs for the timing reading).

**Exit test, the frame of 12/14 (642ec1588d): NOT MET.** It needs a count under 52.07M AND NAV under $62.58. The NAV leg holds; the count leg fails by 23.73M. The 12/15 MET call stays in the record as written.

**Scale:** +29.80M shares in four counts from the 12/14 low of 46.00M. No redemption yet after the 12/18 expiry and rebalance; the forward view of 12/18 (the 12/23 count below the 12/17 count, about 75%) stands, unscored.

**What it does not show:** who created the shares, why, or where KRE's price goes. Flows stay rung 3, weight 0.
