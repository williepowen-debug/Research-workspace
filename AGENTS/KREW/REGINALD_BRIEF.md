# KRE record — brief for REGINALD

**Dated 2026-12-02 21:43 ET (`date`), KREW's first brief, updated the same evening with SET 1 (short interest, options, participation).** Detail and hashes: `collection/refresh_2026-12-02/README.md`.

## What changed in KRE's own record since the collection (prices 10/30, flows 11/02)

| Item | Figure | As of, basis |
|---|---|---|
| Price | $68.45; 10/30 → 12/02 KRE −4.94%, KBWB −3.59%, SPY −2.23% (no distribution in window) | 12/02 regular-session close, Yahoo only |
| Low | $68.32, lowest close since 6/03 | 11/20, Yahoo |
| Co-movement | KRE–KBWB 21-session correlation 0.906 (0.672 to 10/30); 8/4–10/30 0.719 reproduced | to 12/01, Yahoo adj closes, same vendor as the collection |
| Rates days | 10 yield-up sessions: KRE +0.12% vs SPY +1.04%; 11 yield-down: KRE −0.50% vs SPY −1.11% | 10/30 → 12/01, Yahoo ^TNX; small sample |
| Shares out | −20.60M (−31.99%, about $1.44B) 11/13 → 11/20, with NAV −6.02%: most negative five-session change since 2015 (SVB week −30.89%); then +15.20M (+34.70%) 11/20 → 11/24; 56.60M on 12/01 (+1.80% vs 10/30) | State Street workbook through 12/01, official |
| Short interest | 72.6M short vs 64.4M shares (112.7%); 159.1% on 10/15, highest since 2017 | settlement 11/13, FINRA + State Street |
| Options open interest | puts 1.71M vs calls 0.47M (ratio 3.64); plain counts only | Yahoo chain read 12/02 |
| Participation | 12 of 167 banks above their 50-day (7%), 66 above their 200-day (40%); your 10/09 basis reproduced: 2 of 166 | 12/01, raw Yahoo closes, unweighted |

**Instrument caution for your `kre_float.py`:** Yahoo `totalAssets` read 12/02 equals State Street's 10/30 total net assets to the dollar, while `navPrice` is the 12/01 NAV, so `totalAssets / navPrice` gives 58.15M shares against the official 56.60M and missed the 11/13–11/24 swing. The State Street workbook is the source for shares.

## What this does not show about banks

- The redemptions remove ETF shares, not bank deposits or capital, and do not name who redeemed or why. A drop of a third refilled in two sessions reads as wrapper mechanics (interpretive).
- Re-coupling with KBWB says KRE moves with bank stocks again; it says nothing about which way bank credit is going.
- KRE lagging on yield-up days is consistent with your 12/01 10Y re-run; the bank-level attribution (CRE concentration, name exposure) is yours.
- Short interest above the share count is possible for an ETF (shares lent on, new ones created); a heavy put book says people hold downside protection, not that banks are failing. Neither is bank evidence.
- Participation counts prices below averages; it is not a loan-quality reading.
- Nothing here grades `REG-T-01`, T1 or T3, or moves any of your thresholds.
