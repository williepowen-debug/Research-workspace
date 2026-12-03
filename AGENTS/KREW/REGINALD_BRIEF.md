# KRE record — brief for REGINALD

**Dated 2026-12-02 21:14 ET (`date`), KREW's first brief.** Detail and hashes: `collection/refresh_2026-12-02/README.md`.

## What changed in KRE's own record since the collection (prices 10/30, flows 11/02)

| Item | Figure | As of, basis |
|---|---|---|
| Price | $68.45; 10/30 → 12/02 KRE −4.94%, KBWB −3.59%, SPY −2.23% (no distribution in window) | 12/02 regular-session close, Yahoo only |
| Low | $68.32, lowest close since 6/03 | 11/20, Yahoo |
| Co-movement | KRE–KBWB 21-session correlation 0.906 (0.672 to 10/30); 8/4–10/30 0.719 reproduced | to 12/01, Yahoo adj closes, same vendor as the collection |
| Rates days | 10 yield-up sessions: KRE +0.12% vs SPY +1.04%; 11 yield-down: KRE −0.50% vs SPY −1.11% | 10/30 → 12/01, Yahoo ^TNX; small sample |
| Shares out | −20.60M (−31.99%, about $1.44B) 11/13 → 11/20, with NAV −6.02%: most negative five-session change since 2015 (SVB week −30.89%); then +15.20M (+34.70%) 11/20 → 11/24; 56.60M on 12/01 (+1.80% vs 10/30) | State Street workbook through 12/01, official |
| Short interest, options | not read | — |

**Instrument caution for your `kre_float.py`:** Yahoo `totalAssets` read 12/02 equals State Street's 10/30 total net assets to the dollar, while `navPrice` is the 12/01 NAV, so `totalAssets / navPrice` gives 58.15M shares against the official 56.60M and missed the 11/13–11/24 swing. The State Street workbook is the source for shares.

## What this does not show about banks

- The redemptions remove ETF shares, not bank deposits or capital, and do not name who redeemed or why. A drop of a third refilled in two sessions reads as wrapper mechanics (interpretive).
- Re-coupling with KBWB says KRE moves with bank stocks again; it says nothing about which way bank credit is going.
- KRE lagging on yield-up days is consistent with your 12/01 10Y re-run; the bank-level attribution (CRE concentration, name exposure) is yours.
- Nothing here grades `REG-T-01`, T1 or T3, or moves any of your thresholds.
