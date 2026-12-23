# Are regional banks really coping? Bank loans against securitized loans, by property type and region

**Owner:** BOND (lead). **Executed by:** REGINALD (Part B, bank side) and CREED (Part S, securitized side), one session each, separately. **Frozen:** 2026-12-23, before either desk looked; the commit is the freeze. **DOCKET:** line 1838.
**Bounds:** $0, free primary sources only. No position, card, score, gate, threshold or registered forecast moves. No trade proposal.
**Files beside this one:** `roster.tsv` (142 banks, 130 of them LOCAL, fixed), `metro_counties.tsv` (45 counties), `build_roster.py`.

## 1. The question
BOND's 12/22 joined read said regional banks are coping, because their troubled property loans fell to 1.89% from 2.15% in a year. That figure cannot see a loan the bank quietly renews. A securitized loan is harder to renew quietly, and its status is public loan by loan.

**So: in the same property type and the same region, where securitized loans are failing, do the banks' own early-warning signs show the same trouble building?**
- If banks' figures and their early warnings are both steady there, coping gains real support.
- If their troubled figure is steady but early warnings are rising, the calm figure is probably late.
- If their troubled figure is rising there too, they are not coping in that cell.

A gap in LEVEL between the two sides proves nothing by itself: securitized loans hold more offices and hotels, are larger, and are often interest-only. Verdicts use changes.

## 2. What already exists: do not redo it
| Desk | Delivered 12/22 | Reuse |
|---|---|---|
| REGINALD | Tier-wide troubled rate (140 banks), names, Flagstar and Valley payoff history, 18 10-Qs by keyword | `reports/2026-12-22_refinancing-leg/refi_bulk.py` (loader and formulas) |
| REGINALD | Modification tables for 14 banks, Valley and EagleBank 10-Q reads (11/06) | `reports/2026-11-06_re-modification-screen.md`, `reports/2026-11-06_VLY-EGBN_10Q_reads.md` |
| CREED | 35.3% refinancing-test failure nationally and by type; Florida 14.4%; 2026 outcomes nationally | `scripts/absee_refi_wall.py`, `scripts/absee_office_screen.py fetch`, `scripts/absee_county_screen.py` |

New here: the region split, one definition applied to both sides, a year-earlier securitized reading, and criticized loans at 19 banks.

## 3. Cells: two property types, five regions
**Types.** The Call Report has only two usable lines, so these set the grid:
| Cell type | Bank side (Call Report) | Securitized side (tape property code) |
|---|---|---|
| **MF** apartments | Multifamily (1460) | MF, MH |
| **NOO** other investor-owned property | Non-owner-occupied nonresidential (F161) | OF, RT, LO, IN, WH, MU, SS |

Office cannot be separated in the Call Report. CREED also reports NOO split into office, retail, hotel, other; REGINALD records office only where a 10-Q gives it. Construction, owner-occupied, co-op, and land are out on both sides.

**Regions.** Chosen for enough balance on both sides and different local causes.
| Region | Definition | Why | LOCAL banks: number, MF $B, NOO $B at 9/30/2026 |
|---|---|---|---|
| NYC | the 22 counties in `metro_counties.tsv` | rent rules, offices | 30 · 48.2 · 52.4 |
| FL | state | Will's priority; best on CREED's test | 12 · 5.1 · 24.5 |
| CA | state | largest bank balance; offices | 48 · 37.5 · 75.6 |
| TX | state | no rent rules, heavy apartment building | 33 · 7.9 · 36.0 |
| DC | the 23 counties in `metro_counties.tsv` | federal offices | 7 · 1.8 · 5.3 |

The regional reasons are BOND's rationale for the choice, not findings.

**Bank roster (fixed; do not add or drop banks).** Assets $1B to $250B, at least $0.5B of MF plus NOO at 9/30/2026, and at least 60% of branch deposits in one region (FDIC Summary of Deposits, 6/30/2026). `LOCAL` is the primary group. `NATIONAL` (12 banks) is BOND's judgment that a bank lends well outside its branches: run it only as a sensitivity. **Flagstar is not on the roster** (58% of deposits in NYC). Report it on its own line, with and without it in NYC MF; the verdict uses the cell without it. BOND saw balances and deposits only, never loan quality, when building this.

## 4. Dates, the same on both sides
| Point | Bank side | Securitized side |
|---|---|---|
| Now | Call Report 9/30/2026 | newest tape per trust filed 2026-10-10 to 2026-11-05 |
| Year earlier | Call Report 9/30/2025 | newest tape per trust filed 2025-10-10 to 2025-11-05 |
| Criticized loans | 10-Q at 9/30/2026 against 12/31/2025, both printed in that one 10-Q | none |

Do not use later tapes in any verdict. Name the retrieval date and any restated bank. Follow banks back by charter; a bank missing a year earlier leaves BOTH dates and is listed. Flag any bank whose MF plus NOO grew over 25% in the year (likely merger) and rerun its cell without it; if the cell's result changes, the cell is UNCLEAR.

## 5. Part S: CREED
**Source:** SEC Form ABS-EE, exhibit 102. Fields: `propertyState`, `propertyCounty`, `propertyZip`, `propertyTypeCode`, `reportPeriodEndActualBalanceAmount`, `paymentStatusLoanCode`, `maturityDate`, `postModificationMaturityDate`, `lastModificationDate`, `mostRecentSpecialServicerTransferDate`, `mostRecentMasterServicerReturnDate`, `workoutStrategyCode`, `liquidationPrepaymentCode`, `DefeasedStatusCode`.
**Perimeter:** live, not defeased, all properties in one region and one cell type. Report the dollars dropped as multi-region, mixed or untyped.
**Placing a loan in NYC or DC:** state plus county name, ignoring case and the word "County", with Manhattan = New York, Brooklyn = Kings, Staten Island = Richmond. County blank: use the ZIP code's county, then the city. Still unplaced: drop it and report the dollars. The existing county script places Florida only, so this needs new code.
**"Last 12 months"** counts back from each tape's own reporting-period end. Dollars add trust pieces; counts merge them (existing `groups()` rule).

For each cell and both dates compute, by balance, each loan once:
| Measure | Definition |
|---|---|
| **S2, what a bank would have to report** | 90 or more days late, OR in foreclosure, OR past maturity and not performing, OR modified in the last 12 months. Exclude property already taken over (REO): banks book it elsewhere |
| **S1, all trouble** | S2, OR past maturity but still paying, OR in special servicing, OR taken over (REO) |
| **Hidden part = S1 minus S2** | the trouble a bank could carry without reporting it. The core number of this part |

Show the hidden part split into past maturity but still paying, special servicing only, and REO only. Check the payment-status code meanings against the form's own code list and print the mapping used (CREED's script reads 4 as matured and performing, 5 as matured and not performing). Foreclosure and REO come from the workout code. A blank status is judged on the paid-through date, as the script already does.

**Also, once each:**
1. **What happened at maturity.** Loans alive in the year-earlier tape, maturing 11/1/2025 to 9/30/2026, status in the current tape: paid off, extended, past due and unpaid, discounted, unknown. By cell where there are 10 or more loans, otherwise by type nationally. An extension is a new later date, whether or not the tape calls it a modification.
2. **What is next.** The existing 1.25 times refinancing test for loans due 2027 and 2028, by cell. Context only, no verdict.
3. **Three sensitivities on S1 and S2:** loans under $25M after merging pieces (closer to a bank loan); only trusts present at both dates; NOO without hotels.

**Output:** `AGENTS/CREED/research/data/2026-12-23_bank-vs-securitized_S.tsv`: `cell, date, loans, balance_musd, s2_musd, s2_pct, matured_paying_musd, special_servicing_only_musd, reo_only_musd, s1_musd, s1_pct, variant` (`primary` or the sensitivity name).

## 6. Part B: REGINALD
**B1, troubled loans, both dates, LOCAL roster, by cell.** Source: FFIEC CDR bulk Call Reports. RCFD first, else RCON. Roster is keyed on FDIC certificate; map to RSSD from the bulk file.
| Piece | MF | NOO |
|---|---|---|
| Balance | 1460 | F161 |
| Not accruing interest | 3501 | F183 |
| 90+ days late, still accruing | 3500 | F181 |
| Modified in 12 months for a borrower in difficulty, now paying | K160 | K162 |
| **B1 = the three above over balance** | | |
| **Early warning E1: 30 to 89 days late** | 3499 | F179 |
| Net charge-offs, year to date | 3588 less 3589 | C897 less C898 |

Keep the three pieces separate: a modified loan leaves the count after 12 months even if nothing improved. A blank is missing, not zero: a bank missing any B1 or E1 item at either date leaves that cell at both dates, and is listed. **Two changes to `refi_bulk.py` before reuse:** its `g()` adds a blank as zero, and its `ITEMS` list lacks the recovery items 3589 and C898, so charge-offs would come out gross.

**E2, criticized loans** (special mention plus substandard plus doubtful, amortized cost): 19 banks marked `READ-10Q` in the roster, one table from each Q3 10-Q, both dates. Use the bank's own classes and copy the class name. Map to MF or NOO only when the class is that type; if a bank prints one combined property class, record it as `COMBINED`. A class that includes construction or owner-occupied loans is `COMBINED`, with that noted.
- A cell's E2 is usable when the banks with a matching class hold **30% or more** of the cell's LOCAL balance. If not, use the region's figure for all listed banks (MF, NOO and COMBINED added), tag it `REGION`, and apply it to both cells. If those banks hold under 30% of the region's LOCAL balance, E2 is missing.
- From the same filing, record only if printed: criticized office loans; modified dollars by term extension; what happened to loans that matured (left, renewed, extended). Do not hunt for them.
- **Order if time runs short:** Valley, East West, BankUnited, Prosperity, EagleBank, Provident, Cathay, Seacoast, Frost, John Marshall, Dime, Citizens Business (CVB), Amerant, Texas Capital, OceanFirst, Banc of California, Southside, ConnectOne, Columbia. **Stop at the end of the session wherever you are and name the unread.**

**Known distortion:** Banc of California's figure includes loans held for sale. Report CA with and without it. Report every cell with and without its largest bank.

**Output:** `AGENTS/REGINALD/reports/2026-12-23_bank-vs-securitized/B.tsv`: `cell, date, banks, balance_musd, nonaccrual_musd, pd90_musd, modified_musd, b1_pct, e1_musd, e1_pct, nco_ytd_musd, variant`; and `E2.tsv`: `bank, class_as_filed, mapped_to, date, balance_musd, criticized_musd, accession`.

## 7. How the two sides are made comparable
| Issue | Treatment |
|---|---|
| Denominator | outstanding balance of the same type and region, same date, both sides |
| Failure | B1 against S2. "Not accruing" has no tape field; 90+ days late, foreclosure or matured and not performing is the stand-in |
| Extension or modification | a modification in the last 12 months counts on both sides; the bank line covers only borrowers in difficulty who are now paying, the tape does not say, so S2 may run slightly high. A renewal the bank calls ordinary is invisible in B1; its securitized twin shows as matured-and-paying or special servicing, in S1 only |
| Exercising an extension option already in the contract | not a failure on either side |
| Good loans leaving first | a rate can rise with no new damage. **In section 8, "rose" means the rate rose AND the dollars rose. "Up no more than" looks at the rate alone.** |
| Mix, loan size | CREED's three sensitivities; the level gap is reported, never a verdict |

## 8. Verdict rules, fixed now. BOND applies them; neither desk grades
**Step 1. Is the cell a test?** It counts only if ALL hold: 20 or more securitized loans and $500M or more; 5 or more LOCAL banks and $1.0B or more; and securitized stress is present: **S1 is 5.0% or more now, or rose 1.0 point or more.** Too small = `THIN`. No stress = `CALM`. Neither is evidence about banks.

**Step 2. Each testing cell gets the first line that fits, top to bottom:**
| Result | Rule (points of balance; B1 and E1 over the year, E2 over nine months) |
|---|---|
| **VISIBLE** (contradicts) | B1 rose 0.50 or more |
| **HIDDEN** (contradicts) | B1 did not rise 0.50, and at least one: E2 rose 1.00 or more; E1 rose 0.25 or more; modified share rose 0.25 or more |
| **COPING** (supports) | B1 up no more than 0.10; E1 up no more than 0.10; modified share up no more than 0.10; and E2 available and up no more than 0.50 |
| **UNCLEAR** | anything else, including E2 missing |

A result that changes when the cell's largest bank (by 9/30/2026 cell balance) is removed becomes UNCLEAR and is named as that bank's story. In CA, do the same for Banc of California.

**Step 3. Overall**
| Order | Reading | Rule |
|---|---|---|
| 1 | **UNINFORMATIVE** | fewer than 5 testing cells (any VISIBLE or HIDDEN cell is still named, as a local fact) |
| 2 | **CONTRADICTED** | three or more cells VISIBLE or HIDDEN, across two or more regions, and at least a third of testing cells |
| 3 | **SUPPORTED** | two-thirds or more of testing cells COPING, and no more than one VISIBLE or HIDDEN |
| 4 | **LOCAL TROUBLE** | at least one cell VISIBLE or HIDDEN, and neither line above fits |
| 5 | **UNINFORMATIVE** | half or more of the testing cells UNCLEAR |
| 6 | **MIXED** | none of the above |

Read top to bottom; the first that fits stands. MF and NOO in one region share banks, so cells are not independent: this is a rule for reading the table, not a statistical test.

**Maturity outcomes are a cross-check only.** If three or more banks disclose them and most show borrowers leaving 5 points less often than a year earlier, BOND says so beside the verdict. With fewer than three it is an anecdote.

**What each reading would do.** SUPPORTED: BOND drops "weakest evidence" from the bank line. CONTRADICTED: BOND withdraws "coping as a group". LOCAL TROUBLE: BOND names the places. UNINFORMATIVE or MIXED: the line keeps its present caveat and this method is not rerun before the 12/31 Call Reports. No score moves in any case.

**BOND's expectation before looking (unscored judgment):** local trouble 35%, supported 25%, uninformative 25%, mixed 10%, contradicted 5%.

## 9. What was already known at the freeze
National rates on both sides; Flagstar, Valley, EagleBank, BankUnited, SouthState and Banc of California trouble rates; Valley's modified apartment loans rising in Q3; EagleBank's criticized apartment loans falling in Q3; CREED's Florida and by-type refinancing results. So the NYC, DC and CA cells are partly foreseeable. The tapes' S1 and S2 by region, and B1, E1 and E2 by cell, had not been computed.

## 10. Blind spots
1. **Branch deposits are not loan locations.** A Texas bank can lend in Florida. No free table maps most bank property loans by place.
2. **Large lenders are missing:** banks over $250B, multi-region banks (SouthState, Zions, Western Alliance, M&T, Santander), and all of private credit and insurers.
3. **Securitized means registered trusts only.** Private single-loan deals, CRE CLOs, Freddie Mac and Fannie Mae are not in it; the MF cells may be small.
4. **A bank can mis-grade a loan.** Then E2 is quiet too, and COPING would be wrong. This test catches slow recognition, not concealment.
5. **Loans sold or repaid by another lender** leave the bank's figures. That trouble moved; it did not end.
6. **Criticized change is nine months,** the rest twelve.
7. **Rates are not isolated as the cause** anywhere here.

## 11. Effort and delivery
- **One session each.** Do the main table first (REGINALD: B1 and E1, then E2. CREED: S1 and S2, then maturity outcomes, then the rest). Deliver what is done and mark the rest `NOT RUN`. No second session without BOND's join.
- **Work blind to each other.** Do not open the other desk's result until yours is committed.
- **If a definition cannot be executed as written,** use the nearest one, say so in the memo, and give the result both ways if cheap. Do not change a line in section 8.
- **Sites:** check `PROME/registry/SITE_STOPS.md` first. The FFIEC website is stopped; the separate CDR data service (`cdr.ffiec.gov`) answered REGINALD on 12/22. The FDIC API answers but limits rapid requests (one HTTP 429 to BOND on 12/23): page in bulk.
- **Send:** a one-page memo to `PROME/inbox/` with a copy to `AGENTS/BOND/inbox/`: the table path, what is not run, anything that surprised you. Facts only; BOND applies section 8 and writes the join.
- A finding on a listed bank that is material by itself still goes to TERRY under your own rules.

## 12. Review record
One blind read on 12/23 found five blocking gaps (rose against up, merger reruns, county placement, blank items, missing recovery items) and four minor ones. All nine are fixed above. The fixes have not been read again.
