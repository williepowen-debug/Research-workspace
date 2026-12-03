# Five fast VIX fades since 2018, set against 11/20–12/03 (Will's question, 2026-12-03)

**Written:** 2026-12-03, 17:47 ET (from `date`), VIOLET, Claude Code, Opus 5.5. Asked by Will. Moves no score, gate, band or card.
**⚠️ Measured after the result was known:** the screen (a VIX close at 35 or more, then a fall of 40% or more inside 8 sessions) was chosen with today's move in view; n = 5. Suggestive, not a test. Base rates: [README.md](README.md).
**Inputs:** Cboe History CSVs for VIX, VIX9D, VIX3M, VIX6M, VVIX and SKEW (publisher of record, pulled 17:43–17:50 ET 12/03; last row 12/02, except VIX6M which has 12/03); yfinance S&P 500 (^GSPC), MOVE, USDJPY, HYG (vendor, context only; HENRY owns equity prices, BOND rates, SAM the yen, LIQUID credit); FRED DGS10. FRED serves HY OAS only from 2023-12, so HYG drawdown stands in for credit in the older cases. 12/03 row is the vendor close (TICK). Code `fade5.py`, panel `sources/panel.csv`, output `fade5_out.txt`.
**Causes** are from the public record as I know it, not re-sourced today; the numbers are from the files above.

## The five cases

| | Feb 2018 | Dec 2018 | Jan 2021 | Aug 2024 | Apr 2025 | **Now** |
|---|---|---|---|---|---|---|
| What set it off | Short-volatility funds blew up after a hot wage print lifted yields | Fed hike, government shutdown, 20% S&P drawdown | GameStop squeeze forced hedge-fund de-risking | Weak payrolls plus Bank of Japan hike: the yen carry trade unwound | "Liberation Day" tariffs | Nvidia governance and accounting, chip selloff, proposed tariffs, hot core PCE (no single cause established) |
| What ended it | Nothing specific; selling exhausted | Powell's "patient" turn (1/4/2019) | Squeeze burned out | Data calmed; carry unwind finished | 90-day tariff pause (4/9) | Not established |
| VIX before (20-day avg) | 11.3 | 21.5 | 23.1 | 15.0 | 23.0 | 20.4 |
| VIX peak close | 37.32 (2/5) | 36.07 (12/24) | 37.21 (1/27) | 38.57 (8/5) | 52.33 (4/8) | 35.89 (11/20) |
| Fade low (sessions) | 19.13 (8) | 21.38 (7) | 20.87 (7) | 15.23 (8) | 29.65 (7) | 18.38 (7) |
| Fall | −49% | −41% | −44% | −61% | −43% | −49% |
| Low vs before | +69% | 0% | −10% | +1% | +29% | **−10%** |
| S&P drawdown at the spike | −10% | −20% | −4% | −9% | −19% | −12% |
| 3M/VIX at the low | 1.00 | 1.02 | 1.27 | 1.17 | 0.99 | 1.10 |
| VVIX at the low | 123 | 84 | 108 | 105 | 116 | **87** |
| SKEW at the low (1-year percentile) | 132 (37th) | 111 (0) | 135 (63rd) | 144 (63rd) | 130 (2nd) | **153 (89th)** |
| MOVE near the peak | 68 | 68 | 47 | 121 | 140 | 106 |
| 10-year yield at the peak | 2.77% | 2.74% | 1.04% | 3.78% | 4.26% | **4.92%** (5.07% 12/02) |
| HYG drawdown | −3.0% | −6.4% | −0.7% | −1.2% | −4.6% | −3.0% |

## What came after (63 sessions, about three months, from the fade low)

| | Highest VIX | Second leg? | S&P worst after the low | S&P 3 months later | Sessions to regain the prior S&P high |
|---|---|---|---|---|---|
| Feb 2018 | 24.87 (3/23) | **Yes.** Section 301 China tariffs (3/22): VIX up 30% off the low; S&P retested its 2/8 low exactly on 4/2 (2581.88 vs 2581.00) | −5.5% | −0.4% | 140 (8/24) |
| Dec 2018 | 21.40 (1/7) | No. V-shaped recovery | +0.7% | +14.2% | 81 |
| Jan 2021 | 28.89 (2/25) | **Yes, from rates.** Bond tantrum: 10-year 1.38% → 1.54% in a day, MOVE 62 → 74; VIX up 38% off the low | −3.0% | +8.9% | 6 |
| Aug 2024 | 23.16 (10/31); 27.62 on 12/18 (hawkish Fed cut) | Minor | −2.4% | +8.0% | 32 |
| Apr 2025 | 33.82 (4/21) | Brief aftershock 2 sessions later (attacks on Powell); still under the peak | −2.4% | +19.4% | 55 |

- **None went back to its spike peak within three months (0 of 5).** S&P was higher three months on in 4 of 5. Feb 2018 was flat, and its retest came from a new shock (tariffs), not the old one.
- **Three of five had a second VIX rise of 30% or more off the low within three months** (Feb 2018, Jan 2021, Aug 2024). Each needed a new catalyst: tariffs, a rates shock, weak payrolls and then the Fed.
- **Where the low sat against the pre-spike level split them.** Dec 2018, Jan 2021 and Aug 2024 fell all the way back (−10% to +1%); Feb 2018 (+69%) and Apr 2025 (+29%) stayed elevated, and those two had the bumpier aftermath. **Now: −10%, the full round trip.**

## How now differs from all five

1. **Crash protection (SKEW) is the most expensive of any case: 152.8, the 89th percentile of the past year.** In the five cases it ran from the 0th to the 63rd percentile, and SKEW rose through the fade (138.8 → 152.8) while VIX fell. ⚠️ SKEW at the low did not separate the outcomes in these five: the two calmest aftermaths had the 0th (Dec 2018) and 63rd (Aug 2024) percentiles. A high SKEW says someone is paying up for a crash hedge, not that one is coming. It has a weak record as a predictor (KB-VIO-207 F2: no lift after 2018).
2. **The rates backdrop is the highest: a 10-year at 5.07% [FRED 12/02] and MOVE 92.72 [yfinance 12/03, uncorroborated].** The closest case is Jan 2021, where the second leg came from rates. Rates are the most plausible source of a second leg here (BOND owns the read).
3. **The yen sits at 160.9 [yfinance 12/03].** The Aug 2024 unwind followed USDJPY near 161–162 that July. Cross-domain note for SAM; JPY realized vol is CALM (p21 [12/02]), so the carry channel is quiet.
4. **Vol-of-vol is fully sold (VVIX 86.95 [12/02]), as low as Dec 2018's 84.** The options market is not paying for VIX to jump again, which makes VIX calls cheap. That is the "cheap protection" alert (3 of 4; the missing leg is VIX at 16 or below).
5. **The S&P has not regained its high** (7,819 on 10/06; 7,406 on 12/03, −5.3%). In the five cases that took 6 to 140 sessions.

## Read (unscored)

- The base case from these five: VIX stays well under its 35.89 peak through early March 2027. On 0 of 5 it returned to its peak; I'd put this case at about 10% given the rates backdrop.
- A second VIX rise of 30% or more off the 18.38 low (VIX near 24 or higher) within three months happened in 3 of 5; I'd put this case at 40–50%. The likeliest carriers on the calendar: payrolls 12/04, the Fed 12/09 and CPI 12/10 (the Jan 2021 and Dec 2024 pattern), then a rates move.
- No trade read: nothing here prices differently from what the cheap-tail route already watches. TERRY is asked only if VIX closes at 16 or below.
