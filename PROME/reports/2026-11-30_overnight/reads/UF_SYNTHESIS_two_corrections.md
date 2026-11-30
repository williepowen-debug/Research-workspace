# Independent read: two pending corrections to the United Fidelity synthesis

**Verdict:** ACCEPT WITH RESIDUE. Both corrections are supported; both need rewording.

**File under review:** `PROME/reports/2026-11-11_united-fidelity-follow-up/SYNTHESIS.md`. Unchanged since commit 499319f5cb (`git log`); clean in `git status`. Line numbers below are as of that commit.
**Reader:** an independent reader launched by PROME (context cf672e9c), 2026-11-30, from about 00:35 to 01:05 ET. Read-only. This file is the only write to the repository.
**Network:** one plain HTTPS GET, 2026-11-30 00:51 ET, to `https://www.occ.gov/static/enforcement-actions/eaAA-ENF-2026-42A.pdf`. It returned HTTP 200, application/pdf, 547,867 bytes, sha256 `cf7a93a5…fd102700`. The text was extracted with pdfminer into the scratchpad, which is not durable. Nothing else was fetched.
**Tags:** VERIFIED (checked at the artifact) · INFERRED · SEARCH-NOT-FOUND · UNKNOWN.

---

## Correction 1: the 1.54× figure

### (a) The sentence as it stands, line 82 (Addendum 2 table, row "What the buildings are worth")
> "No appraisal is public. On 23 matched property rows: bank debt at origination $1,336.3M against county value $865.0M (1.54×, gap $471.4M); the bank's own origination values $1,572.6M (debt 85.0% of value). The Green Street apartment index was 19% to 22% below its 2022 peak in 2026 readings (report G line 89; search snippets, pages not fetched); applied to the bank's values, as arithmetic only, that gives 1.05× to 1.09×"

The tag cell reads: "Two rough markers, neither a current value; the numerator is debt at origination, not current debt. The largest gap row (TB Northlake, $76.2M) may combine a loan set that belongs to another property (report G line 104)".

### (b) Evidence

| # | Claim | Exact artifact | How checked | Observed | Tag |
|---|---|---|---|---|---|
| 1 | The 11/11 figure reproduces from its own data | `PROME/reports/2026-11-11_united-fidelity-follow-up/G-matched-properties.csv`, 23 strong or probable rows that carry a county value | Recomputed in Python from the CSV | 23 rows; debt $1,336.32M; county value $864.96M; HMDA property value $1,572.57M; ratio 1.545; gap $471.36M | VERIFIED |
| 2 | What is being compared | `G-values-and-population.md` line 25 (value basis) and line 87 ("Debt is origination totals, not balances") | Read | Numerator: HMDA origination amounts for 2021 to 2025, in this sample mostly 2022 and 2023. Denominator: the latest public assessor figure on each parcel. That is the Florida just value on the 2026 roll, the Indiana assessed value for tax year 2026, the Franklin County OH base value (INFERRED to be 100% market, a 2023 reappraisal rolled forward), or the North Carolina assessed value (reappraisal year varies by county). So the two sides carry **different dates**: debt at origination against a 2026 assessment. Balances, the 2024 lien releases and the Q3 2026 charge-offs are not netted | VERIFIED (the basis as stated by the researcher) |
| 3 | DEWEY re-based the figure on 11/28 | `AGENTS/DEWEY/output/2026-11-28_ufb-bh-projects-county-records.md` lines 16 and 23–34; script output `AGENTS/DEWEY/research/2026-11-28_ufb-county-records/recompute_ratio.txt` | Read, then recomputed from the CSV with DEWEY's two subtractions | **A**, dropping the Northlake 2022 cash-out refinance set ($46.815M debt, $52.005M bank value): debt $1,289.50M, ratio **1.491**, gap **$424.54M**, debt over bank value 0.848. **B**, also dropping the Emerson 2022 cash-out refinance set ($14.275M, $16.465M): debt $1,275.23M, ratio **1.474**, gap **$410.27M**. My figures match DEWEY's file | VERIFIED (the arithmetic) |
| 4 | The basis for dropping the Northlake set | DEWEY 11/28, row Northlake (line 16): the 2022 refinance set is "very likely New Northlake's own loan", the seller's, "INFERRED to have been repaid at the warranty-deed sale; release not read" | Read | The removal rests on an **INFERRED** repayment. If the refinance was never repaid, Northlake debt goes back up (DEWEY's upper bound is $335,200 per unit) | INFERRED |
| 5 | The old caveat "the Northlake set may belong to another property" | DEWEY 11/28 line 16 ("refuted: the only >149-unit complex in tract 18057110600 is Northlake (parcel scan, VERIFIED)") and line 55 (Noble Manor, the one residual candidate, "weak") | Read | The line-82 caveat is superseded. Both loan sets are on Northlake; one was the seller's | VERIFIED by DEWEY at the parcel layer (relayed) |
| 6 | The basis for dropping the Emerson set | DEWEY 11/28 line 18 ("Sample $66.81M → $52.54M (INFERRED)") | Read | The removal is INFERRED: the refinance was on a 100–149 unit property, and its repayment at sale is not read | INFERRED |
| 7 | The Naples row holds | `PROME/reports/2026-11-28_united-fidelity-outside-report/NAPLES-CHAIN_2026-11-29.md` lines 13–14; DEWEY addendum, lines 117–126 | Read | Recorded 2023 mortgages are $22,260,000 and $4,770,000, total $27.03M. The CSV carries $27.04M (HMDA midpoints). The row's debt is confirmed at the recorded documents, which PROME read in copies Will downloaded; DEWEY did not re-read them | VERIFIED (PROME at the document; relayed here) |
| 8 | The 23 rows still stand as rows | DEWEY 11/28 table; recompute output "n 23" | Read | No row is added or removed. Two rows are re-valued (Northlake; Emerson under B). Millstone (Noblesville SI) debt is unchanged at $81.375M, and DEWEY records that it is matched | VERIFIED |
| 9 | Later evidence on value: recorded prices | DEWEY 11/28 lines 31–34 (Indiana sales disclosures C29-2022-0011037 and C29-2022-0008691; the Collier appraiser's sales file); the Naples deed stamp ($211,400, i.e. $30.2M), NAPLES-CHAIN line 12 | Read | Northlake $75.0M (2022), Millstone $89.0M (2022), Naples $30.2M (2023). Price over county value: 1.85×, 1.68×, 1.59×. Debt over price: 0.93×, 0.91×, 0.90×. **County values understate these three buildings.** DEWEY's own limit: these are peak prices between co-investors, about 90% lent by this bank, so they are a weak test of value | VERIFIED by DEWEY (relayed); Naples price VERIFIED by PROME at the deed |
| 10 | DEWEY's "roughly 1.15× to 1.19×" (the recorded prices marked down 19% to 22%) | DEWEY 11/28 line 34 | Recomputed | **Not reproduced as a three-property figure.** The three together come to 0.918 debt over price, so 1.13× to 1.18× after the markdown. Per property: Northlake 1.15–1.19, Millstone 1.13–1.17, Naples 1.10–1.15. DEWEY's range equals Northlake alone. Do not carry it without a basis | INFERRED (method unknown) |
| 11 | The Green Street arithmetic after the re-base | CSV recompute | Computed | Debt over (bank value × 0.81 or × 0.78): 1.047 to 1.087 under both A and B. Still **1.05× to 1.09×**. Unchanged | VERIFIED (arithmetic) |
| 12 | The bank's own origination values after the re-base | CSV recompute | Computed | A: $1,520.6M (debt 84.8%). B: $1,504.1M (84.8%). The line's "$1,572.6M (85.0%)" changes with the re-base | VERIFIED (arithmetic) |
| 13 | PROME has already acted on the supersession elsewhere | `AGENTS/HOMER/inbox/processed/2026-11-28_from-PROME_154x-superseded-by-county-records.md`; `memory/2026-11-28.md` line 23; DOCKET line 1127 note of 11/28 23:19 ET ("OWED BY PROME: the SYNTHESIS.md line 82 correction") | Read | HOMER corrected its own file to 1.49× (1.47× with Emerson) on 11/29 (`PROME/inbox/processed/2026-11-29_from-HOMER_fix-now.md` line 27). SYNTHESIS line 82 and `G-values-and-population.md` line 11 still carry 1.54× | VERIFIED |
| 14 | A method gap that cuts in an unknown direction | DEWEY 11/28 line 53 and Suggestions: HMDA 2020 and 2021 use 2010 census tracts, and the 11/11 sample matched on 2020 tracts | Read | The sample could not see Emerson's 2020 and 2021 loans, and it may miss other 2021 loans on matched properties. Whether those loans are still outstanding, and so whether the total debt is understated, is UNKNOWN | UNKNOWN |
| 15 | No later work changes the figure again | `memory/2026-11-29.md` (only line 53 names the correction as owed); REGINALD 11/29 memos and `AGENTS/REGINALD/reports/2026-11-29_preopen-UF-legs/` (grep for 1.54, 1.49, county) | grep | No later re-base found. REGINALD's ~$2.6B asset discount (First Citizens, 11/27) is bank-wide, not a property marker | SEARCH-NOT-FOUND |

### (c) Proposed replacement, line 82 value cell

> No appraisal is public. Same 23 matched property rows, re-based by DEWEY on 2026-11-28 (`AGENTS/DEWEY/output/2026-11-28_ufb-bh-projects-county-records.md`). The bank's debt at origination (HMDA loan amounts, 2021 to 2025) is $1,289.5M against $865.0M of county value (the latest assessor figures, mostly the 2026 roll): **1.49×, gap $424.5M**. That removes from TB Northlake a 2022 cash-out refinance of $46.8M, which was the seller's loan and, INFERRED, was repaid at the November 2022 sale (no release read). If Emerson's 2022 refinance of $14.3M was also repaid, the figure is 1.47×, gap $410.3M. The 11/11 figure here, 1.54× ($1,336.3M, gap $471.4M), counted the Northlake seller's refinance and the buyer's purchase loan as both owed. The bank's own origination values for these rows are $1,520.6M (debt 84.8%). Three rows have a recorded sale price: Northlake $75.0M (2022), Millstone $89.0M (2022) and Naples $30.2M (2023, confirmed at the recorded deed and mortgages). On those three the price ran 1.59× to 1.85× the county value and the bank lent 0.90× to 0.93× the price. So county values understate these buildings. Those prices, however, were set at the 2022 to 2023 peak, between co-investors, with about 90% lent by this bank. That makes them a weak test of value. Green Street's apartment index was 19% to 22% below its 2022 peak in 2026 readings (search snippets). Applied to the bank's values, as arithmetic only, that gives 1.05× to 1.09×.

**Proposed tag cell:**

> Rough markers; none is a current value. Debt is at origination, not current balance: 2024 lien releases and Q3 2026 charge-offs are not netted. County values are dated 2026; the loans are dated 2021 to 2025. The loan-to-property links are census-tract matches, and no recorded mortgage was read except at Naples. The 2021 loans were matched on the wrong tract vintage (DEWEY), effect UNKNOWN. The old Northlake caveat ("another property") is refuted at the parcel layer.

### (d) Still unknown
- Whether the Northlake and Emerson refinances were repaid at the sales. This decides 1.49× against 1.54× at the Northlake row: no release has been read.
- Current balances on any row.
- Loans the 2010-tract mismatch hid.
- Who controls the "Pedcor-addressed" buyers. Naples's buyer is managed by a Birge entity (NAPLES-CHAIN item 4). That affects line 85's group labels, not line 82's ratio; it is noted here and not fixed.

---

## Correction 2: Addendum 3 and the OCC directive

### (a) The sentences as they stand

The sentence WALTER and DEWEY name, line 111, in the bullet "The supervisory clock":
> "No OCC action dated after 10/13 is published and no directive under the prompt-corrective-action rules has ever been PUBLISHED (a directive, like a later examination report or written notice, would not necessarily be public, so its absence from the record is not its absence in fact; …)"

WALTER card SIG-W-20261129-003 (`AGENTS/WALTER/research/2026-11-29_boot/cards-001-003.json`) says only that "The PCA item contradicts PROME's own SYNTHESIS Addendum 3 (11/16) text". DEWEY names the sentence above (`AGENTS/DEWEY/output/2026-11-27_second-bank-screen.md` line 8). REGINALD names lines 29 and 45 (`PROME/inbox/processed/2026-11-29_from-REGINALD_fix-now.md` lines 39–40).

**Adversarial finding: the named sentence is not the real defect.** Taken literally it was true when written (11/16), and probably true until 11/27. The directive was absent from the OCC's 10/22 and 11/24 monthly releases (DEWEY, `2026-11-28_sponsor-creditors.md` lines 43–46). It was first seen in the OCC search late on 11/27, with no document posted (DEWEY, second-bank screen line 8). The sentence's own parenthesis already allowed for an unpublished directive.

What the directive actually **overtakes** is the rest of the same bullet, line 111:
> "binding since 10/30: the brokered bar, no distributions or management fees, no asset growth, expansion approvals, OCC monitoring, and the discount-window limit … Capital plan due Mon 2026-12-14; OCC decision about Fri 2027-02-12 (60 days, extendable); next notice event Mon 2027-02-01 … If no acceptable plan arrives, the provisions for significantly undercapitalized banks apply, which let the OCC require a sale or recapitalization."

It also overtakes the 10/30 branch on line 107 ("If a waiver ran to 10/30, that date began a NEW bar …").

Outside Addendum 3 it overtakes line 29 ("it is not 'significantly' undercapitalized", "undercapitalized by rule since Fri 2026-10-30") and line 45 (plan "due about Mon 2026-12-14").

### (b) Evidence

| # | Claim | Exact artifact | How checked | Observed | Tag |
|---|---|---|---|---|---|
| 1 | A directive is listed: AA-ENF-2026-42 of 9/17, amended AA-ENF-2026-42A on 9/29, both terminated 11/27 | DEWEY `AGENTS/DEWEY/output/2026-11-27_second-bank-screen.md` lines 8 and 78 (OCC EASearch, read 11/27 about 23:52 ET); PROME `PROME/reports/2026-11-28_regulator-tempo/SOURCE_CHECK_2026-11-28.md` line 12 | Read | Both list it, and both say terminated 2026-11-27 | VERIFIED by DEWEY and by PROME at the listing (relayed) |
| 2 | **DEWEY did not read the primary text** | DEWEY second-bank screen line 78 ("VERIFIED (listing); text UNKNOWN") and line 157 ("The OCC listing gives the PCA directive's existence but no document") | Read | DEWEY read the listing only. Its 11/28 creditors leg read the monthly releases and NR 2026-106, not the directive | VERIFIED |
| 3 | PROME read the amended text on 11/28 | `PROME/reports/2026-11-28_united-fidelity-outside-report/CHECK_2026-11-28.md` row 6 | Read | PROME quotes "capital category is critically undercapitalized", gives the plan due date 10/4 and the deposit cap at the 9/17 level, and records that "brokered" does not appear. **No copy was saved in the repository** (`find`/`grep` for `ENF-2026-42` finds no PDF) | VERIFIED (PROME's read); copy SEARCH-NOT-FOUND |
| 4 | The primary text, read by this reader | occ.gov `eaAA-ENF-2026-42A.pdf`, fetched 2026-11-30 00:51 ET, HTTP 200 | Extracted text and read in full (15 pages) | Quotes in the next table | VERIFIED |
| 5 | The 9/17 original is not public | Only the amended PDF is cited anywhere (outside report; CHECK row 6). I did not request `eaAA-ENF-2026-42.pdf` (one-request limit) | — | The 9/17 text, including whether it already stated "critically undercapitalized", is UNKNOWN. The amendment says it "fully replaces and supersedes the Prior Directive" | UNKNOWN |
| 6 | When it became public | DEWEY `2026-11-28_sponsor-creditors.md` lines 43–46; REGINALD preopen REPORT line 79 | Read | It was in neither the 10/22 (NR 2026-93) nor the 11/24 (NR 2026-104) release. There is no Wayback capture. The termination date of 11/27 suggests it was posted at or after the closing | VERIFIED (absent from the releases); posting date INFERRED |
| 7 | The bank was closed on 2026-11-27 | DEWEY `2026-11-28_sponsor-creditors.md` line 47 (OCC NR 2026-106); `CHECK_2026-11-28.md` rows 7–8 | Read | Closed by the OCC 11/27, FDIC receiver, First Citizens the buyer. **Every date in the line-111 clock after 11/27 is moot** | VERIFIED (relayed) |
| 8 | The filed ratios and the OCC category do not reconcile | `CHECK_2026-11-28.md` row 6; SYNTHESIS line 29 (total capital 7.26%, Tier 1 6.64%, leverage 5.82%, CET1 4.74%) | Read | The filed ratios read "undercapitalized". The OCC stated "critically undercapitalized" as of 9/29. On public data the two do not reconcile | VERIFIED as two documented facts; resolution UNKNOWN |
| 9 | When the brokered bar started | 12 CFR 337.6, as relayed on SYNTHESIS line 29; the directive does not mention brokered deposits | grep of the extracted text for "brokered": 0 matches | The directive is silent on brokered deposits. That the 337.6 bar ran from the OCC's written category determination (no later than 9/29, possibly 9/17) and not from 10/30 is **INFERRED** from rule text. No source states it, and how a written OCC category interacts with the later Call Report notice event under 6.3(b) is UNKNOWN (REGINALD's domain) | INFERRED |

**The directive's words (First Amended PCA Directive, AA-ENF-2026-42A, signed "Digitally Signed, Dated 2026.09.29", Leslie Chumbley, Director for Special Supervision; VERIFIED at occ.gov 11/30):**

| Article | Verbatim |
|---|---|
| Recitals | "the Bank's Prompt Corrective Action ("PCA") capital category is critically undercapitalized pursuant to 12 U.S.C. § 1831o and 12 C.F.R. Part 6" · "the OCC issued a PCA Directive to the Bank on September 17, 2026 ("Prior Directive")" · issued "in response to the Bank's request in writing pursuant to 12 C.F.R. § 6.24", and "fully replaces and supersedes the Prior Directive" |
| III(1) | "By no later than October 4, 2026, the Bank shall submit an acceptable Capital Restoration Plan …" |
| IV(1) | "By no later than October 4, 2026, the Board shall submit a sale of shares plan … so that the Bank will be adequately capitalized after the sale" |
| V(1) | "Effective immediately upon the issuance of this Directive, the Bank must comply with all PCA provisions … that automatically apply …". It lists capital distributions, management fees, average total assets, acquisitions, branches and new lines, payment on subordinated debt, and "covered transaction[s]" |
| V(2)(b)–(d) | The deposit-rate limit (the highest documented rate in its market); "the Bank may not allow its total deposits as of the close of business each day to exceed the total deposits held by the Bank as of the close of business September 17, 2026"; no correspondent deposits without non-objection |
| V(3)(d), (f), (h)(iv) | Each needs the Director's prior non-objection: "make, increase, renew, or extend any commercial loan"; asset sales over $250,000; transfers to "Non-Independent Parties", including "any director, officer, or employee of any subsidiary or affiliate of Pedcor Financial, LLC, or Pedcor Investments, LLC". These are prior-approval requirements, not outright bars. The outside report's "bars" overstates them |
| VIII(3) | Deposit-account reports for subsidiaries, affiliates and insiders as of 9/11, 9/18 and 9/25, then weekly from 10/2 |
| "brokered" | Absent from the text (0 matches) |

### (c) Proposed replacement

Replace the line-111 bullet from "binding since 10/30" to "…release is about Thu 11/19" with the following. Keep "The deposit rate cap (337.7) has applied since 2023".

> **The supervisory clock: overtaken (corrected 2026-11-30).** The OCC had issued a prompt corrective action directive to the bank on 2026-09-17 (AA-ENF-2026-42). It was replaced on 2026-09-29, at the bank's written request, by a First Amended directive (AA-ENF-2026-42A). Both were terminated on 2026-11-27, the day the OCC closed the bank (OCC NR 2026-106; FDIC receiver; First Citizens the buyer). Neither was in the OCC's 10/22 or 11/24 monthly releases (DEWEY). The listing was first seen 11/27, and the amended text is posted at occ.gov (read by PROME 11/28; independent reader 11/30). The 9/17 original is not public. The amended directive states the bank's capital category "is critically undercapitalized". That is worse than the "undercapitalized" its filed 9/30 ratios show, and public data do not reconcile the two. The directive:
> - required a capital restoration plan and a sale-of-shares plan "By no later than October 4, 2026";
> - applied the automatic restrictions from issuance (distributions, management fees, asset growth, acquisitions and new lines, payments on subordinated debt);
> - capped total deposits at the 9/17 close of business and limited deposit rates;
> - required the OCC's prior non-objection for any new, renewed or extended commercial loan, any asset sale over $250,000, and any transfer to Pedcor-linked parties.
>
> It does not mention brokered deposits. The 10/30 deemed-notice clock this bullet carried therefore did not describe what bound the bank: binding since 10/30, the plan due 12/14, the OCC decision about 2/12/2027 and the next notice event 2/1/2027. The restrictions bound from 9/17 or 9/29. The brokered bar under 337.6 most likely ran from the OCC's written category determination, no later than 9/29, not from 10/30 (INFERRED from rule text; no source states it). Every later date is moot since the 11/27 closure. The earlier sentence that no prompt-corrective-action directive had been published was true when written: the directive was outside the monthly releases and appeared only at or after the closing.

**Line 107, consequential edit:**
> If a waiver ran, the new bar began no later than the OCC's written category determination (9/29 at the latest; INFERRED), not on 10/30.

**Lines 29 and 45 (REGINALD's lines, outside Addendum 3; same evidence):**
- The "not significantly undercapitalized" and "undercapitalized by rule since 10/30" clauses rest on a condition that is now false: a written OCC notice did exist.
- The plan date was 10/4, not 12/14.

### (d) Still unknown
- The 9/17 original's text.
- Whether the bank filed the 10/4 plans and what the OCC did with them.
- Why the OCC's category (critical) and the filed ratios (undercapitalized) differ. An amended 9/30 Call Report or the inspector general's material loss review (about 2027-05-27) may settle it.
- Whether a brokered-deposit waiver existed (unchanged).
- The exact start of the brokered bar.

---

## Noted, not fixed

1. **Weak-bank pool, two populations (DOCKET line 1127, CATO RC29-1; DEWEY corrected its report on 11/29, commit 9e903e65a3).** SYNTHESIS.md makes **no claim this split affects**. I grepped for pool, weak, MidFirst, Newtek, Texas, small bank, lookalike, other bank and sector. The only hits are line 60 ("No finding here … supports a sector conclusion"), which is consistent with the split, and line 112 ("None of REGINALD's 14 banks is in this position"). REGINALD's 14 are its own named list (`AGENTS/REGINALD/reports/2026-11-16_UFB-and-FHLB-deeper-read.md` line 94), not DEWEY's pool. The synthesis predates the pool (11/28). VERIFIED by grep. The split matters for the final bank write-up DOCKET line 1127 owes, not for this file.
2. **Other overtaken lines (outside both corrections; the corrections alone would leave the file internally inconsistent):**
   - Line 12, Answer row 2, says "OCC order 2023-031 ACTIVE" and "Latest OCC public record is dated 2026-10-13".
   - Line 38 says the consent order is "Active".
   - Line 46 says "Next public source: the OCC's November enforcement release".
   - The file nowhere says the bank failed on 2026-11-27.
3. **Adjacent open Addendum 3 defect** (DOCKET line 1127, note of 11/18): line 106's "zero brokered reciprocal deposits (RCONG803) every quarter" should be dated 12/2021 to 6/2026, with 9/30 blank. The "10 of 11 quarter-ends" applies only to the $727.85M cap. It is not part of either correction here, and it is still uncorrected.
4. **Process:** PROME's 11/28 read of the directive saved no copy in the repository, and this reader's extract is in a non-durable scratchpad. If the correction quotes the directive, save the PDF or its text beside the CHECK file first.

## Brief and launch-message accuracy
- The launch message calls this "a directive … dated 9/17, found by DEWEY". DEWEY found the **listing**. The readable primary is the **9/29 amended** directive; the 9/17 text is not public. The 10/4 plan date and the "critically undercapitalized" category come from the 9/29 text.
- The launch message says the directive "is said to contradict a sentence in Addendum 3". The named sentence ("never published") is literally defensible. The contradicted content is the 10/30-keyed clock in the same bullet, plus §1 lines 29 and 45.
- Line numbers 82 and 101 in the launch message are correct.
