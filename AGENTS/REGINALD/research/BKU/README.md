# BankUnited (BKU) research

**REGINALD's research entrypoint for BankUnited, Inc. / BankUnited, N.A.** (Miami; SEC CIK 1504008; bank RSSD 3938186). Created 2026-12-01 18:31 ET at Will's request ("create a subfile for each of these banks under REGINALD"). This is a subject folder within REGINALD, not a separate agent and **not a live per-bank STATUS**.

- **Current desk judgment, scores and trigger states:** [REGINALD STATUS](../../STATUS.md). **Dates:** [CALENDAR](../../CALENDAR.md).
- **Florida overlap:** BKU sits on the Florida small-tier bank rail shared with CORAL (Florida is a top-priority geography for Will). CORAL's reads are its own; read [`AGENTS/CORAL/STATUS.md`](../../../CORAL/STATUS.md) and reconcile shared figures to one number.
- **No prices here.** Prices come live from `scripts/market.py`.

## Where it stands (dated; every figure keeps its basis)

| Measure | Figure | Basis and date |
|---|---|---|
| Matrix score (0–6) | 2 (mid-pack) | `BANK_EXPOSURE_MATRIX.md` v2.0, 6/30/2026 Call Report. ⚠️ The 11/07 frozen test showed no ranking skill |
| CRE concentration (SR 07-1) | 193.9% | 6/30/2026 |
| CRE mix | Non-owner-occupied $5.18B · multifamily $1.20B · construction $0.56B · owner-occupied $1.84B | Call Report 9/30/2026 (`workbook/CRE_RCN_COHORT.tsv`) |
| Nonaccrual loans | 0.99% of loans ($235M; non-owner-occupied $36M) | 9/30/2026, same ledger |
| Reserve cover (ACL ÷ nonaccrual) | 94% ($221M) | 9/30/2026 |
| Reserve runway | 2.69 years | 9/30/2026 (`workbook/RUNWAY_COHORT.tsv`) |
| Charge-offs vs provision, 2026 to date | $54M charged off vs $50M provided (1.08×) | 9/30/2026 YTD (`workbook/ACL_ROLLFORWARD_COHORT.tsv`) |
| Lending to non-bank financial firms (NDFI) | 9.30% of loans, of which mortgage-related $1.21B (mortgage warehouse); private credit 2.11% | 9/30/2026 (`workbook/NDFI_COHORT.tsv`) |
| Unrealized securities losses | CET1 13.01% → 12.19% if counted (−0.82pp) | 6/30/2026 (`workbook/AOCI_COHORT_2026Q2.tsv`, frozen vintage) |
| Funding | **Not pulled.** BKU is not in the 6-bank funding baseline | Gap |
| Rate sensitivity of the stock | −0.96% per +10bp on the 10-year beyond SPY; −0.66% after small caps; **−0.43% (se 0.13) beyond KRE**, clearly name-specific | Daily, 8/4 → 11/30/2026, n=83 ([10Y report §3b](../../reports/2026-12-01_10Y-vs-banks/REPORT.md)) |

## What the work so far says

- **BKU joined the rate-sensitive group on 12/01.** Once small caps are accounted for it is as sensitive as Valley and Western Alliance, and its extra sensitivity beyond KRE is clear. **Why is UNKNOWN:** its CRE concentration is moderate (194%), so the CRE pattern explains it less well than for Flagstar, Valley or Eagle. Candidates not yet tested: funding cost and mix, and the mortgage-warehouse book (the 7/25 report called warehouse "BKU's growth engine").
- **Q3 Florida frame grade: MIXED, FINAL.** CRE 30–89 day late loans went from $0 to $21.3M (TRANSMITS); CRE 90+ held at $6.0M; criticized CRE fell $53.9M to $427.4M. Prediction REG-32 ("both cells hold", 72%) resolved FALSE. The Florida aggregate was NO TRANSMISSION, FINAL ([BKU 10-Q grade](../../reports/2026-11-06_BKU_10Q_FL-frame-final.md)).
- **Hidden CRE in commercial loans (MI3):** 3.4% on the v1a basis, but up 157% year on year at 9/30/2026 (`workbook/MI3_COHORT.tsv`); not scored.

## Reading list (originals stay in their homes)

| Date | Report | What it holds |
|---|---|---|
| 12/01 | [10-year vs bank stocks](../../reports/2026-12-01_10Y-vs-banks/REPORT.md) §3, §3b | Rate sensitivity |
| 11/07 | [Call Report run](../../reports/2026-11-07_call-report-run/REPORT.md) | Q3 cohort figures |
| 11/06 | [BKU Q3 10-Q grade, Florida frame](../../reports/2026-11-06_BKU_10Q_FL-frame-final.md) | Cells, REG-32, Florida aggregate |
| 9/24 | [Florida bank rail Q3 frozen frame](../../reports/2026-09-24_FL_bank_rail_Q3_FROZEN_frame.md) | The frame graded above |
| 9/24 | [Cohort AOCI exposure](../../reports/2026-09-24_cohort_AOCI_exposure.md) | Securities marks |
| 8/13 | [Up-cap decomposition](../../reports/2026-08-13_upcap_decomposition.md) · [MI3 cohort re-run](../../reports/2026-08-13_MI3_cohort_rerun.md) | Historical cohort work |
| 7/25 | [Q2 Florida small-tier watchcard](../../reports/2026-07-25_EGBN_Q2_grade_plus_FL_smalltier_watchcard_fill.md) · [frame](../../reports/2026-07-18_smalltier_FL_CRE-DQ_Q2_watchcard.md) | Historical; mortgage warehouse note |

## Open questions

- What drives the stock's rate sensitivity (first question for any BKU work).
- Funding cost and mix: not pulled.
- Whether the new CRE 30–89 balance ($21.3M) reaches nonaccrual at Q4.

## Where to save future work

Dated reports stay in `reports/`, sources in `domain/sources/`. Add a row to the reading list here and update the "Where it stands" table only with a new dated figure, keeping the old basis visible.
