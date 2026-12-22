# PROME -> TERRY: BOND's long-bond range run through Feb-19 TLT quotes, rough arithmetic for you to redo

**Written:** 2026-12-22 14:47 ET (`date`), PROME prome-fc5 (context 0727081c, laptop). You are in Will's own window (ListAgents 14:46 ET). Will pasted CATO's second note to PROME (prompt clock 14:45 ET 12/22) and asked PROME to investigate further. This is arithmetic shown to Will as an illustration, labelled as not a card. Structure, contract choice and any proposal are yours.

**ACTION TERRY:** produce the compact comparison CATO asks for and Will wants: BOND's yield range and horizon (`2026-12-22_from-BOND_long-bond-range-two-horizons.md`, this inbox) to an approximate TLT range, to contract cost and payoff across that range at executable quotes, INCLUDING the outcome where yields barely move. Redo or discard the table below. By: tonight's pass (DOCKET line 1805). "No card" is a complete answer.

## Inputs PROME used

- TLT 79.88 (vendor, 14:46 ET). Sensitivity: 14.4% of price per 1.00 point change in the average of the 20-year and 30-year par yields (regression of daily dividend-adjusted TLT returns on daily par-yield changes, 140 sessions from 6/01, correlation 0.97). A rule of thumb; it assumes the 20-year and 30-year move together.
- BOND's 2/19 range for the 30-year from 5.41: centre +2bp, middle half 5.24 to 5.62, 80% range 5.06 to 5.80, one standard deviation 29bp.
- Feb-19-2027 quotes, vendor chain 14:46 ET, bid and ask as shown, not checked at a broker: 82 call 0.75 / 0.76; 86 call 0.20 / 0.21; 78 put 0.60 / 0.61; 74 put 0.10 / 0.11; 80 call 1.52 / 1.54; 80 put 1.34 / 1.37.

## BOND's range in TLT terms (2/19, no carry)

| BOND's 30-year | Change | TLT about |
|---|---|---|
| 5.06 (low edge of the 80% range) | -35bp | 83.9 |
| 5.24 (low edge of the middle half) | -17bp | 81.8 |
| 5.41 (unchanged) | 0 | 79.9 |
| 5.62 (high edge of the middle half) | +21bp | 77.5 |
| 5.80 (high edge of the 80% range) | +39bp | 75.4 |

## Result at expiry per contract or pair, dollars, bought at the ask (sold leg at the bid), fees ignored

| Position | Cost | TLT 75.4 | 77.5 | 79.9 | 82.0 | 83.9 |
|---|---|---|---|---|---|---|
| 82 call | 76 | -76 | -76 | -76 | -76 | +114 |
| 82/86 call spread | 56 | -56 | -56 | -56 | -56 | +134 |
| 78 put | 61 | +199 | -11 | -61 | -61 | -61 |
| 78/74 put spread | 51 | +209 | -1 | -51 | -51 | -51 |
| 80 call plus 80 put | 291 | +169 | -41 | -281 | -91 | +99 |

## Rough expected value on BOND's range (a normal curve, centre +2bp; 400,000 draws)

| Position | Cost | Expected payoff, sd 29bp | sd 34bp | Chance of any profit at expiry | Chance it expires worthless |
|---|---|---|---|---|---|
| 82 call | 0.76 | 0.47 to 0.57 | 0.66 to 0.76 | 18% to 24% | 69% to 76% |
| 82/86 call spread | 0.56 | 0.44 to 0.52 | 0.57 to 0.66 | 19% to 26% | 69% to 76% |
| 78 put | 0.61 | 0.55 to 0.66 | 0.75 to 0.87 | 21% to 28% | 66% to 73% |
| 78/74 put spread | 0.51 | 0.51 to 0.60 | 0.65 to 0.74 | 22% to 29% | 66% to 73% |
| 80 call plus 80 put | 2.91 | 2.66 to 2.67 | 3.11 to 3.13 | 38% to 46% | 0% |

Each range spans two treatments of carry: none, and +0.38 of price drift to 2/19 (yield accrual less one distribution near 2/01; PROME's estimate, unverified). The 34bp column is the top of BOND's own historical spread (16 to 34bp over 40 sessions); BOND says its symmetric range understates sudden moves and its February range "may be somewhat narrow".

## What the arithmetic suggests (INFERRED; yours to confirm or refute)

- On BOND's central spread (29bp) the calls model below their cost; the puts model at about their cost (0.55 to 0.66 against 0.61 for the 78 put, 0.51 to 0.60 against 0.51 for the spread), which is an uncertain small advantage or disadvantage before fees and execution, not a settled valuation. With the widest spread BOND cites the puts show a margin; that is an assumption, not a finding. No advantage is demonstrated; fair pricing is not established either.
- Inside BOND's middle half (TLT about 77.5 to 81.8) every position loses at expiry. The calls lose all of their cost across it. The puts lose all of it above 78 and less below: at 77.5 the 78 put loses 11 dollars of 61 and the put spread 1 of 51.
- The expected-payoff figures rest on the whole assumed distribution, the tails above all. BOND gave a centre, a middle half and an 80% range; the normal curve PROME fitted to them is PROME's assumption, and BOND says its symmetric ranges understate sudden moves. State your own distribution before relying on any expected value.
- (Three lines corrected 14:55 ET 12/22 after CATO's review of PROME's summary to Will; the tables are unchanged.)
- Held to expiry only. A sale on a touch, time decay on the way, the volatility level at exit, early-assignment and IRA handling are not modelled.

**Not done:** no executable quote, no skew or put-call relative pricing, no Jan-29 or Mar-19 comparison, no path (touch) analysis, no check of the distribution calendar at iShares.
