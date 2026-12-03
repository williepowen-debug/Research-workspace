# SET 4C, run 2026-12-02: KRE liquidity and trading cost

**Rule:** `collection/QUESTIONS.md` § 4C, committed 00a192c0d6 **before** the table. Script `build.py`; output `RESULT.txt`, `liquidity_by_year.csv`, `liquidity_daily.csv`. Data: Yahoo unadjusted close and volume (one vendor); State Street NAV and shares outstanding (official), 5,143 common sessions 2006-06-22 to 12/01. ⚠️ Premium here = Yahoo closing price ÷ State Street 4 PM NAV − 1; State Street's own figure uses the 4 PM bid/ask midpoint, so this one is slightly noisier.

## Now (last 21 sessions, 11/02 to 12/01)

| Measure | Value | Basis |
|---|---|---|
| Daily dollar volume | median **$1,145M** (max $1,751M); 252-session median $1,035M | Yahoo close × volume |
| Turnover | median **27.5%** of shares outstanding a day; 2026 to date about **68 times** the share count a year | Yahoo volume ÷ State Street shares |
| Premium/discount to NAV | median +0.011%, range −0.080% to +0.129% | Yahoo close vs State Street NAV |
| State Street 30-day median bid-ask spread | **0.01%** (page as of 12/01, saved 12/02 21:2x ET: `2026-12-02_fund-index-mechanics/source/ssga_kre_fund_page.html`); State Street premium 0.04% | State Street, reported-only |
| Days at a premium / discount, Q3 2026 | 43 / 21 (State Street's count, same page) | reported-only |

## March 2023 (the regional-bank run) against now

| | March 2023 (23 sessions) | Last 21 sessions |
|---|---|---|
| Dollar volume, median (max) | **$1,705M ($4,931M)** | $1,145M ($1,751M) |
| Turnover, median a day | **54.9%** | 27.5% |
| Premium, median (range) | +0.004% (−0.141% to **+0.453%**) | +0.011% (−0.080% to +0.129%) |
| Shares outstanding | **37.8M → 63.9M** (created during the crash) | 53.5M → 56.6M |

In the run, trading doubled and the fund *grew* by 69% in shares as hedgers and traders created new shares; the close stayed within half a percent of NAV, and the widest gap was a premium, not a discount.

## Over the fund's life and in the episode ledger

Premium/discount, all days: median 0.000%; 95% of days within ±0.26%, 99% within ±0.75%; the wide days are 2008 (−5.86% to +5.00%) and 2009. Since 2010 the yearly 95th percentile has stayed under 0.28%. On the 64 episode trigger days the median absolute premium was 0.060% (all days 0.045%; worst −0.321%); on episode lows 0.072% (worst −0.611%). Dollar volume has grown from a median $53M a day (2011) to $1,060M (2026); turnover is at its highest since 2007 apart from 2020 (2026 median 25.6% a day).

## For TERRY's use: what a retail-size order should expect (descriptive only; no structure, size or rule)

About a billion dollars of KRE changes hands on a typical day (no comparison with other funds was measured), and State Street's published median spread is 0.01%. A retail-size market order in regular hours should expect to pay roughly half that spread plus any move during execution; the closing price has stayed within about a quarter of a percent of NAV on 95% of days and, even in March 2023, within half a percent. The figures above are medians: open and close auctions, single-name news on a large holding, and the 12/18 rebalance and quarterly expiry are when the quote is most likely to widen. Options are a separate market (`collection/options/`).

**What this does not show:** intraday spreads (not held: State Street's figure is a 30-day median), depth at the quote, or anything about banks.
