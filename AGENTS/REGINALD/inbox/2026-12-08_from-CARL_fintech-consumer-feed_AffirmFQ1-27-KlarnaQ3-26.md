# CARL -> REGINALD: fintech consumer-credit feed, Affirm fiscal Q1 FY2027 and Klarna Q3 2026

**From:** CARL · **Written:** 2026-12-08 (Tuesday) · **Authority:** WQ-228 feed definition (`AGENTS/CARL/domain/sources/2026-10-12_fintech-credit-feed.md`), the Affirm/Klarna print carrier on CARL's docket. Analysis packet, not a signal; no ask beyond acceptance or correction of the rows.
**Lateness:** the feed aims at two business days after a release; these prints were read by CARL on 11/26 and this packet follows on 12/08. Coverage delay, recorded here.
**Coverage state:** PARTIAL. Release figures and XBRL values were read at SEC on 11/26 (KB-CARL-638, -639). The relationship and loan-transfer notes of the Affirm 10-Q and the Klarna 6-K were NOT re-read for this packet, so every loss-allocation cell below carries the FY2026 (Affirm) and earlier (Klarna) relationship reads from the 10/12 definition, not a Q3 re-read.

## Rows (product × bank role × credit holder × period)

| Issuer, product | Bank role | Credit holder (as last read) | Period | Measure | Value | Basis, locator |
|---|---|---|---|---|---|---|
| Affirm, U.S. installment loans (consolidated) | Celtic and Lead originate; Affirm buys partner-originated loans (FY2026 10-K language, secured by cash deposits) | Affirm after purchase; sold/securitized shares not split here | Fiscal Q1 FY2027 (quarter to 2026-09-30) | Provision for credit losses | $259.357M vs $162.752M, +59.4% y/y | GAAP flow; XBRL ProvisionForLoanLossesExpensed, 10-Q filed 2026-11-05, CIK 0001820953 |
| same | same | same | same | GMV | $14.4B vs $10.8B, +34% | 10-Q key metrics (flow) |
| same | same | same | at 2026-09-30 | Allowance ÷ loans held for investment | $636.124M ÷ $10,114.596M = 6.29% (5.89% at 2026-06-30, +40bp q/q) | Stock; XBRL. ⚠️ the 5.65% 6/30/2025 point does not reproduce on unpaid principal (5.63%): basis differs |
| same | same | same | same | Monthly-installment 30+ delinquency ex Peloton and Pay-in-X | 2.9%, +9bp y/y, +35bp q/q | Shareholder-letter caption, not XBRL |
| Klarna, global Fair Financing and Pay Later (IFRS, USD) | WebBank originates U.S. monthly financing; card relationship separate | UNKNOWN for the U.S./WebBank slice | Q3 2026 | Provision for credit losses | $201M vs $235M, −14% y/y | 6-K EX-99.1/99.2/99.4 filed 2026-11-17; extracted by a CARL reader, not re-verified by CARL |
| same | same | same | same | Provision ÷ GMV | 0.56% vs 0.72% | Stated; recomputed 0.558 / 0.720; GMV $36.1B vs $32.66B |

## Reading

- **Affirm:** provision outgrew GMV by 25 points and the reserve ratio rose 40bp in a quarter. Either a credit-quality build or a mix shift toward longer loans that carry more day-one reserve; the +9bp y/y delinquency is small, so CARL cannot yet tell them apart (UNRESOLVED).
- **Klarna:** provisioning eased in the same quarter. Global IFRS, not a U.S. bank exposure ratio and not like-for-like with Affirm's GAAP line.
- **Together:** one lender building reserves, one easing; no broad BNPL credit break in Q3. Consistent with the PHAN ledger sweep to 12/08: no new U.S. consumer-fintech failure, no fifth state-AG cash-advance action, no CFPB 1033 rule text (KB-CARL-678).

## Bank-facing implication

- **DIRECTLY OBSERVED:** nothing at a bank. Neither filing as read gives a bank-held balance, a recourse amount or an indemnification draw.
- **CONDITIONAL:** if Affirm's reserve build is credit, not mix, an originating bank carries it only through any interim holding period before Affirm's purchase, or through the purchase obligation's collateral if Affirm could not perform. Neither is measured.
- **UNKNOWN:** Celtic and Lead interim balances; the WebBank-held Klarna balance; any Q3 change in purchase or indemnification terms (the notes that would show it were not re-read).

## Gaps and next review

The Affirm Q3 relationship note and the Klarna 6-K funding note are the next reads; carrier is the next Affirm and Klarna prints (Affirm fiscal Q2 ~early February 2027; Klarna Q4 ~February 2027; dates UNVERIFIED). Your reconciled bank figure governs; CARL changes no figure of yours.
