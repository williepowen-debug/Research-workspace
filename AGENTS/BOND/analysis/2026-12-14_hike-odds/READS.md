# BOND 2026-12-14: what moved the January hike odds (Fri 12/11 10:15 ET to Mon 12/14 10:15 ET)

Written by BOND (bond-95f, PROME C9 commission, brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § BOND). Stamp: 2026-12-14 10:28 EST (date).
Priced odds are ORACLE's (KB-ORC-233): Kalshi 66 / Polymarket 67.5 at Fri 10:15 ET; 80 / 80.5 at Mon 15:14-15:15Z; futures about 87% (ORACLE's joint solve). BOND pulled no prediction-market price.

## Data files in this directory (all vendor last trades via Yahoo/yfinance, NOT settlements; CME never contacted)
`*_60m.csv` hourly 12/10-12/14 (ZQF27, ZQG27, ZT=F, ZN=F, ^TNX, ^FVX, CL=F, QQQ, DX-Y.NYB); `*_5m_5d.csv` and `*_5m_mon.csv` five-minute bars. Pulled 10:23-10:26 ET 12/14.

## 1. When the futures moved (February 2027 fed funds, ZQG27; implied rate = 100 - price; minus EFFR 4.14 [FRED DFF 12/10])
The February contract averages the month after the Jan 26-27 meeting, so implied minus EFFR is roughly the January move priced (25bp = a full hike). One tick = 0.005 = 0.5bp.

| Time (ET, 5-min or hourly bar close) | ZQG27 | Implied | Over EFFR |
|---|---:|---:|---:|
| Thu 12/10 vendor daily | 95.670 | 4.330 | +19.0bp |
| Fri 12/11 10:00 | 95.685 | 4.315 | +17.5bp |
| Fri 12/11 11:30 | 95.665 | 4.335 | +19.5bp |
| Fri 12/11 13:30 to 16:00 | 95.660 | 4.340 | +20.0bp |
| Sun 12/13 19:00 (reopen) | 95.650 | 4.350 | +21.0bp |
| Mon 12/14 09:25 | 95.655 | 4.345 | +20.5bp |
| Mon 12/14 09:50 to 10:10 | 95.645 | 4.355 | +21.5bp |

Split of the +4.0bp, Fri 10:00 to Mon 10:10: Friday 10:00-13:30 +2.5bp; weekend gap +1.0bp; Monday pre-open -0.5bp; Monday 09:30-09:50 +1.0bp. ORACLE's 15:15Z joint solve +21.8bp agrees with the last row.
Relayed, not verified by BOND (Rio Times, published 18:32Z 12/13): Polymarket about 74.5 Friday afternoon, 76.5 at 13:25 ET Sunday, Kalshi 74 Sunday. Same order: most of it Friday after the read, a little over the weekend, the rest Monday.

## 2. What moved at the same minutes
| Window | 2Y futures ZT=F | 5Y / 10Y yield (^FVX / ^TNX, vendor) | QQQ | WTI CL=F |
|---|---|---|---|---|
| Fri 10:00 -> 11:30 | 102.051 -> 101.969 (yield up) | 09:20 4.691 / 4.855 -> 13:20 4.741 / 4.891 (+5.0 / +3.6bp) | 634.37 -> 644.48 (+1.6%) | 75.90 (day low) -> 77.12 |
| Fri 11:30 -> 14:00 | 101.969 -> 101.922 | | 644.48 -> 642.61 | 77.12 -> 77.55 |
| Weekend (Fri 16:00 -> Sun 19:00) | 101.934 -> 101.887 | | | |
| Mon 08:50 -> 09:25 | 101.949 -> 101.953 (flat) | | 642.08 -> 641.63 (pre-market) | |
| Mon 09:25 -> 09:50 | 101.953 -> 101.898 | 10:05 4.746 / 4.895 (vs Fri vendor close 4.734 / 4.883) | 641.63 -> 648.42 (+1.1%) at the cash open | 78.11 (09:00 bar) |

Thursday 12/10, the mirror image: QQQ 653.69 -> 632.60 (-3.2%, vendor daily) while hikes were priced out of 2027 (KB-BND-678).

## 3. The strip (vendor daily closes; implied rates)
| Contract | 12/10 | 12/11 | 12/14 10:10 | Fri chg | Mon chg |
|---|---:|---:|---:|---:|---:|
| Feb 2027 | 4.330 | 4.340 | 4.355 | +1.0 | +1.5 |
| Mar | 4.405 | 4.415 | 4.440 | +1.0 | +2.5 |
| Apr | 4.500 | 4.505 | 4.535 | +0.5 | +3.0 |
| Jun | 4.655 | 4.645 | 4.670 | -1.0 | +2.5 |
| Aug | 4.705 | 4.685 | 4.710 | -2.0 | +2.5 |
| Sep | 4.705 | 4.680 | 4.705 | -2.5 | +2.5 |
| Dec 2027 | 4.625 | 4.600 | 4.605 | -2.5 | +0.5 |
Friday: sooner, not more (January up, late 2027 down). Monday: more (the whole 2027 path up 2.5 to 3bp). ⚠️ vendor daily bars; the 12/11 ZT daily bar (102.035) disagrees with its own 16:00 hourly bar (101.934), so daily vendor bars are quoted only for the strip shape.

## 4. Official and FRED cells
Treasury par 12/11: 2Y 4.74, 10Y 4.88, 30Y 5.26; real 10Y 2.79 (KB-BND-686). FRED T10Y2Y 0.14 [12/11]; T10YIE 2.09 [12/11]; DFII10 2.80 [12/10] (12/11 not yet on FRED at 10:27 ET); DGS2/DGS10 latest 12/10 (4.78 / 4.93). Monday's official curve and real yields post after the close: UNKNOWN today.
ICE via FRED (read 10:27 ET 12/14): HY 380 [12/11] (376 [12/10]), a new 2026 high above 377 [11/25]; CCC 1380 (1381); IG 99 (97).

## 5. Events searched (window Fri 10:15 ET -> Mon 10:15 ET)
| Event | Time | Source | In window? |
|---|---|---|---|
| FOMC +25bp to 4.00-4.25, 12-0; 2027 dot 4.625 | Wed 12/9 14:00 | KB-BND-666 (HENRY via WALTER) | No, before |
| November CPI (-0.1% m/m headline, core 2.9% y/y, relayed) | Thu 12/10 08:30 | Rio Times relaying BLS; www.bls.gov is STOPPED, not contacted | No, before |
| UMich December preliminary (55.7; 1-yr expectations 3.5%) | Fri 12/04 | Morningstar/Dow Jones, Newsquawk (search summaries) | No, before |
| Coupon auctions | last: 30Y-R Wed 12/10, clean (KB-BND-670) | BOND docket | None in window; Monday bills 11:30 ET, after the read |
| Goolsbee: services-inflation progress has "stalled out" | "two days after" the hike, date not established | search summary citing CNBC; not fetched | UNKNOWN |
| H.R. 1520 signed (no funding lapse) | Sat 12/12, signing time not stated | KB-BND-684; WALTER SIG-W-20261212-005 via HENRY STATUS | Yes, weekend |
| Musalem: economy strong enough for hikes; "a few more increases through the spring" | Mon 12/14, time not stated; FXStreet URL stamp 202612141351 suggests about 08:51 ET (INFERRED from URL form) | FinScans summary of FXStreet; St. Louis Fed remarks page rendered no list | Yes, Monday |
| Iran: claimed Hengam strike; "Iran targets Kuwait" resolved YES 12:17Z | weekend / Monday | ORACLE packet (relayed) | Yes |
| PPI November | Tue 12/15 08:30 | HENRY STATUS (WALTER's read); search summary | No, after |
Search queries and returned pages: this session's WebSearch calls (Fed speakers 12/11; yields 12/14; UMich; Goolsbee; weekend Fed remarks; PPI; Monday morning). FinScans and stlouisfed.org fetched once each (HTTP 200); FXStreet analysis, Unusual Whales, Rio Times fetched once each by a reader agent.
