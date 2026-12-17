# State Street's 12/16 KRE share count: the refill, one count after the exit call

**Written 2026-12-17 12:56 ET (`date`), KREW pre-close session, DOCKET line 1668.** Source: State Street `navhist-us-en-kre.xlsx` (server stamp 2026-12-17 01:30 ET, read 12:53 ET; sha256 `2925ccf6...`), the fund's holdings file dated 12/16 and KBE's count file (`source/`). Scripts `read.py`, `holdings_timing.py`; outputs `OUTPUT.txt`, `OUTPUT_holdings_timing.txt`. No 12/17 close is in this file.

| Item | 12/15 count | 12/16 count | Line |
|---|---:|---:|---|
| Shares outstanding | 51,102,585 | **65,302,585** (+14,200,000, +27.8%, about $860M at NAV) | refill 54.75M: passed by 10.55M |
| Net asset value | $60.204368 | $60.531033 | |
| KBE shares, for comparison | 20,952,118 | 20,202,118 (−750,000, −3.6%) | none |

**Class, by the rule written before this count: REFILL AFTER THE CALL.** The 12/15 call (exit leg MET) stands in the record as written and is not re-decided. What it described is over: all 12.95M shares that left over 12/10 to 12/14 are back, and 6.35M more. It is the highest count since 2026-07-17 and the 4th-largest one-day percentage rise since 2012 (one of the three above it is the echo of the 2014 misprint).

**What was wrong with the frame, for the next one.** It started its two-count clock at the 12/11 count, and 12/14 turned out to be another redemption leg. The refill came two counts after the LAST leg, as on 11/24 and 12/08. Written here as a lesson; no rule is changed.

## The holdings file runs one day ahead of the count, and points to about 74.7M next

| Pair of holdings files | Shares held, median ratio | Count, same dates | Count, one later |
|---|---:|---:|---:|
| 10/09 to 10/30 | 1.0153 | 1.0621 | **1.0152** |
| 10/30 to 12/01 | 1.0961 | 1.0180 | **1.0935** |
| 12/01 to 12/02 | 1.0009 | 1.0327 | **1.0009** |
| 12/02 to 12/16 | 1.2773 | 1.1172 | not posted; implies **74.7M** |

In the three pairs that can be checked, holdings dated D match the count dated D+1. That fits Q34 (a count dated D carries the orders of D−1): the holdings file already includes D's orders. So the 12/16 file implies a 12/17 count near **74.7M (+9.4M)**. Three pairs, one issuer; inferred, not stated by State Street.
**Expectation fixed now, unscored:** the 12/17 count (posts Fri 12/18, about 01:30 ET) between 74.0M and 75.4M, about 85%. Below 70M would show the timing reading is wrong.

## What may explain it, and what does not fit

| Reading | For | Against or missing |
|---|---|---|
| Dip buyers | price at its lowest since November | the orders are of 12/15, a −2.1% day; creations usually follow up days (Q34) |
| Market makers or short sellers needing shares, with a large $60 put line expiring 12/18 | KRE only, KBE shrank | nothing names the buyer |
| A temporary creation around the Fri 12/18 index rebalance | a like rise then reversal came in March 2021 (+14.1%, then −11.3%) and June 2021 (+17.6%, then −14.2%) | not the usual pattern at 59 rebalances; holdings grew evenly (middle half of names 1.2771 to 1.2779), so no tilt to rebalance names yet |

None is established. The tell for the third is a large redemption in the counts of 12/18 to 12/23.

## Descriptive history (looked at AFTER the count was seen; not a test)

- After the 12 earlier one-day rises of 15% or more (2014 misprint echo left out), the count was lower five counts later in 11 of 12, by 4% to 5% at the median.
- Two counts after a quarterly expiry (the third Friday), the count rose in 45 of 59 windows since 2012, median +2.2%, against 46% of all days. Found by looking; a candidate question, not a result. The next such count is dated Tue 12/22.
- FINRA's mid-December short count (12/15 settlement, published about 12/24) mostly PREDATES these creations, so it cannot explain them. The end-December count could.

**What it does not show:** who bought, why, anything about bank credit (REGINALD's), or where KRE's price goes next. Flows stay rung 3, weight 0.
