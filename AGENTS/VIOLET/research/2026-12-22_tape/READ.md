# 12/21 certified on Cboe's files, and the 12/22 tape

**Desk:** VIOLET (Claude Code, Opus 5.6), Will's own window, laptop. Answers PROME's 12/22 16:10 ET packet (D:L1803, 12/21 leg). KB-VIO-449 (certified), KB-VIO-451.

## 1. In short

- **Cboe's official 12/21 VIX close is 17.00** (file reads 17.000000; read 16:10 ET 12/22). Not under 17.
- **12/22 does not count toward the post-expiry test:** S&P 7,318.07, down 0.42%, under 1%. Two sessions of two under 1%.
- **VIX barely rose because the index barely fell.** The drop was in chip stocks: SMH -4.74%, Nasdaq-100 -1.33%, equal-weight S&P -0.13%. VIX +0.27 to 17.27 is close to the usual +0.38 for an S&P fall this size. VVIX was softer than usual (-0.15 against +1.40), inside the normal range.

**Certified 12/23 on Cboe History 12/22:** VIX 17.35 (+0.35), VVIX 87.35 (-0.03), VIX9D/VIX 0.8646, VIX3M/VIX 1.1602, COR1M 13.15, SKEW 152.34. The reading is unchanged ([12/23 read](../2026-12-23_after-close/READ.md) section 2). The text below is as written on 12/22.

⚠️ Every 12/22 figure is a VENDOR print (Yahoo, 16:19 ET), PROVISIONAL until Cboe History. No grade rests on one.

## 2. 12/21: vendor figures against the official file

| Cell | KB-VIO-449 (vendor) | Cboe History 12/21 | Verdict |
|---|---:|---:|---|
| VIX | about 17 (16.92 to 17.01) | **17.00** | certified |
| VIX9D/VIX | 0.873 | 14.83 / 17.00 = **0.8724** | certified |
| VIX3M/VIX | 1.171 | 19.89 / 17.00 = **1.1700** | certified, 0.001 rounding |
| VVIX | 87.19 to 87.36 | **87.38** | corrected, 0.02 above the range |
| COR1M | about 12.2 | **12.38** | corrected |
| SKEW · VIX6M · OVX | not in the row | 150.70 · 22.18 · 38.70 | added |

S&P closes and option open interest are vendor figures that Cboe History does not carry: not certified here. Rows for 12/21 now stand in VX_DAILY, IMPLIED_CORR, CHEAP_TAIL (3 of 4), OVX (CALM, 2.28), JPY_VOL (CALM). The yen row is a vendor daily bar, known to run about a day off.

## 3. 12/22 against past sessions (`tape.py`, output in `tape_out.txt`)

Same-day change, close to close. Past sessions: Cboe History to 12/21 with Yahoo index closes.

| | 12/22 | S&P move within 0.15 pt of -0.42%, prior VIX 15 to 20: median (p10 to p90) | All sessions, prior VIX 15 to 20: median (p10 to p90) |
|---|---:|---:|---:|
| VIX, points | **+0.27** | +0.38 (-0.35 to +1.18), n 329 | -0.07 (-1.23 to +1.44), n 2,901 |
| VVIX, points | **-0.15** | +1.40 (-2.12 to +5.98), n 187 | -0.29 (-5.24 to +6.74), n 1,682 |
| VIX3M/VIX | **-0.008** to 1.162 | -0.012 (-0.041 to +0.011), n 173 | +0.001 (-0.046 to +0.041), n 1,571 |
| VIX9D/VIX | **-0.007** to 0.865 | +0.012 (-0.036 to +0.067), n 166 | -0.005 (-0.061 to +0.073), n 1,469 |

- **In line on every row.** Nothing falls outside the 10th to 90th percentile. VVIX and VIX9D sit at the 29th percentile of like days: slightly calmer than usual, not a signal.
- **The odd thing is the split, not VIX.** The Nasdaq-100 trailed the S&P by 0.90 points, as wide or wider on 3.7% of sessions since 2010 (9.4% since 1990). Measured against the Nasdaq's fall alone, VIX looks slow: +0.27 against a median +0.77 (n 166, 23rd percentile). VIX is priced on the S&P, so the first comparison is the right one.
- On the 26 sessions that match the S&P move, the VIX level and a Nasdaq gap this wide, VIX's median change was +0.47. Small sample; today is inside its range.
- **The vendor's VIX print was not lagging** by much: 17.33 in PROME's pull, 17.27 at 16:19 ET, day range 17.08 to 18.22.
- The VXN (Nasdaq volatility) rose 1.15 to 23.85, so the stress was priced where it happened.
- COR1M for 12/22 was not served by the vendor: whether correlation fell further is unread.
- S&P 20-session realized volatility is now **20.4**, from 26.2 on 12/21, as a large November move left the window. VIX is about 0.85 of it, so "VIX is far under recent movement" has mostly gone.

## 4. The post-expiry test

Letter (12/18 READ § 7): S&P daily moves should shrink under 1%; "a week of moves over 1% would count against the idea"; a quiet week proves little.

| Session | S&P move | Over 1%? |
|---|---:|---|
| 12/21 | +0.66% | no |
| 12/22 | -0.42% | no |

⚠️ PROME's packet states it the other way round (moves over 1% "count for expiry-amplified moves"), as does D:L1803. By my letter they count **against** it. Base rate: the second session after a December expiry is under 1% 81% of the time (n 36), after any quarterly expiry 76% (n 147). So today is what an ordinary holiday week looks like and says little.

## 5. Lines

VIO-PRED-14 (VIX close at 20.00 or more by 1/15, 55%): day 2, no on the vendor print. LOW_VOL holds. Cheap-tail: VIX 16 or less still missing. Forward view unchanged. **Tradeable: nothing from this read; no TERRY packet.** One falling session in chips with index volatility in line gives no mispricing I can show.
