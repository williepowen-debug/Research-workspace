#!/usr/bin/env python3
"""Thread 5 arithmetic: share count, EPS sensitivity, cash gap. ESTIMATES, not forecasts.
Inputs are from Disney's fiscal 2026 10-K and Q4 fiscal 2026 release (on disk in ../2026-12-15_first-pass/),
the reader's consensus figure ($7.62, ../2026-12-15_first-pass/mkt_FINDINGS.md), and DIS's 2026-12-14 close (yfinance).
Run: python3 thread5_arithmetic.py
"""
FY26_DILUTED_WAVG = 1759.0      # M, 10-K weighted average diluted
SHARES_END_FY26 = 1716.0        # M, 10-K equity statement, 2026-10-03 (net of treasury)
DILUTIVE = 5.0                  # M, 10-K, fiscal 2026 dilutive impact of awards
ISSUANCE = 11.0                 # M per year, 10-K equity statement, fiscal 2026 equity compensation activity
PRICE = 132.21                  # DIS close 2026-12-14 (yfinance); the 12/15 bar was empty
EPS_BASE = 6.85                 # fiscal 2026 adjusted EPS excluding the 53rd week (Q4 release)
EPS_CONSENSUS = 7.62            # reader's dated estimate for fiscal 2027
RATE = 0.041                    # commercial paper effective rate, 10-K Note 8 (4.10%)
TAX = 0.22                      # illustrative tax, as CATO and the first reader used

def wavg(buyback_bn):
    bought = buyback_bn * 1000 / PRICE  # M shares, assumes the 12/14 price all year
    return SHARES_END_FY26 + DILUTIVE + ISSUANCE / 2 - bought / 2, bought

full, b_full = wavg(9.0)
ni = EPS_CONSENSUS * full  # $M net income implied by consensus at the full buyback
print(f"Implied fiscal 2027 net income at consensus and full buyback: ${ni:,.0f}M")
for label, bb in [("full $9B", 9.0), ("half $4.5B", 4.5), ("none", 0.0)]:
    w, bought = wavg(bb)
    saved_interest_after_tax = (9.0 - bb) * 1000 / 2 * RATE * (1 - TAX)  # cash not spent, earns/avoids interest for half a year on average
    eps = (ni + saved_interest_after_tax) / w
    print(f"{label:11s}: shares bought {bought:5.1f}M, weighted diluted {w:7.1f}M, "
          f"count-only EPS lift vs fiscal 2026 {100*(FY26_DILUTED_WAVG/w-1):+.2f}%, "
          f"EPS {eps:.3f}, growth vs {EPS_BASE} {100*(eps/EPS_BASE-1):+.2f}%")

# cash gap, $B
fcf27, bb27, div27, nci, other = 11.0, 9.0, 3.4, 0.45, 0.6
print(f"Fiscal 2027 gap, guided items only: {bb27 + div27 - fcf27:.2f}B; with minority distributions and award withholding at fiscal 2026 levels: {bb27 + div27 + nci + other - fcf27:.2f}B")
print(f"Fiscal 2026 gap, actual: {9.0 + 2.634 + 0.446 + 0.597 - 10.572:.3f}B (buyback + dividends + minority + other financing - free cash flow)")
debt, cash = 44.473, 6.679
ebitda_proxy = 19.728 - 1.461 + 4.419  # segment OI - corporate + depreciation, $B
print(f"Net debt {debt - cash:.2f}B; proxy EBITDA {ebitda_proxy:.2f}B; net debt / proxy {((debt - cash) / ebitda_proxy):.2f}x; gross {debt / ebitda_proxy:.2f}x")
print(f"Interest cover: segment OI / interest expense = {19.728 / 1.906:.1f}x")
