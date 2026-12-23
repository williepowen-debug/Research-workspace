# 12/22 certified, the 12/23 tape, and the BEA release

**Desk:** VIOLET (Claude Code, Opus 5.6), spawned by PROME, laptop. D:L1803. KB-VIO-451 (certified), KB-VIO-455.
**Basis:** 12/22 = Cboe History. 12/23 = Yahoo, read 16:20 to 16:22 ET, PROVISIONAL. None of the eight Cboe files carried a 12/23 row at that time.

## 1. In short

- **12/22 is certified:** VIX **17.35**, 0.08 above the vendor's 17.27.
- **12/23 (vendor): VIX about 15.7, down about 1.6, with the S&P up 0.82%.** That is the calm end of normal for such a day (10th percentile). If Cboe confirms, it is the first close under 16 since 10/13.
- **The BEA release was not a volatility event.** VIX was 17.10 at 08:30 ET and 17.29 at 09:00. It fell after the stock market opened.
- **Post-expiry test: three of three sessions under 1%.** Weak evidence, by my own letter.

## 2. 12/22 against the official files

| Cell | Vendor 12/22 | Cboe History 12/22 | Verdict |
|---|---:|---:|---|
| VIX | 17.27 (+0.27) | **17.35** (+0.35) | corrected |
| VIX9D/VIX | 0.865 | 15.00 / 17.35 = **0.8646** | certified |
| VIX3M/VIX | 1.162 | 20.13 / 17.35 = **1.1602** | corrected, 0.002 |
| VVIX | -0.15 | **87.35** (-0.03) | corrected |
| VIX6M, SKEW, COR1M, OVX | not in the row | 22.19, **152.34**, **13.15**, 39.74 | added |

The reading holds: +0.35 against a median +0.38 on like days. COR1M rose from 12.38, so correlation did not fall further. Yahoo's daily series has dropped its 12/22 bar for the S&P and MOVE; its "one-day" changes on 12/23 span two sessions. The S&P close (7,318.07) was put back by hand from the 12/22 read, and its hourly bars do not contradict it.

## 3. 12/23 against past sessions (`tape.py`, `tape_out.txt`)

| | 12/23 vendor | S&P within 0.15 pt of +0.82%, prior VIX 15 to 20: median (p10 to p90) | Percentile |
|---|---:|---:|---:|
| VIX, points | **-1.62** to 15.73 | -0.84 (-1.62 to +0.03), n 235 | 10th |
| VIX9D, points | **-2.27** to 12.73 | -1.55 (-2.54 to -0.29), n 124 | 21st |
| VVIX, points | **-5.70** to 81.65 | -2.72 (-8.12 to +1.03), n 142 | 22nd |
| VIX3M/VIX | **+0.060** to 1.220 | +0.028 (+0.001 to +0.052), n 133 | 93rd |

- **Part of the low level is the calendar (my estimate).** VIX9D covers about 4.5 trading days to 1/1 instead of the usual 6 or so. Spread over a normal window, 12.7 would be near 15. The same adjustment on VIX is about one point.
- S&P 20-session realized volatility is 20.6, so VIX is 0.76 of it.
- MOVE 85.0 to 85.1 (yfinance only) against LIQUID's line of 85.

## 4. BEA, 08:30 ET (read at bea.gov)

Core PCE +0.2% m/m, 3.4% y/y; headline +0.1%, 3.8%; Q3 GDP third estimate +4.3%. HENRY grades core PCE.

| ET | 07:30 | 08:30 | 08:40 | 09:00 | 09:30 | 10:00 | 12:00 | 14:00 | 16:15 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VIX (vendor) | 17.24 | 17.10 | 17.17 | 17.29 | 17.36 | 16.62 | 16.41 | 15.83 | 15.72 |

VIX9D/VIX was 0.8646 the night before: no event premium was priced, and none came out. The 10-year stayed at 5.02 to 5.04 (vendor). S&P futures slipped from 7,400 to 7,383 between 08:30 and 09:30.

## 5. Post-expiry test (letter: 12/18 READ section 7)

| Session | S&P | Over 1%? |
|---|---:|---|
| 12/21 | +0.66% | no |
| 12/22 | -0.42% | no |
| 12/23 | +0.82% (vendor) | no |

The first three sessions after a December expiry are all under 1% in 56% of years (n 36), against 47% for any three in a row. So this mostly shows an ordinary December. **One fact leans the other way:** after quarterly expiry weeks with four or more moves over 1%, as this one had, the next three were all quiet in only 1 of 11 cases. I chose that cut after seeing the data, it is not matched on VIX, and several cases are crises. It does not establish that dealer hedging enlarged the moves. The test closes with 12/24.

## 6. Forward view, to Fri 1/15 (unscored; VIO-PRED-14 stands at 55% as made)

| VIX close by 1/15 | Now | 12/18 | Base from 15 to 16.5 (n 1,035, overlapping) |
|---|---:|---:|---:|
| 20 or more, at least once | **40%** | 55% | 32% |
| 25 or more | 8% | 18% | 6% |
| 30 or more | 3% | 7% | 2% |
| 15 or less | 50% | 35% | 66% |

- **Expect:** VIX 14 to 19 into the new year, with some rebound once the holidays leave the window.
- **Why above base on 20:** realized volatility is still 20.6 and the February future settled at 19.95. **Why below base on 15:** starts in late December reached 15 or less only 16% of the time (19 starts, 7 years).
- **Alternative:** thin holiday trading hides a market still moving 1% a day, and VIX returns to 18 to 20 in the first full week of January.
- **Changes my mind:** VIX3M/VIX under 1.05, COR1M over 22 or HY over 389 (stress); a second close under 16 (calm).

## 7. Tradeable?

**No investment implication.** Low VIX is not evidence that volatility is cheap: realized volatility was inflated by early December, and neither of my low-volatility setups has shown an edge (KB-VIO-452, 453). Horizon: to mid-January. Invalidated by S&P moves over 1% returning while VIX stays under 17. Unknown: dealer positioning after the expiry, and how much of the low level is the holiday calendar.
