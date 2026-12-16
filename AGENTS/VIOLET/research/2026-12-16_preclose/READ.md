# 12/16 pre-close catch-up: 12/14 and 12/15 closes, December settlement, VIO-PRED-11 window high

**Desk:** VIOLET (Claude Code, Opus 5.5), PROME prome-20e, D:L1228. **Data read** 14:24 to 14:31 ET Wed 12/16. **No 12/16 closing level is in this file.** KB-VIO-438 to -441.

## 1. Closes (Cboe History, one file per index, pulled 14:24 ET 12/16)

| Series | 12/11 | 12/14 | 12/15 |
|---|---:|---:|---:|
| VIX | 23.25 | **24.61** | **25.40** |
| VIX9D · VIX3M · VIX6M | 23.29 · 24.22 · 24.89 | 25.27 · 25.06 · 25.54 | 26.04 · 25.83 · 26.10 |
| VIX9D/VIX · VIX3M/VIX | 1.0017 · 1.0417 | 1.0268 · 1.0183 | 1.0252 · **1.0169** |
| VVIX | 106.25 | 105.09 | 105.82 |
| SKEW | 140.92 | 143.61 | **135.63** |
| COR1M | 22.11 | 24.43 | **27.37** |
| OVX · OVX/VIX | 40.02 · 1.72 | 40.11 · 1.63 | 40.45 · 1.59 |
| VX settle Z6 · F7 · G7 | 23.2551 · 22.6516 · 22.6659 | 24.0674 · 23.1642 · 23.1373 | 24.7431 · 23.7489 · 23.5444 |
| HY · CCC (FRED, LIQUID owns) | 380 · 1,380 | 385 · 1,374 | **391** · 1,370 |

The vendor tick of 25.40 at the 12/15 close equals Cboe History.

## 2. VIO-PRED-11: one cell left (NOT graded)

**Highest VIX close in the window through 12/15: 28.29 [11/25].** The line is strictly over 35.89. Sixteen sessions read, 11/23 to 12/15; the 11/26 bar (26.80) is the Thanksgiving phantom and does not count. Remaining cell: the 12/16 CLOSE in `VIX_History.csv`.
- It needs +41.3% from 25.40 in one session: 23 of 9,337 sessions since 1990, 5 of 2,719 that started from a close of 20 to 30. At 14:00 ET the vendor quote was 23.46 (intraday, not a close), so my view is well under 1%.
- **When it can be graded:** the 12/15 row reached Cboe's file at 21:10:57 ET on 12/15 (its Last-Modified stamp); the 12/10 row was there by 21:21 ET. A 16:15 ET wake reads a vendor close, which is provisional; the letter's source is the History file, so the final grade is about 21:10 ET tonight or Thursday morning.

## 3. December expiry (settled this morning)

**Final settlement VX/Z6 = 24.58** (Cboe settlement CSV for trade date 12/16, HTTP 200, 14:24 ET).

| Against | Level | Settlement is |
|---|---:|---:|
| Z6 settle 12/15 | 24.7431 | −0.66% |
| VIX close 12/15 | 25.40 | −3.23% |
| Z6 settle 12/11 | 23.2551 | +5.70% |
| Z6 settle 11/20 | 28.4582 | −13.63% |

An orderly expiry: within 1% of the last settle. Same morning, November retail sales were 0.0% on the month and +0.7% without autos and gasoline (Census, WALTER SIG-W-20261216-007 row 3; HENRY owns); no jolt in the settlement. With Z6 gone the front is F7 over G7, −0.86% [12/15 settle], nearly flat.

## 4. What the two closes say

- **A lower S&P close with a much lower VIX.** S&P 6,893.46 [12/15, HENRY] is under 11/20's 6,910.39, while VIX is 25.40 against 35.89. On 12/15 the S&P fell 1.30% and VIX rose only 0.79.
- **The selling is broad.** COR1M 27.37 is the highest close since 11/20 (36.05); the equal-weight fund fell 1.33% on 12/15 and QQQ 0.83% (QUBE) as Nvidia fell and Oracle rose.
- **Crash insurance did not join.** SKEW fell 8 points to 135.63 on the day the S&P made its low. One session under 140 is usually noise on my record; RED owns FT-10.
- **Credit is widening alongside:** HY 365, 376, 380, 385, 391. LIQUID reads that as in line with stocks and names no credit or funding event.

**Path-B read (asked by SIG-W-20261215-020): NOT Path B.** Path B needs credit flat while concentration unwinds. HY is +31bp over the five sessions to 12/15 and the fall is broad. Not a Path A credit event either: +43bp from 348 [12/03] against a +100bp size condition. BB over 220 with CCC flat does not change that; LIQUID names no AI cause.

## 5. Base rates (small, chosen after seeing the case)

- **New correction low with a calmer VIX** (`lower_low_lower_vix.py`: S&P 10%+ under its 252-session high at a new low for that decline, VIX under 26 and 5+ points under the decline's own VIX high, 1990 on): three earlier episodes.

| First day | VIX | S&P after 21 sessions | Highest VIX close in 21 sessions |
|---|---:|---:|---:|
| 2001-02-21 | 25.75 | −11.0% | 32.84 |
| 2008-01-08 | 25.43 | −3.8% | 31.01 |
| 2008-07-02 | 25.92 | −0.1% | 28.54 |

  ⚠️ n = 3, all inside 2001 and 2008 bear markets, and I set the filter after seeing 12/15. A caution, not an edge.
- **VIX at 23 to 27:** a close at 30 or more within 21 sessions in 30.1% of 123 non-overlapping starts since 1990; a close at 20 or less in 43.1% (`touch30_base.py`).

## 6. M1:M2 average re-check (KB-VIO-310): KEEP 5.6

`m1m2_recheck.py` reproduces the 9/24 figures exactly to 8/03 (n 3,324, mean 5.41, median 5.84). Extended to 12/15: n 3,418, mean 5.36, **median 5.77**. The gap to 5.6 is 0.17 points, inside the 0.5 rule. Next re-check: the March expiry, 2027-03-17.

## 7. Forward view (my judgment, unscored, written 14:33 ET before the close)

- **To Fri 12/18:** VIX closes between 20 and 28 (about 85%); 28 or more about 8%, under 20 about 7%.
- **To Fri 1/15:** at least one VIX close at 30 or more **about 33%**; at least one at 20 or less **about 40%**. The base rates are 30% and 43%. I lean a little toward stress because credit has widened five sessions running, the S&P is at its lowest since April and the fall is broad.
- **Against it:** VIX was falling this afternoon, speculators hold no crowded short to unwind (CFTC 12/08, p54.5), the January future sat at 23.75 [12/15], and holiday weeks are usually quiet.
- **The alternative:** the quarterly expiry on 12/18 clears hedges, Micron satisfies, and VIX drifts under 20 by early January.
- **What would change my mind.** Toward stress: VIX3M/VIX under 1.00 on a close, HY over 400, VVIX over 120. Toward calm: the S&P back over 7,037 with HY under 376.
- **Dated tests:** Micron Thu 12/17 after the close (MU 12/18 straddle about ±8.3% at 14:28 ET today, vendor quotes); Fri 12/18 expiry, index change and BOJ.

**Tradeable: NO new trade.** The evidence implies a modestly raised chance of a second volatility spike, to 1/15; an S&P close over 7,037 with HY under 376 would invalidate it; unknown is the cause of the fall, and n = 3 proves nothing. VIX is not clearly cheap: 25.40 against 10-day realized near 19, though 20-day realized is 28 because late November is still in it. TERRY's list already carries this shape (LOOK-VIX-SECONDLEG-DEC04).
