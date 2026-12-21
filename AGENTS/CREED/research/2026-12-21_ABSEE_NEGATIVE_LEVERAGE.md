# ABS-EE negative-leverage test, 2026 multifamily conduit loans (2026-12-21)

**Why:** DOCKET L1753; WALTER cards SIG-W-20261215-033 and -034 (Will's bookmark of The CRE Report, 12/15, and its correction). Question: is negative leverage on new apartment loans established at a primary, or only relayed (CRED iQ via WALTER, KB-CREED-168 and -171)?

**Method:** SEC Form ABS-EE loan tapes (EX-102) of every registered CMBS trust whose name carries 2026 and that filed between 2026-11-17 and 2026-12-11 (37 trusts after taking the newest filing per trust; reporting periods 2026-11-18 and 2026-12-11; list in `research/data/2026-12-21_absee_negative_leverage_manifest.tsv`). Fetched with `scripts/absee_office_screen.py fetch` (SEC answered 200 on all 39 filings, declared contact string), computed with `scripts/absee_negative_leverage.py`. Output: `research/data/2026-12-21_absee_negative_leverage_summary.json`.

- Implied cap rate = sum of property `netOperatingIncomeSecuritizationAmount` / sum of `valuationSecuritizationAmount` (lender appraisal; MAI on 394 of 426 MF property rows). Coupon = `originalInterestRatePercentage`. Negative leverage = cap below coupon.
- Counts de-duplicate pari-passu pieces by property name and address; dollars sum pieces. LTV is piece balance over the whole value, so pari-passu loans read low: a floor.
- Excluded, counted: MF assets with no live balance and no rate (74, paid off or empty rows); live MF loans with no NOI at securitization (18).

## Result (2026 originations; count basis unless marked)

| Type | Loans | Negative leverage | By balance | Cap (bal-wtd) | Coupon (bal-wtd) | Median cap / coupon | NCF basis |
|---|---|---|---|---|---|---|---|
| Multifamily | 240 | **81.2%** | 82.0% | 5.56% | 6.29% | 5.81% / 6.37% | 87.5% |
| Office | 78 | 19.2% | 22.7% | 7.80% | 6.65% | 7.90% / 6.76% | 26.9% |
| Retail | 99 | 35.4% | 32.5% | 7.52% | 6.71% | 7.01% / 6.78% | 52.5% |
| Industrial | 39 | 46.2% | 36.8% | 5.78% | 6.41% | 6.54% / 6.73% | 66.7% |
| Hotel | 63 | 1.6% | 1.8% | 8.71% | 7.03% | 9.10% / 7.34% | 19.0% |
| Self storage | 87 | 67.8% | 64.1% | 5.91% | 6.21% | 5.93% / 6.32% | 72.4% |
| Manufactured housing | 55 | 90.9% | 91.4% | 5.50% | 6.25% | 5.54% / 6.53% | 92.7% |

Multifamily coverage at origination: median underwritten NCF DSCR **1.30x**; **0 of 233 under 1.00x**; 61 under 1.25x; median LTV about 66% (floor). Florida: 19 MF loans, 14 negative, $633.5M of pieces.

## Reading

1. **CRED iQ's multifamily figure reproduces at the primary** (81% vs 81.2%; its 6.39% coupon vs 5.71% cap against 6.29% vs 5.56% balance-weighted here). Its office 36% and hotel 16% do **not** reproduce on the NOI basis (19.2%, 1.6%); on NCF they come closer (26.9%, 19.0%). CRED iQ's basis is probably NCF, a wider perimeter, or both: unread.
2. **Negative leverage is not a payment shortfall.** Every 2026 MF loan here covered its underwritten debt service at origination. The loans are sized to about two-thirds of appraisal, so the rent covers the coupon even though the yield on the whole price does not. The exposure is to **value**: the appraisals imply 5.6–5.8% caps while MSCI's apartment index fell 6.3% in the year to October (KB-CREED-174).
3. **Perimeter limits:** registered trusts only. Not seen: 144A SASB, CRE CLO (KB-171's 97% at a 4.43% cap stays a vendor claim), Freddie K and Fannie DUS, bank and insurer loans. Trust key is the filing header's conformed name; a depositor-named header can stand for a trust.
