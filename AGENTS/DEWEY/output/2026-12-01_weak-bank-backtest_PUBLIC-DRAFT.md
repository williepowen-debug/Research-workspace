# Do simple capital screens see US bank failures coming? A test on every failure from 2006 to 2026

*Draft for review. Not published.*

## The answer
Four simple screens built from banks' public quarterly reports caught almost every US bank that failed between April 2006 and November 2026, but mostly when the bank was already close to being shut. Used as an early warning, they are noisy: about nine of every ten banks they flag in a given quarter have not failed a year later (some of those were merged into other banks, so "not failed" is not the same as "still open"). They are useful as a short watch list for closer reading, not as a prediction that any listed bank will fail.

## The finding in one table
"Flagged" means a bank met at least one of the four screens at a quarter-end. Each bank counts once for every quarter it was flagged. The base rate is the share of all banks that failed over the same horizon.

| Years flagged | Flagged bank-quarters | Failed within a year | Did not fail within a year | Failure rate if flagged | Failure rate, all banks | Times more likely |
|---|---:|---:|---:|---:|---:|---:|
| 2006–2026, all | 23,233 | 2,045 | 21,188 (91.2%) | 8.8% | 0.44% | 20 |
| 2006–2007 | 3,551 | 37 | 3,514 (99.0%) | 1.0% | 0.08% | 13 |
| 2008–2012 (crisis wave) | 14,109 | 1,793 | 12,316 (87.3%) | 12.7% | 1.2% | 10.5 |
| 2013–2026 | 5,573 | 215 | 5,358 (96.1%) | 3.9% | 0.09% | 41 |

Over two years instead of one, 85.1% of flags did not end in failure.

## What was measured
**The screens.** A bank is flagged if any of these holds at a quarter-end:
1. **Capital below a regulatory line** on any of its capital ratios: below "well capitalized", below "adequately capitalized", below "significantly undercapitalized", or tier 1 capital at or under 2% of assets (a stand-in for "critically undercapitalized", the level at which the law requires a bank to be closed within about 90 days).
2. **Bad assets exceed the cushion:** loans 90 days or more past due or not accruing interest, plus repossessed real estate, exceed tier 1 capital plus loan-loss reserves.
3. **A large quarterly loss:** more than 10% of the bank's equity at the previous quarter-end.
4. **Heavy brokered funding with thin capital:** brokered deposits above 15% of deposits and a total capital ratio under 12%.

**The outcome.** Whether the flagged bank appears on the FDIC's failed-bank list within one year (or two years) after the quarter-end. Banks that left the system another way were sorted by the FDIC's closing codes into survived, merged, voluntarily closed or other.

**The data.** The FDIC's public bank financial data (the quarterly Call Reports, through its BankFind financials service), 83 quarter-ends from March 31, 2006 to September 30, 2026, covering every insured US bank except branches of foreign banks and non-bank trust companies: 8,790 banks at the start, 4,205 at the end. The FDIC's failed-bank list, read November 30, 2026, gives 555 failures after March 31, 2006. The FDIC's institution history gives how every other bank left. The screen definitions, horizons and periods were written down and saved before any result was computed; anything added after seeing results is marked as such below.

## How to reproduce it
1. Download the FDIC financials for each quarter-end from March 2006 to September 2026 (the BankFind financials service; capital ratios, past-due and non-accrual loans, repossessed real estate, reserves, net income, equity, brokered deposits and total deposits).
2. Download the FDIC failed-bank list and the inactive-institution records with their closing codes.
3. Apply the four screens to every bank in every quarter. For each flagged bank-quarter, record whether the bank failed within four (or eight) quarters. Count a quarter only if its full window ends by September 30, 2026.
4. Compare with the same rate for all banks in the same quarters.

## What it does not show
**The near-complete catch is close to automatic.** The screens held 540 of the 555 failed banks at their last report before closing. But 511 of those 540 were already below "adequately capitalized" at that report, which is the zone where regulators must act anyway. That figure mostly confirms what the regulator already knew.

**The warning comes less than a year ahead more often than the headline suggests.** Looking at the 4th to 8th quarter-ends before each closing, 498 of 552 failed banks (those with eight quarters of history) were flagged. Because a closing usually falls partway through a quarter, the 4th quarter-end before it is 274 to 365 days earlier (median 310), so that is about 9 to 12 months ahead or more, not a full year. Flagged at least 365 days before closing: 463 of 552. At least 410 days before (a year plus roughly 45 days for the report to be published): 432 of 552. These lead-time counts were chosen after seeing the results.

**Counting banks rather than bank-quarters changes the size, not the direction.** A bank flagged for twelve quarters counts twelve times in the table. Counting each bank once: of the 2,711 banks flagged during 2008–2012, 88.8% did not fail within two years of their *first* flag (the measure set in advance). That measure counts a bank first flagged in 2008 that failed in 2010 as not failing. Counting a failure within two years of *any* of a bank's flags, 81.6% did not fail (a measure chosen after seeing results).

**Mergers hide some failures.** A weak bank absorbed by another bank, whose assets later fail under the buyer's name, is not traced. If every merged bank is dropped as unknown, 90.7% of flags did not end in failure within a year; if every merger is counted as a failure, 86.3%. The main figure, 91.2%, sits between them.

**What the screens cannot see.** None of the three large 2023 deposit-run failures was flagged: their reported capital was fine until the run. Fraud, losses a bank has not yet recognized, and regulators' confidential ratings are also invisible to public quarterly data. The reports arrive about a month after the quarter ends.

**The high multiple after 2012 rests on few failures.** "41 times more likely" in 2013–2026 comes from 215 failed bank-quarters; single years with no to eight failures swing the multiple from 0 to over 100.

**A one-off check does not make a screen.** A separate rule tested here, which flags a bank when it accounts for half or more of its size group's rise in problem loans, did catch one recent failure. Run every quarter since 2006, 99.8% of its flags did not fail within a year, and 364 of its 412 flags fell in a single quarter when the group's total barely moved. It has no record as a standing screen.

**Not a forecast.** A list of flagged banks today is not a list of banks expected to fail. Most flagged banks recover, raise capital or are bought.
