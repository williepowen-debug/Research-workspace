# Bank side of the bank-against-securitized comparison (Part B)

**Owner:** REGINALD. **Run:** 2026-12-23, blind to CREED's half (nothing under `AGENTS/CREED/` dated 12/23 was opened before this commit). **Spec:** `AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/COMPARISON_SPEC.md`, commit 84ee0c3a80, followed as written. **DOCKET:** line 1838.
**This is not a verdict.** Section 8 is BOND's to apply, and its Step 1 needs CREED's S1. No score, gate, threshold, forecast or position moved.

## Main table: change over the year to 9/30/2026
LOCAL banks, points of balance, with dollars. B1 = not accruing + 90 days late and accruing + modified in 12 months. E1 = 30 to 89 days late. E2 = criticized loans, 12/31/2025 to 9/30/2026. Reported figures, summed; not a model.

| Cell | Banks used / roster | Balance $M | B1 | B1 change | Modified change | E1 change | E2 change (basis) | Bank-side condition met |
|---|---|---|---|---|---|---|---|---|
| NYC-MF | 22/30 | 45,272.8 | 1.488 to 1.709 | +0.221, +$164.5M | -0.268 | +0.042 | -0.571 (region) | none: B1 up more than 0.10 |
| NYC-NOO | 22/30 | 47,726.6 | 1.570 to 0.959 | -0.612, -$236.4M | -0.269 | +0.183, +$94.8M | -0.571 (region) | none: E1 up more than 0.10 |
| FL-MF | 10/12 | 4,742.4 | 0.686 to 0.187 | -0.499, -$19.5M | -0.085 | -0.113 | -2.431 (region) | all four steady |
| FL-NOO | 10/12 | 23,033.6 | 1.438 to 0.877 | -0.562, -$108.9M | -0.064 | -0.085 | -2.431 (region) | all four steady |
| CA-MF | 31/48 | 33,528.0 | 0.486 to 0.967 | +0.481, +$172.2M | +0.227 | **+0.332, +$114.0M** | -1.307 (region) | early warning rose (E1) |
| CA-NOO | 31/48 | 66,038.8 | 1.467 to 1.056 | -0.410, -$202.6M | -0.504 | -0.125 | -1.307 (region) | all four steady |
| TX-MF | 23/33 | 6,536.9 | 1.441 to 2.496 | **+1.056, +$69.4M** | -0.364 | -0.192 | missing | B1 rose 0.50 or more |
| TX-NOO | 23/33 | 29,453.3 | 0.940 to 1.074 | +0.134, +$68.4M | +0.046 | +0.067 | missing | none: B1 up more than 0.10, E2 missing |
| DC-MF | 5/7 | 1,487.3 | 5.182 to 12.458 | **+7.276, +$98.8M** | +3.776 | +2.264, +$32.7M | -0.721 (region) | B1 rose 0.50 or more |
| DC-NOO | 5/7 | 4,354.9 | 5.221 to 2.700 | -2.520, -$114.4M | -2.840 | -0.010 | -0.721 (region) | all four steady |

Flagstar, own line: apartments B1 7.939 to 9.392 on $25,964.6M (dollars -$1.3M; modified +$263.6M); other investor property 9.907 to 10.109 on $4,335.3M. NYC-MF with Flagstar: B1 +0.255.

## What changes when a bank is taken out
| Cell | Rerun | Effect |
|---|---|---|
| **CA-MF** | without banks that grew over 25% | B1 +0.512, crossing 0.50 (first-fitting line moves from early-warning to B1) |
| CA-MF | without Banc of California (also the largest) | B1 +0.304, E1 +0.393, modified +0.037: still early-warning on E1; E2 goes missing |
| CA-MF | **desk extra:** without Preferred Bank | E1 -0.071; the modified share then carries the condition at +0.293 |
| **NYC-MF** | without Valley (largest) | B1 +0.085: all four steady. Without growers: B1 +0.071 but E1 +0.147 |
| NYC-NOO | without Valley; without growers | E1 +0.123; +0.227: same line |
| FL-NOO | without City National Bank of Florida (largest) | E1 +0.107: no longer all steady |
| **CA-NOO, DC-NOO** | without the largest bank | B1, E1 and modified stay steady, but **E2 coverage falls under 30%, so E2 goes missing**. Whether that counts as a changed result is BOND's call |
| TX-MF | without Prosperity; without growers | B1 +1.518; +1.641: same line |
| **TX-MF** | **desk extra:** without Frost | B1 only +0.246; E1 becomes +0.291 |
| DC-MF | without EagleBank (largest) | B1 +0.648, +$12.9M: same line, but 4 banks and $795.7M |

## What drives the three cells that moved
- **TX-MF is one loan.** Frost has $54.939M of apartments 90+ days late (zero a year earlier), 79% of the cell's dollar rise. The same $54.939M was in the modified AND 30-to-89-day lines at 6/30/2026. Frost's 10-Q (accession 0000039263-26-000056) prints $54,939K of non-owner-occupied loans modified by payment delay in the prior 12 months and more than 90 days late or nonaccrual at 9/30. So a modification failed within months. That it is one loan is inferred from the matching figure. The spec's largest-bank test does not catch this: Frost holds only $298.1M of the cell.
- **CA-MF is two banks.** Banc of California B1 +$78.4M ($70.0M of it modified). Preferred Bank late loans $7.9M to $143.1M, more than the whole cell's E1 rise, and nonaccrual zero to $80.0M. Poppy Bank adds $31.9M modified.
- **DC-MF is EagleBank first, MainStreet second.** EagleBank B1 $59.7M to $145.7M while its apartment book shrank from $1,051.2M to $691.7M. MainStreet late loans $2.6M to $39.0M.

## Criticized loans (E2)
All 19 filings were read. Eighteen print both dates. **Prosperity prints 9/30/2026 only in its 10-Q**, so it is left out and Texas falls to 20.8% coverage: E2 missing. Both ways, as section 11 asks: taking Prosperity's year-end from its 10-K (accession 0001193125-26-077437: $367.7M criticized of $5,593.8M graded) lifts coverage to about 35% and gives Texas -1.24 points. No Texas condition changes.

| Point | Detail |
|---|---|
| Coverage, own type | NYC-MF 22.3%, NYC-NOO 19.2%, FL-MF 4.3%, FL-NOO 6.2%, **CA-MF 27.8%**; none in CA-NOO, TX, DC |
| Coverage, region | NYC 57.1%, FL 42.1%, CA 35.6%, TX 20.8%, DC 44.7% |
| **CA-MF denominator** | 27.8% of the full LOCAL roster, 31.2% of banks usable in B1. The spec says "the cell's LOCAL balance"; the table uses the roster. On the other reading CA-MF uses its own type: -1.284. Same condition |
| EagleBank by collateral | Its MD&A splits criticized income property by type, at principal, so it was not used as the class table. **Apartments $175.6M to $211.8M; as a share of the 10-K and 10-Q apartment books, 19.0% to 36.8%.** Everything else fell, office $107.9M to $47.3M. The region figure of -0.721 therefore hides a rise in exactly the DC-MF cell |
| EagleBank conflict | Its October deck showed $248M apartments criticized, not $211.8M (my 11/06 read). Unresolved; the 10-Q is used |
| Combined classes | OceanFirst and BankUnited include construction. OceanFirst says acquired Flushing loans were re-graded, which raised its line. Columbia and Prosperity leave purchased credit-deteriorated loans outside the grades (Prosperity $472.6M) |
| Class mapping | Seacoast, Frost, Banc of California, Columbia: COMBINED by tie to the Call Report balances, not by a printed definition. Texas Capital: contents not defined, so COMBINED |

Office, only where printed: EagleBank above; BankUnited office substandard and still accruing $128.2M from $162.4M, special mention zero from $26.8M. **NOT RUN:** a sweep of modified dollars by term extension, and maturity outcomes beyond the Valley figures delivered 12/22 (one bank, an anecdote).

## Banks that could not be read
- **39 of 130 LOCAL banks leave every cell**, NYC 8, FL 2, CA 17, TX 10, DC 2, by the spec's own rule that a blank is missing. All 39 filed the short Call Report (form 051) at 9/30/2026. 38 leave the modified lines (K160, K162) blank at both September dates; OptimumBank, which moved to the short form, is blank only at 9/30/2026. Every one is filled in June. My reading, not checked against the form's instructions: the short form asks for them only in June and December. List: `dropped_banks.tsv`.
- **The effect is small.** Desk extra with all 130 banks and June modified figures in both years: NYC-MF +0.198, NYC-NOO -0.486, FL-MF -0.467, FL-NOO -0.523, CA-MF +0.420, CA-NOO -0.295, TX-MF +0.772, TX-NOO +0.148, DC-MF +6.470, DC-NOO -2.093. No cell meets a different condition.
- Bank Hapoalim and Bank of China (NATIONAL) have no filing under their roster certificates in the bulk files.

## Points for BOND to settle (reported, not repaired)
1. The blank rule removes the smaller banks everywhere and leaves DC at exactly the five-bank minimum.
2. Does Step 1's minimum apply to the reruns? Without EagleBank, or without Forbright, DC has four banks.
3. Does losing E2 coverage in a rerun count as a changed result (CA-NOO, DC-NOO)?
4. The coverage denominator (CA-MF).
5. A single bank that is not the largest can carry a cell (Frost). The rule tests only the largest.

## What this side cannot show
- Branch deposits are not loan locations: a Texas bank's apartment loan may be in Florida.
- A bank that grades its own loans kindly reads as coping. Falling criticized balances are the banks' own judgment.
- A renewal the bank calls ordinary is in none of these figures.
- Loans sold, moved to held-for-sale or charged off leave the count. EagleBank did all three.
- Banks over $250B, multi-region banks and private lenders are outside the roster.

## Source, vintage and checks
- FFIEC CDR bulk Call Reports (`cdr.ffiec.gov`), retrieved 2026-12-23 10:49 ET, files stamped updated 12/15/2026. sha256 begins: 9/30/2026 `c47427bfdc14`, 9/30/2025 `812d14043a77`, 6/30/2026 `074404fccb7c`, 6/30/2025 `766e833b0b4c`.
- 10-Qs for 9/30/2026 from SEC EDGAR, retrieved 12/23; accessions in `E2.tsv` and `tenq_index.json`.
- **Possible restatements:** nine LOCAL banks in the main table have a 9/30/2025 filing last updated after 11/20/2025: Poppy, City National of Florida, Seacoast, Forbright, Frost, Apple, Spencer, BCB and Cross River (`submission_dates.tsv`). The originals are not in hand, so what changed is unknown.
- **Checked:** one cell (TX-MF) recomputed with separate code at both dates, exact match. Roster counts match the spec. Class totals compared with Call Report balances for all 19 banks.
- **Not checked:** the other nine cells by separate code; no outside reader has seen this.

## Files
`B.tsv` and `E2.tsv` (spec format) · `changes.tsv` · `conditions.tsv` (arithmetic only) · `E2_cells.tsv` · `E2_class_notes.tsv` · `bank_detail.tsv` · `dropped_banks.tsv` · `submission_dates.tsv` · `b1_cells.py`, `e2_criticized.py`, `conditions.py`. Variants starting `desk_` are mine, not the spec's.
