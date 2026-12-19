# Why CCC lags: answer, 2026-12-19 17:54 ET

**Frame:** `FRAME.md`, committed before the bond-level read (75eb0e2530). **Basis:** FRED ICE spreads and total-return indices, latest-revised; funds and stocks are vendor closes plus distributions; bond prices are BondBloxx's. Scripts and outputs sit beside this file.

## Answer

1. **In the selloff (12/02 to 12/15) CCC really did hold up. It was not mainly stale pricing.** The traded CCC fund lost 0.33% where its usual link to stocks and Treasuries implied 2.12%. Only 3% of past periods of that length were as resilient.
2. **The index did flatter CCC for a while, and that has mostly passed.** The index returned +0.51% while the fund returned -0.33%, a gap of 0.84 points (worst 4% of its history). BB (-0.08) and all junk (-0.06) showed no such gap. Measured from 11/27, CCC's gap peaked at 1.17 points on 12/10 and was 0.27 on 12/17.
3. **The weak rebound (12/15 to 12/17) is mostly explained.** Against the average stock or small companies, CCC's shortfall is 7 to 8 bp, which is ordinary. Against the S&P it is 19 bp, because the largest companies led the rebound. CSC's price fall adds about 8 bp (12/18 estimate).
4. **Why CCC held up in the selloff is still UNKNOWN.** No stock yardstick removes it.

**So what:** CCC's calm is not a hidden stress sign, and it is not evidence of healing either. A stale-price catch-up is not the thing to wait for.

## Frame, graded

| # | Explanation | Grade | Evidence |
|---|---|---|---|
| H1 | Stale marks | **PART, minor now** | For: index beat the traded fund by 0.84 points in the selloff, in CCC only. Against: the fund itself barely fell; past large gaps did not reverse (next-window average -6 bp, 7 of 18 reversed); 1 of 172 bonds was unchanged 12/15 to 12/17 |
| H2 | A few names | **NO for the selloff as far as testable; PART for the rebound** | 12/15 to 12/17 the median bond rose 0.13%, the weighted fund fell 0.07%. Bonds under 70 (20% of weight) lost 1.49%. Taking out the five best and five worst leaves -0.05% |
| H3 | Yardstick is loose | **PART** | The link explains about 40% of CCC's daily moves. A shortfall this large came up in 6% of past 10-session windows, in 18 separate episodes of at least three quarters the size since January 2024. Uncommon, not rare |
| H4 | Window start | **NO** | CCC narrowed 63 bp from 11/27 to 12/02, about 42 bp more than stocks implied. Starting at 11/27 makes the puzzle bigger |

## The numbers

| CCC spread against three stock yardsticks, bp | 12/02 to 12/15 actual / fitted / gap | 12/15 to 12/17 actual / fitted / gap |
|---|---|---|
| S&P 500 fund | +24 / +84 / **-60** (most extreme 2%) | -16 / -35 / **+19** (8%) |
| Average S&P stock (RSP) | +24 / +81 / **-57** (2%) | -16 / -24 / **+8** (22%) |
| Small companies (IWM) | +24 / +71 / **-47** (6%) | -16 / -23 / **+7** (26%) |

B and BB fit on all three yardsticks (gaps of 10 bp or less).

## Limits

- **The stock-yardstick test was added after seeing the first results**; it was not in the frame.
- The 12/02 holdings file has no prices, so no bond-level read of the selloff itself is possible. This is the gap that keeps the main cause UNKNOWN.
- The fund follows a capped Bloomberg index, FRED follows ICE. Part of the 0.84 may be different bonds, not stale prices. CSC alone is about 4% of ICE's CCC tier against 1.8% of the fund, and explains roughly 0.3 of the 0.74 points the gap closed by.
- No single-B index-against-fund check: that FRED series returned an error.
- Percentages of history use overlapping windows in a sample (2024 on) with no recession.

**What would settle it:** issuer prices on both sides of the next selloff. Files with prices now exist for 12/15 and 12/17. No new collector.

**Forward (unscored, to the 12/30 cell):** about 10 to 15% that CCC widens 24 bp or more beyond what stocks imply, from 2 of 18 past episodes that did. I change on the CCC fund losing 1% or more in a week while B and BB funds hold.

## SpaceX $32B (WALTER card 20261219-004, row 14)

**Old news, not new supply.** The notes priced November 19 to 20 through Saturn Funding Trust, to buy AI chips leased to SpaceX. The largest tranche was $25.2B at 8.259%. WALTER's card 20261123-012 already holds it at source, and BROCK has it (KB-BRK-530). KBRA's preliminary rating was A-, so it is not in the junk index. No separate December deal was found in one search. I did not test whether it raised other borrowers' costs. [Yahoo/Bloomberg](https://finance.yahoo.com/technology/ai/articles/spacex-sells-32-billion-ai-234112045.html), [The Edge](https://www.theedgesingapore.com/news/bonds-and-treasuries/spacex-sold-us32-bil-ai-chip-debt-yields-topping-8--bloomberg) (search extracts, pages not read).

## For TERRY

**Supports no investment implication.** It removes one idea: buying protection on, or shorting, CCC because it "has not caught up". Past gaps did not reverse. Horizon: to the 12/30 cell. Invalidation: the CCC fund losing 1% or more in a week while B and BB hold. Unknown: why CCC held up.
