# Loan-level feasibility check for OTTO's Invisible Exit test: READOUT

**Date:** 2026-12-02, 00:08–00:10 ET (`date`) | **Commission:** Will, DEWEY chat 2026-12-02 00:08 ET, "Okay lets begin with 1" | **Plan (written and committed before any pull):** `PLAN.md`, commit `d1ca5d2f4a` | **Verdict: GO** (pre-registered rule) | Author-tested; no independent read.

## Key finding
The SEC loan-level file for a public subprime auto trust carries, for every loan ever in the pool, the repossession flag, the charged-off amount, the borrower's state and the extension count, and its totals reconcile to the trust's own monthly report to the cent on balances, delinquency buckets and extensions. **Charged-off loans stay in the file with their repossession flag, so one month's file holds the trust's whole charge-off history:** EART 2022-3 has 9,897 charge-offs since 2022, 71.4% flagged repossessed, 28.6% not (as of the October 2026 file). ⚠️ "Not repossessed" is NOT "the borrower left": see Caveats.

## Source
- **Loan file:** Exeter Automobile Receivables Trust 2022-3 (CIK 1931330), Form ABS-EE filed 2026-12-01, accession 0000929638-26-004460, `eart2022-3_exhibit102.xml`, 119,507,333 bytes, sha256 `bbb27adb…925ee78d`, reporting period 10/01–10/31/2026 `[PRIMARY: SEC EDGAR, https://www.sec.gov/Archives/edgar/data/1931330/000092963826004460/]`.
- **Trust report for the same month:** Form 10-D filed 2026-12-01, accession 0000929638-26-004525, `eart2022-3_exhibit991.htm`, sha256 `06c4c2e4…3c6af853442` `[PRIMARY: SEC EDGAR]`.
- 55 ABS-EE filings exist for this trust (submissions JSON, read 2026-12-02), i.e. monthly since 2022.

## Grades against the plan

| Test | Result | Grade |
|---|---|---|
| F1 file exists | ABS-EE with EX-102 filed monthly; newest filed 12/01 for October | YES |
| F2 fields | (a) `repossessedIndicator` (b) `chargedoffPrincipalAmount` (c) `repossessedProceedsAmount`, `recoveredAmount` (d) `obligorGeographicLocation` (e) `paymentExtendedNumber`, `modificationTypeCode` (f) `currentDelinquencyStatus` (days), `zeroBalanceCode`, `zeroBalanceEffectiveDate`. 64 fields in all, incl. credit score, income and employment verification codes, payment-to-income, vehicle make, model, year and value | YES |
| F3 populated, count | 33,977 records (every loan since closing); core fields filled on 100%. Outstanding loans 11,664 = trust report's 11,664 receivables | YES |
| F4 reconciles | see table below | YES (recoveries PARTIAL) |
| F5 scale | 119.5 MB, 13.3 s download, 5.4 s parse per deal-month | — |

**F4 detail (October 2026):**

| Measure | Trust report (10-D) | Loan file | Gap |
|---|---|---|---|
| Beginning balance | $145,077,053.05 | $145,077,053.05 | 0 |
| Ending pool balance | $137,163,341.66 (from 17.50% = $24,003,584.79) | $137,163,341.68 | $0.02 |
| Liquidated receivables in period | $3,422,922.01 | $3,424,694.16 (239 loans) | +0.05% |
| 31–60 days late | 1,451 / $22,066,183.46 | 1,451 / $22,066,183 | 0 |
| 61–90 days | 697 / $11,278,472.43 | 697 / $11,278,472 | 0 |
| 91–120 days | 298 / $4,647,156.17 | 298 / $4,647,156 | 0 |
| Principal extended in period | $8,195,864.72 | $8,195,865 (550 loans, end balance) | 0 |
| Net liquidation proceeds | $708,904.28 (gross $955,350.25 less $246,445.97 recovery fees) | `recoveredAmount` on charged-off loans $703,207 | −0.8%; field meanings not yet pinned |

## What one month shows (instrument description, not a thesis reading)
- October charge-offs: 239 loans; 147 flagged repossessed ($2.39M), 92 not ($1.03M). Top states: TX 41, CA 22, FL 18.
- Repossession proceeds arrive mostly in the charge-off month (220 of 343 proceeds rows are 2026 charge-offs), with a tail on 2023–2025 charge-offs. The file therefore lets a loan be followed after charge-off.
- Per the plan, no skip-share trend, state comparison or cross-deal figure was computed. One month of one deal measures nothing about the thesis.

## Caveats that shape the full study
1. **No repossession is not skip.** Other routes to a charge-off without a repossession: bankruptcy, a charge-off by policy before the car is found (and repossessed later), insurance total loss, cram-down. Exeter's charge-off policy must be read from the prospectus, and each loan followed forward.
2. **Right-censoring.** The flag is as of the file; recent charge-offs may still be repossessed. Compare charge-off cohorts at equal age.
3. **Borrower state:** whether `obligorGeographicLocation` is the state at origination or current is not established here (Reg AB II definition to read). A borrower who left the country would still show a US state either way.
4. **Coverage:** public shelves only. Tricolor (144A) and most private lenders file no loan data. Field use may differ by issuer: Santander, Bridgecrest (Carvana) and AmeriCredit (GM Financial) files are unchecked. Santander and Bridgecrest report no recovery rate in their 10-Ds (OTTO, 8/14); whether their loan files do is the most valuable next check.
5. **Recovery fields:** `repossessedProceedsAmount` and `recoveredAmount` overlap on 231 loans and neither sums to the report's gross; definitions to pin before any severity measure.

## Reproduce
For trust CIK 1931330: `data.sec.gov/submissions/CIK0001931330.json` → ABS-EE accession → `<archive>/eart2022-3_exhibit102.xml`; parse with `parse_ex102.py` in this folder (`python3 -I parse_ex102.py ex102.xml out.tsv`, prints fill counts); compare to the same month's 10-D Exhibit 99.1. SEC contact string from `scripts/sec_contact.py`. Raw files are not kept (re-fetchable from EDGAR).

## Process Report
**Pulls:** 1 submissions JSON, 1 filing index, 4 files (EX-102, EX-103, ABS-EE cover, 10-D Ex-99.1). No refusals. **Data gaps:** field definitions (state, recovery fields) not read. **Confidence:** High on presence and reconciliation (exact matches); Medium on recovery-field meaning. **Next:** one file each from Santander, Bridgecrest and AmeriCredit (about 20 s each), then a pre-registered study design for Will.
