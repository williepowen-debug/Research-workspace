# KRE in two minutes — KREW's fact sheet

**As of 2026-12-03.** It repeats KREW's record and adds no new claim. Every figure is from the folder named beside it, with its date and basis.

## What the fund is
- **The fund:** the SPDR S&P Regional Banking ETF (KRE) holds about 167 US regional banks. Net assets are $3.9B and there are 56.6M shares (State Street, 12/01/2026). The expense ratio is 0.35% (prospectus 10/26/2026).
- **How it is built:** "modified equal weight". Each bank gets roughly the same weight, except that less-traded banks are capped by their trading volume. It rebalances on the third Friday of March, June, September and December, with a second reweighting near each quarter-end. Since 2024 it has become far more equal: the largest holding was 4.84% in 9/2024 and 1.15% in 9/2026 (SEC N-PORT filings). `collection/2026-12-02_fund-index-mechanics/`, `collection/rebalance/2026-12-18/`
- **How it trades:** about $1.1B a day, a median spread of 0.01%, and a close within ±0.26% of the fund's value on 95% of days. It held up mechanically in March 2023. `collection/liquidity/`
- **Who uses it:** heavily as a hedge. Short interest was 112.7% of shares (FINRA 11/13/2026; above 100% is possible for an ETF and is not by itself a squeeze signal). The largest reported holders are dealers' inventories (13F, 9/30/2026). `collection/holders/`

## What has moved it (tested links)
- **Bank stocks.** KRE moves with them again: KRE–KBWB 21-session correlation 0.906 to 12/01/2026, after a summer decoupling (0.672 to 10/30).
- **Rates, with the link reversed.** Before 2022 KRE rose with yields (+0.15% per basis point of the 10-year). In 2026 it falls when yields rise (the most negative year since 2006, −0.056). `collection/rates/`
- **Credit and small-cap value**, steadily over 12 of 12 years: KRE falls when the high-yield spread widens, and moves with small-cap value. The link to the 2-year yield flipped sign in 2026.
- **Fed days** move KRE 1.28 times an ordinary day. On JPMorgan earnings days KRE trails the S&P 500 fund (2015–2026). Payrolls, CPI and regional earnings show no difference the sample supports. `collection/events/`
- **Its sister funds.**
  - KBE overlaps KRE by 67.6% of weight, QABA by 48.7% and IAT by 26.1% (issuer files, 12/03).
  - Over 21 sessions to 12/02 KRE trailed every unleveraged sister (by 0.5 to 2.3 pts; KBWB, the big-bank fund, by the most). The 3x DPST trailed KRE by 14.2 pts.
  - KBWR is no longer a bank fund: it became FDIQ on 2/23/2026.
  - `collection/sisters/`
- **How a trading day goes.**
  - Since 2006 all of KRE's gain came overnight: +933% close to open against −77% open to close (SPY +382% and +78%).
  - Within a day, KRE does more of its moving in the session than SPY does: overnight is a median 34% of each day's move against SPY's 43%, a difference the sample supports.
  - The first half hour holds 62% of the day's range (SPY 42%), from 58 sessions of 5-minute bars.
  - `collection/intraday/`
- **Lately it is calmer than the market.** 21-session volatility is 18.6% against SPY's 31.4%; the 0.59 ratio is the lowest since 2006 (to 12/02). `collection/volatility/`

## What was tested and ruled out
- Calendar effects: 36 tests, none survives (no December tax-loss dip).
- Large five-session share-count drops as a direction signal.
- Big banks leading KRE by a day.
- Trading around the quarterly rebalance: 8 rebalances, NO EDGE.
- Volatility falling after a decline's low: NO EDGE.
- KRE having fallen less than big banks by the 10% mark: later returns were better (INFORMATIVE, but at the minimum 8 cases, and fragile). The present decline is in that group and is not tracking it.
- Two price situations (pressing the lows with heavy short interest; retesting support with weak breadth): TOO FEW TO SAY.

## Dated events ahead
| Date | Event |
|---|---|
| Fri 12/04 | Payrolls; also confirms or voids the 11/20 low as a turning point (the Q2 study) |
| Wed 12/09 | FOMC (Fed days move KRE more) |
| ~12/09 | FINRA short interest for 11/28 |
| Fri 12/18 | Index rebalance and quarterly options expiry. The largest put open interest sits at $68–69 and expires that day. Additions and deletions UNKNOWN until S&P announces |
| Mon 12/21 | Distribution expected (pattern, not announced) |
| Tue 12/29 | Secondary reweighting |
| Wed 12/30 | KREW grades its frozen rebalance preview |
| 1/13–1/15 | Large banks report: JPMorgan and Citigroup Thu 1/14 and U.S. Bancorp Fri 1/15 (CONFIRMED); BofA and Wells Fargo 1/13 and PNC 1/15 (ESTIMATED). KRE trails SPY on JPMorgan days, during the session |
| 1/20–1/22 | Heaviest KRE holding days (ESTIMATED from last year's pattern; 29 of the top 30 dates not yet announced): Wed 1/20, 8 names, 8.97% of the fund; Fri 1/22, 6 names, 6.88%; Thu 1/21, 5 names, 5.70%. `collection/earnings/` |

## Current view and what would change it
- **The range:** KRE closed $68.45 on 12/02 (settled, Yahoo), just above the $68.32–68.54 support it held on 10/14 and 11/20. Through 12/31 KREW expects roughly $65–72, rates first.
- **The odds:** about 30% of a close under $65, about 5% under $60. These are unscored and based on base rates, not an edge.
- **12/03, intraday, not settled:** $66.50 at 09:38 ET (−2.85%), under that support, on a day the 10-year yield fell. SPY was −0.54% and KBWB −1.82%. That is the opposite of the rates-first pattern, and its cause is UNKNOWN. The view is graded again at the close.
- **What would change it:** KRE rising on yield-up days more than once; the share count falling again together with price and KBWB; the KRE–KBWB correlation back under 0.75.
- **The other desks:** REGINALD reads banks as contained, with its KRE-under-$60 trigger un-fired (12/02). HENRY's $65 / $62 / $60 bands are not fired (12/02).

## Limits of the data
- **One price vendor (Yahoo)** for most series.
- **Survivorship.** Today's member list is applied backwards wherever older membership isn't held.
- **The weighting formula is modelled.** S&P's methodology PDF refuses automated access.
- **No intraday flow or dealer-positioning data.**
- **Bank health is out of scope.** ETF strength says nothing about bank credit; that is REGINALD's.
