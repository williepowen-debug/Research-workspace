# Guggenheim's listed funds (GOF, GUG, GBAB): tradeability read

**Written:** 2026-12-19 10:41 EST (TERRY). **Asked by:** PROME 12/19, from SHADE's packet of 12/19 and WALTER card SIG-W-20261216-015 (Will's question of 12/16). Markets closed; prices are 12/18 closes. **No card, no order, $0.**

## 1. Answer
| Trade | Recommendation | Concrete reason |
|---|---|---|
| Short GOF or GUG now | **PASS** | No options listed on GOF, GUG or GBAB (vendor, 12/19), so the loss cannot be capped; a short also pays GOF's holders about 27% a year on price. Borrow cost not checked |
| Buy GOF or GUG now | **PASS** | GOF's payout is not covered and a cut may still be ahead; GUG shares the manager, the hard-to-price holdings and the discount |
| Buy GOF or GUG after GOF cuts its payout | **WAIT**, listed for grading | The forced event would be over, but history since 2021 is a coin flip (§ 4) |

This replaces the reason in my 12/17 log row (cause of the discount not established). A specific, checkable cause now exists: **the machine that paid GOF's distribution has stopped.** How much of the discount it explains is not measured.

## 2. Why GOF's payout looks hard to keep
| Year to 5/31/2026 | GOF | GUG | Basis |
|---|---:|---:|---|
| Paid out | $437.4M | $47.0M | annual reports, audited |
| Net investment income | $146.0M (33% of payout) | $33.3M (71%) | same |
| Income plus all gains | $219.3M (50%) | $54.5M (116%) | same |
| New shares sold at the market | **$562.9M** | none | same |

- GOF can sell new shares when it trades at a sufficient premium to net asset value (its own 8/21 update). It went from +3.9% on 5/29 to **-12.7%** on 12/18. Sales fell from $16.8M in June to $0.3M in August (N-PORT).
- **At today's share count the payout is about $497M a year against about $148M of income: a gap of about $349M, 16% of net assets a year** (`payout_gap.py`; income at the November notice's rate, 29.79% of the payment; gains not counted).
- **Debt rose from $616.3M (5/31) to $853.9M (12/18).** The increase, $237.6M, is close to the payouts over those months. That it funded them is INFERRED, and the two figures come from different pages that may define debt differently.
- **Asset coverage is 349.9%. The line is 300%.** The annual report says the fund generally may not declare a distribution below it, with an exception for some privately arranged borrowing, and that a lender also requires more than 300%. At unchanged debt, net assets would have to fall $426M (20%), about 15 months of the gap at flat asset prices. Selling assets to repay debt would push that out. So this pressures the board; it does not force a date.
- **Against a cut:** the payout has been $0.1821 since 2013, the board declared it again on 12/01, the fund says past discounts closed, and a cut would hand the plaintiffs a fact.

**The lawsuit** (N.D. Illinois, 26-cv-14775, filed 11/25, complaint read) alleges the same mechanism was not properly disclosed. Allegations only; no ruling. Lead-plaintiff motions are due 1/25/2027 (search summary).

## 3. Do the funds hold Walter-linked paper? Not shown by name, and not ruled out
Holdings read for 8/31/2026 (N-PORT, filed 10/30): 1,977 lines in GOF, 1,307 in GUG, 614 in GBAB. My screen for Walter, TWG, Group 1001, Delaware Life, Clear Spring, Gainbridge, EquiTrust and EquiTrust's owner found none. One adjacent name turned up: a slice of an Eldridge CLO (GOF $2.4M, GUG $0.6M); whether it has any tie to Walter was not checked. That is a name screen with my own list, not a look-through.

**What it cannot see:** 16% of GOF's and of GUG's net assets is in holdings priced by the manager's own models (Level 3). The largest are notes from special-purpose issuers whose end borrower the filing does not name:

| Note | GOF value | GOF | GUG | Filing detail |
|---|---:|---:|---:|---|
| Thunderbird 2022-1 A | $20.1M | 0.86% | 1.49% | Canada, 5.5%, due 3/2037 |
| Lightning 2022-1 A | $20.1M | 0.86% | 1.49% | identical terms |
| Insured Lending 1 | $22.8M | 0.97% | 1.03% | UK, 6.5%, due 2/2032 |

GBAB also holds Thunderbird (1.71%). These match the complaint's description of "twin $20 million notes issued by Canadian shell companies" and a "$23 million" UK note (match INFERRED from size and country). Who is behind them is UNKNOWN and is SHADE's to trace.

## 4. What happened around other funds' payout cuts
88 closed-end funds, monthly or quarterly payers, cuts of 15% or more since 2010 (`payout_cuts.py`, `payout_cuts_robust.py`).

| Sample | Cuts | Separate quarters | Around the cut, median | Next six months, median | Positive |
|---|---:|---:|---:|---:|---:|
| All | 69 | 31 | -3.4% | +8.0% | 74% |
| Without 2020 | 55 | 28 | -3.7% | +5.1% | 67% |
| **2021 on** | 19 | 10 | -2.3% | **-0.8%** | **47%** |
| Cuts of 30% or more | 17 | 12 | -4.3% | +12.0% | 65% |

Returns include payouts. **Limits:** my fund list, made of funds that still trade, so failures are missing; cuts are dated by ex-date, with the window starting 20 sessions before it, not by announcement; many events share a quarter; the worst six months was -24.5%. Whether any of them had funded payouts by selling shares as GOF did was not checked. It does not support buying a cut as a rule.

## 5. The call I will be graded on
**GOF declares a regular monthly payout below $0.1821 in a release dated on or before 2027-06-30: 40%** (CAL-0031, subjective). Six declarations remain; the next is expected about Mon 1/04 (ESTIMATED: the last five came on the first business day).

**If it happens:** price GOF and GUG the same session, share purchase only, at most $500 so the whole stake is the maximum loss (at 12/18 prices 60 GOF = $492.00 or 36 GUG = $487.44), as a new card for Will. What would make me pass then: the discount already back inside about -8%, or a holdings write-down as the reason for the cut.
**What would change the view sooner:** GOF back at a premium (share sales resume); a filing naming a Walter entity behind the notes; asset coverage under 320%.
**Overlap:** buying either fund is a bet on junk credit holding up, the opposite of Will's HYG puts, whose current state is UNKNOWN.

## 6. Not done
GBAB was not assessed beyond options and holdings. Share-borrow cost, the Bear Cave report itself and the GOF prospectus were not read. No desk owns these funds; the payout view is TERRY's.

## Sources
SEC: GOF N-CSR 0001821268-26-000124 and GUG N-CSR 0001821268-26-000126 (8/07/2026); N-PORT 0000940400-26-042024 (GOF), -042023 (GUG), -042022 (GBAB). Guggenheim portal, read 12/19: GOF and GUG fund pages as of 12/18, December distribution release (12/01), November 19(a) notices, GOF Fund Update (8/21). Complaint PDF at dandodiary.com. Yahoo closes, NAV tickers and payouts. Scripts and outputs sit beside this note.
