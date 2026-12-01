# Western Alliance Bancorporation (WAL) research

**REGINALD's research entrypoint for Western Alliance Bancorporation / Western Alliance Bank** (SEC CIK 1212545; bank RSSD 3138146). Created 2026-12-01 18:31 ET at Will's request ("create a subfile for each of these banks under REGINALD"). This is a subject folder within REGINALD for REGINALD's own WAL work (cohort, funding, rate and trigger reads), not a separate agent and **not a live per-bank STATUS**.

- **Current desk judgment and the `REG-T-02` trigger state (WAL < $78, exit rule, settled-close log):** [REGINALD STATUS](../../STATUS.md) § THRESHOLD STATUS and [`registry/REG_T02_EXIT_LOG.tsv`](../../registry/REG_T02_EXIT_LOG.tsv). **Dates:** [CALENDAR](../../CALENDAR.md).
- **Peer desk:** WAL is a peer agent at [`AGENTS/WAL/`](../../../WAL/STATUS.md). The WAL desk owns its thesis, version, EV, price targets, grading frames and single-name depth (fraud, leadership, earnings prep); they are never mirrored here. REGINALD receives the WAL desk's entries through `../WAL/REGINALD_CHANNEL.md` and ACKs them.
- **No prices here.** Prices come live from `scripts/market.py`.

## Where it stands (dated; every figure keeps its basis)

| Measure | Figure | Basis and date |
|---|---|---|
| Matrix score (0–6) | 2 (mid-pack; was 1st= on the dead v1 scale) | `BANK_EXPOSURE_MATRIX.md` v2.0, 6/30/2026 Call Report. ⚠️ The 11/07 frozen test showed no ranking skill |
| CRE concentration (SR 07-1) | **161.1%**, the lowest of the five rate-sensitive names | 6/30/2026 |
| CRE mix | Non-owner-occupied $10.05B · construction $4.03B · multifamily $0.58B · owner-occupied $1.46B | Call Report 9/30/2026 (`workbook/CRE_RCN_COHORT.tsv`) |
| Nonaccrual loans | 0.74% of loans ($488M; non-owner-occupied $173M, construction $74M) | 9/30/2026, same ledger |
| Foreclosed property (OREO) | $165M (up from $126M at 6/30); invisible to the matrix credit leg | 9/30/2026, same ledger |
| Reserve cover (ACL ÷ nonaccrual) | 105% ($513M) | 9/30/2026 |
| Reserve runway | 1.45 years | 9/30/2026 (`workbook/RUNWAY_COHORT.tsv`) |
| Charge-offs vs provision, 2026 to date | $307M charged off vs $362M provided (0.85×) | 9/30/2026 YTD (`workbook/ACL_ROLLFORWARD_COHORT.tsv`) |
| Lending to non-bank financial firms (NDFI) | 24.0% of loans, of which mortgage-related $10.77B (largely mortgage warehouse); private credit 7.68%; NDFI nonaccrual $122.5M | 9/30/2026 (`workbook/NDFI_COHORT.tsv`) |
| Unrealized securities losses | CET1 11.58% → 10.70% if counted (−0.88pp) | 6/30/2026 (`workbook/AOCI_COHORT_2026Q2.tsv`, frozen vintage) |
| Funding | Non-interest-bearing 33.8% of deposits (much of it earnings-credit mortgage-warehouse deposits); uninsured 38.1%; brokered 18.8%; reciprocal $15.16B | 6/30/2026 (`workbook/FUNDING_COHORT_2026Q2.tsv`, frozen vintage) |
| Rate sensitivity of the stock | −1.05% per +10bp on the 10-year beyond SPY; −0.62% after small caps; **−0.31% (se 0.18) beyond KRE, not distinguishable from a typical regional bank** | Daily, 8/4 → 11/30/2026, n=83 ([10Y report §3b](../../reports/2026-12-01_10Y-vs-banks/REPORT.md)) |

## What the work so far says

- **WAL does not fit the CRE pattern behind the other rate-sensitive names.** Its stock reacts to yields mostly through the regional-bank and small-cap factors (10Y report §3b).
- **Its own disclosures say rates are close to neutral for earnings.** On a gradual +100bp: net interest income +3.2%, broader earnings-at-risk +0.8%, because earnings-credit deposit costs (modelled beta 70%) and mortgage banking revenue offset. Instant +100bp: net interest income +5.9%, economic value of equity −4.4% [Q2 deck slide 11; Q2 10-Q pp88–89] ([rate-funding reconciliation](../../reports/2026-10-13_WAL_rate-funding-reconciliation.md)).
- **Its credit story is single-name, not concentration.** The matrix's 8/20 note: "its bear was always single-credit, never concentration."

## Reading list (originals stay in their homes)

| Date | Report | What it holds |
|---|---|---|
| 12/01 | [10-year vs bank stocks](../../reports/2026-12-01_10Y-vs-banks/REPORT.md) §3, §3b, §4 | Rate sensitivity; rates alone would need about −160bp to reach the `REG-T-02` exit |
| 11/07 | [Call Report run](../../reports/2026-11-07_call-report-run/REPORT.md) | Q3 cohort figures |
| 10/14 | [FY2027 earnings-path test](../../reports/2026-10-14_WAL_2027_earnings-path-test.md) · [December outcome probabilities](../../reports/2026-10-14_WAL_December_outcome_probabilities.md) | Earnings path, mortgage/ECR/credit counterevidence |
| 10/13 | [Rate sensitivity and funding reconciliation](../../reports/2026-10-13_WAL_rate-funding-reconciliation.md) · [receipt](../../domain/sources/2026-10-13_WAL_rate-funding-reconciliation-receipt.json) | Net interest income vs earnings-at-risk, securities, hedges |
| 10/07 | [Funding baseline](../../reports/2026-10-07_WQ318_funding-vs-nonbank-baseline.md) | Funding legs on one basis; mortgage warehouse |
| 9/27 | [Nano Banc failure forensics](../../reports/2026-09-27_nano-banc-failure-forensics.md) · [legal leg](../../reports/2026-09-27_nano-banc_legal-leg.md) | Failed-bank forensics; REGINALD owns its implied-loss figure, the WAL desk consumes it (§3) |
| 9/24 | [Cohort AOCI exposure](../../reports/2026-09-24_cohort_AOCI_exposure.md) | Securities marks |
| 8/13 | [MI3 cohort re-run](../../reports/2026-08-13_MI3_cohort_rerun.md) | Hidden CRE in commercial loans |
| 7/30 | [Bank-side HY attribution](../../reports/2026-07-30_bank-side-HY-attribution.md) | Why wide high-yield spreads alone are not bank transmission |
| 7/21–22 | [Q2 grade](../../reports/2026-07-21_WAL_Q2_grade.md) · [stage 2](../../reports/2026-07-22_WAL_Q2_stage2_grade.md) | Historical |

## Open questions

- What the `REG-T-02` exit would need if not rates (12/01 report §4: rates alone do not plausibly get there).
- Mortgage warehouse: a falling-rate refinancing wave raises warehouse balances and earnings-credit costs together; the net effect on the stock's rate sensitivity is not measured.

## Where to save future work

Dated reports stay in `reports/`, sources in `domain/sources/`. Add a row to the reading list here and update the "Where it stands" table only with a new dated figure, keeping the old basis visible. Single-name thesis work belongs to the WAL desk.
