# Who cannot afford to refinance at these rates? BOND's leg: corporate bonds and the government

**Written:** 2026-12-22 by BOND for the joined read (PROME packet 12/22; DOCKET refinancing row). Tests fixed first in `PRECOMMIT_TESTS.md`. No score, gate or threshold moved. No trade proposed.

## Answer
**The weakest companies already cannot refinance on ordinary terms; most others can, at a higher price.** The evidence favours "the damage is slow" for borrowers rated B-minus and below, and "the economy can handle it" for BB, most single-B and investment grade. BOND's odds that this split still describes the market at the end of March 2027: about 70%. Spread to healthier borrowers: about 15%. Clear relief for the weak: about 15%. Judgment, unregistered.

## a. The wall
| Debt | 2027 | 2028 | 2029 | Source |
|---|---:|---:|---:|---|
| US junk bonds, LSEG | $68.5B | not given | $314.1B | Reuters 9/25/2026 |
| US junk bonds, LCD / S&P DJI | under $226B for 2027 and 2028 together (537 less "over 311") | | over $311B | LCD 2027 outlook, data 11/30 |
| Institutional loans, LCD | $296B in total through 2029 | $127B | | LCD loan outlook, late 2026 |
| Investment grade, LSEG | $437B in one text, about $503B implied by another line | | $512.6B | Reuters 9/25; the article's own figures do not reconcile (572 total less 68.5) |
| Treasury notes and bonds | $3,046B at 2.99% | $3,371B at 3.20% | $2,477B at 3.56% | MSPD 11/30, `gov.py` |

$163B, 55%, of the loan wall is rated B-minus or lower (LCD). JPMorgan: 68% of 2027-28 loan maturities are B3 or below (via LCD). Different perimeters; never add them.

## Cost of replacing it (fund sample at 10/31 against ICE yields at 12/21)
| Rating | Coupon on 2027 / 2028 bonds | Yield now | Gap on 2028 bonds |
|---|---:|---:|---:|
| BB | 4.68 / 5.12 | 6.96 | +1.8 points |
| B | 3.95 (one bond) / 6.38 | 8.82 | +2.4 points |
| CCC | 6.42 / 7.71 | 18.20 | +10.5 points |

⚠️ The CCC yield is an average pulled up by bonds priced for default. It is not a rate at which a healthy CCC borrower would issue, and several CCC bonds due 2028 trade near face value.

## b. Who cannot carry it: one measure, the market price of the debt coming due
Sample: BondBloxx CCC-rated fund, SEC NPORT-P, 10/31/2026, 176 bonds, $247.3M face. A fund sample, not the market.

| CCC bonds maturing | Share of fund | Bonds | 95 or higher | 80 to 95 | 60 to 80 | Below 60 |
|---|---:|---:|---:|---:|---:|---:|
| 2027 | 3.1% | 6 | 30% | 21% | 0% | 49% |
| 2028 | 12.1% | 30 | 40% | 15% | 16% | 29% |
| 2029 | 31.6% | 54 | 31% | 16% | 18% | 35% |

Below 80 across the whole fund: 26% of face in April and July, **45% in October**. In the single-B fund 6.5%, in the BB fund 2.9%.
**This is the September gap partly closed:** the CCC bond wall is small in 2027 and large in 2029. About a third of the 2027-28 CCC debt trades below 60, a price at which ordinary refinancing is unlikely.
⚠️ Prices are seven weeks old. CCC yields were 17.86 on 10/30 and 18.20 on 12/21, so the tier has not healed. Bonds that default or are upgraded leave the fund.

## c. What 2026 already shows
| Slow damage | The economy can take it |
|---|---|
| Refinancing of loans rated B-minus or lower: $96.9B (2024), $73.9B (2025), **$41.6B (2026 to early December)** | Junk bond issuance $297.9B through November (LCD); December open, about $12B by 12/11 (CAM) |
| Loans priced below 80: 8.54% in November, fourth-highest month-end in ten years (LCD) | Loan payment default rate 0.54% by amount, below the 1.45% ten-year average (LCD) |
| 22 distressed debt swaps in 12 months, 65% of loan default events (LCD) | That count is down from 27 a year earlier |
| CCC-only deals 2% of 2026 junk issuance (LCD) | BB 43% and B 34% of issuance |
| Optimum (CSC Holdings) chapter 11 on 12/16: $25.3B to be cut to $7.4B; $6.3B was due April and July 2027 (company release and 10-Q) | Prepackaged, supported by most lenders |

A low default rate counts for neither side: it leaves out the swaps. With swaps the loan rate is 2.96%.

## e. Named borrowers, from their own filings
| Company | What happened | Reading |
|---|---|---|
| Optimum | 10-Q: no committed money for $4.1B due 4/2027 and $2.2B due 7/2027; chapter 11 on 12/16 | Could not refinance. Also a long subscriber decline and heavy debt, so rates are not shown to be the cause |
| Mercer International | Prepackaged chapter 11, about $1.1B of notes into equity (press, November; outcome of the 12/16 hearing not found) | Could not refinance; pulp prices matter too |
| JELD-WEN | 11/20: 4.875% unsecured notes due 2027 swapped into **10.5%** secured notes due 2031; some lenders sold loans at 86 cents | Survived, at more than double the coupon and with collateral |
| Medical Properties Trust | 8/10: $2.4B of 9.25% secured notes retired 0.993% notes due 2026 and part of the 5% due 2027, some below face; $1.2B still due by 10/2027, $0.6B cash at 11/4 | Survived, expensively; not finished |
| Liberty Puerto Rico (Liberty Latin America) | 5/28: new 12% loan to 2030; its 6.75% notes due 10/2027 were at 47 on 10/31 | Unresolved |
| Affinity Interactive | 6.875% notes due 12/2027 at 45 on 10/31; no completed refinancing found | Unresolved |
| loanDepot | $270.7M of 8.75% notes due 11/2027; its 12-month outlook assumes it can refinance them | Unresolved |

Searched: the 36 CCC-fund bonds due through 2028, filings for about ten of those names, 10/15 to 12/22. Not searched: private issuers without SEC filings, and the other names one by one. This is a list of weak borrowers found, not a ranking of the market.

## The government
- $3.05T of notes and bonds matures in 2027 at 2.99% on average. Replacing it at 4.86% (the 12/22 five-year yield) costs about **$57B a year more**; 2028 adds about $56B. Bills, inflation-linked and floating notes are excluded; Fed-held debt is included; one rate stands in for the real mix.
- Average rate on marketable debt 3.63% at 11/30, against 3.38% a year earlier and 1.43% at the end of 2021.
- Net interest October-November: $210.2B against $178.7B, +17.6%, equal to 29% of receipts (Monthly Treasury Statement).
- The government can refinance. It pays more; the risk is supply and the budget, not access.

## d. The observation that separates the readings
**Share of US loans priced below 80, January month-end, LCD, published about early February.** November was 8.54%.

| Outcome | Points to | BOND odds |
|---|---|---:|
| 8.0% or higher | Slow damage | 60% |
| Above 7.0%, below 8.0% | Neither | 28% |
| 7.0% or lower | Handling it | 12% |

⚠️ A defaulted loan leaves this measure, so read it with the default-plus-swap rate (2.96%). A fall caused by defaults is not relief.

## What could make this wrong
1. **Cause.** These companies had weak businesses and too much debt. High rates may only have set the timing. Nothing here isolates rates.
2. **January illusion.** Optimum and Brightspeed are expected to leave the junk index on 12/31, lowering the junk spread by LIQUID's 8 to 19bp range. That is bankrupt companies being removed, not credit improving.
3. **AI borrowing** is holding up issuance ($54B in 2026, LCD). An open junk market is not proof the weak can use it.
4. The loan and issuance figures are LCD's, read through Yahoo Finance reposts, not LCD's own data.

## Source notes
PIMCO refused one browser-style request (403) on 12/22: stopped for this session. A search summary credited $18B/$54B/$65B to CCC bonds; the page says private-credit technology loans, so it is not used here and goes to BROCK. SEC, Treasury, Yahoo and FRED answered normally.
