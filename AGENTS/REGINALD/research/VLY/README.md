# Valley National Bancorp (VLY) research

**REGINALD's research entrypoint for Valley National Bancorp / Valley National Bank** (SEC CIK 714310; bank RSSD 229801). Created 2026-12-01 18:31 ET at Will's request ("create a subfile for each of these banks under REGINALD"). This is a subject folder within REGINALD, not a separate agent and **not a live per-bank STATUS**. VLY has no peer desk; REGINALD covers it.

- **Current desk judgment, scores and trigger states:** [REGINALD STATUS](../../STATUS.md). **Dates:** [CALENDAR](../../CALENDAR.md).
- **No prices here.** Prices come live from `scripts/market.py`.

## Where it stands (dated; every figure keeps its basis)

| Measure | Figure | Basis and date |
|---|---|---|
| Matrix score (0–6) | 3 (4th of 14) | `BANK_EXPOSURE_MATRIX.md` v2.0, 6/30/2026 Call Report. ⚠️ The 11/07 frozen test showed no ranking skill |
| CRE concentration (SR 07-1) | **319.5%**; **~292% excluding co-op loans** (about 25pp is co-op lending at 12% LTV, low-loss) | 6/30/2026; matrix §3e (DERIVED) |
| CRE mix | Multifamily $9.02B (includes ~$1.8B co-ops) · non-owner-occupied $11.00B · construction $2.67B · owner-occupied $8.00B | Call Report 9/30/2026 (`workbook/CRE_RCN_COHORT.tsv`) |
| Nonaccrual loans | 0.96% of loans ($511M; non-owner-occupied $163M, multifamily $65M) | 9/30/2026, same ledger |
| Reserve cover (ACL ÷ nonaccrual) | 113% ($580M) | 9/30/2026 |
| Reserve runway | 5.16 years | 9/30/2026 (`workbook/RUNWAY_COHORT.tsv`) |
| Unrealized securities losses | CET1 12.28% → 11.54% if counted (−0.74pp) | 6/30/2026 (`workbook/AOCI_COHORT_2026Q2.tsv`, frozen vintage) |
| Funding | **Not pulled.** VLY is not in the 6-bank funding baseline | Gap |
| Private-credit lending (PC-NDFI) | 3.31% of loans | 9/30/2026 (`workbook/NDFI_COHORT.tsv`) |
| Rate sensitivity of the stock | −1.10% per +10bp on the 10-year beyond SPY; −0.64% after small caps; **−0.48% (se 0.14) beyond KRE**, clearly name-specific | Daily, 8/4 → 11/30/2026, n=83 ([10Y report §3b](../../reports/2026-12-01_10Y-vs-banks/REPORT.md)) |

## What the work so far says

- **The New York apartment book is the thinnest-covered part of the loan book.** NYC non-co-op multifamily: Manhattan $0.8B and NY ex-Manhattan $2.4B, both with rental income covering payments **1.24×**, the weakest in Valley's multifamily book (Florida/Alabama 1.45×, New Jersey 1.41×) [Q2 deck s30]. Rent-regulated exposure is about **1/6 of Flagstar's** (broadest reading ~$1.5B with at least 21% regulated units) ([VLY CRE transmission](../../reports/2026-09-27_VLY_CRE_transmission.md)).
- **Stock measures improve, flow measures do not.** Criticized and classified loans and concentration improved in Q2, while new nonaccruals, multifamily 30–89 day late loans (+$92M) and distress modifications clustered (same report).
- **The Q2 payment-delay block did not pay off.** The ~$108M CRE payment-delay block was very likely modified again in Q3; Q3 three-month CRE modifications were $186M (payment delay $141M, rate reduction $41M) ([VLY/EGBN 10-Q reads](../../reports/2026-11-06_VLY-EGBN_10Q_reads.md)). A REGINALD 11/01 newness claim on non-owner-occupied 30–89 was corrected there.
- **Office:** $3.0B (11% of CRE). Q2 maturities of $1,457M: 74% renewed by Valley itself, which is not a third-party refinancing.

## Reading list (originals stay in their homes)

| Date | Report | What it holds |
|---|---|---|
| 12/01 | [10-year vs bank stocks](../../reports/2026-12-01_10Y-vs-banks/REPORT.md) §3, §3b | Rate sensitivity and why |
| 11/07 | [Call Report run](../../reports/2026-11-07_call-report-run/REPORT.md) | Q3 cohort figures; frozen ranking test |
| 11/06 | [VLY and EGBN Q3 10-Q reads](../../reports/2026-11-06_VLY-EGBN_10Q_reads.md) | Six asks, modifications, correction |
| 11/01 | [Q3 Call Report: VLY, EGBN, HBAN](../../reports/2026-11-01_Q3-call-report_VLY-EGBN-HBAN/REPORT.md) | First Q3 read |
| 9/27 | [VLY CRE transmission](../../reports/2026-09-27_VLY_CRE_transmission.md) | CRE composition, co-ops, rent regulation, office, maturities |
| 9/27 | [News sweep EGBN, VLY, PFBC](../../reports/2026-09-27_news_sweep_EGBN_VLY_PFBC.md) | Historical news review |
| 9/26 | [Challengers dossier](../../reports/2026-09-26_CRE_top3_dossiers/dossier_CHALLENGERS.md) | VLY as a challenger to the top three |
| Q1 | [VLY Q1 2026 earnings brief](../../earnings_briefs/VLY_Q1_2026.md) | Historical |

## Open questions

- Funding cost and mix (brokered, uninsured, Federal Home Loan Bank): not pulled; needed before saying anything about the funding side of its rate sensitivity.
- Whether the re-modified Q2 payment-delay block reaches nonaccrual.
- How much of the rate sensitivity is the NYC multifamily book versus the New Jersey and Florida books.

## Where to save future work

Dated reports stay in `reports/`, sources in `domain/sources/`. Add a row to the reading list here and update the "Where it stands" table only with a new dated figure, keeping the old basis visible.
