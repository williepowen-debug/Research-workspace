# Flagstar Financial (FLG) research

**REGINALD's research entrypoint for Flagstar Financial, Inc. / Flagstar Bank, N.A.** (formerly New York Community Bancorp; SEC CIK 910073; bank RSSD 694904; FDIC cert 32541). Created 2026-12-01 18:31 ET at Will's request ("create a subfile for each of these banks under REGINALD"). This is a subject folder within REGINALD, not a separate agent, not a revived sub-agent and **not a live per-bank STATUS**.

- **Current desk judgment, scores and trigger states:** [REGINALD STATUS](../../STATUS.md). **Dates:** [CALENDAR](../../CALENDAR.md).
- **Peer desk:** FLG is a peer agent at [`AGENTS/FLG/`](../../../FLG/STATUS.md). The FLG desk owns its thesis, T-rows, version, EV and price targets; they are never mirrored here. Read its STATUS for single-name depth.
- **No prices here.** Prices come live from `scripts/market.py`; the FLG price ladder (`VX-REG-6.03`) state lives in STATUS.

## Where it stands (dated; every figure keeps its basis)

| Measure | Figure | Basis and date |
|---|---|---|
| Matrix score (0–6) | **6, cohort highest** | `BANK_EXPOSURE_MATRIX.md` v2.0, 6/30/2026 Call Report. ⚠️ The 11/07 frozen test showed no ranking skill (n=14) |
| CRE concentration (SR 07-1) | **327.5%**, above the 300% supervisory line; fell in every quarter from 470.5% [2023Q3] | 6/30/2026; matrix §3b (≈11pp of the fall is a 2025Q4 capital-basis step) |
| CRE mix | Multifamily $25.96B · non-owner-occupied $4.34B · construction $1.28B · owner-occupied $2.57B | Call Report 9/30/2026 (`workbook/CRE_RCN_COHORT.tsv`) |
| Nonaccrual loans | **4.81%** of loans ($2,989M; multifamily $2,125M of it) | 9/30/2026, same ledger |
| Reserve cover (ACL ÷ nonaccrual) | **29%** ($869M) | 9/30/2026. Untested warning indicator, not proof of under-reserving (matrix §1) |
| Reserve runway (ACL ÷ trailing-year charge-offs) | 2.17 years | 9/30/2026 (`workbook/RUNWAY_COHORT.tsv`) |
| Charge-offs vs provision, 2026 to date | $316M charged off vs $90M provided (3.5×) | 9/30/2026 YTD (`workbook/ACL_ROLLFORWARD_COHORT.tsv`) |
| Unrealized securities losses | CET1 13.16% → 12.25% if counted (−0.91pp) | 6/30/2026 (`workbook/AOCI_COHORT_2026Q2.tsv`, frozen vintage) |
| Funding | Federal Home Loan Bank advances 12.4% of liabilities; brokered 9.7% of deposits; uninsured 28.9% | 6/30/2026 (`workbook/FUNDING_COHORT_2026Q2.tsv`, frozen vintage) |
| Private-credit lending (PC-NDFI) | 3.44% of loans | 9/30/2026 (`workbook/NDFI_COHORT.tsv`) |
| Rate sensitivity of the stock | −1.22% per +10bp on the 10-year beyond SPY; −0.89% after small caps; **−0.67% (se 0.28) beyond KRE**, clearly name-specific | Daily, 8/4 → 11/30/2026, n=83 ([10Y report §3b](../../reports/2026-12-01_10Y-vs-banks/REPORT.md)) |

## What the work so far says

- **The concentration is shrinking; the reserve is the live concern.** CRE run-off has done the work on the ratio, but the reserve is being consumed by charge-offs faster than it is replenished (matrix §3b, §3b-ii). Three of four instruments point away from the bear case; only the coverage ratio still deteriorates, partly for the same reason the runway lengthens. The desk does not resolve that tension.
- **The rate link is the most plausible of the five names.** The largest New York rent-regulated apartment book (~$8.9B in buildings more than half regulated, FLG desk figure) cannot pass higher refinancing costs through to rents. About **$12B of loans under 3.9% reset or mature from 10/1/2026 through 2027**; the bank expects to keep 35–40% (Q3 call, third-party transcript) ([late-loan review](../../reports/2026-11-05_FLG_late-loan-review.md)).
- **Q3 multifamily late loans were mostly a bounce, not a new high.** New signals are 90+ day accruing loans (from zero to $107M), restarted modifications ($556M in H1 2026) and growing special mention. CET1 12.38% reaches the 10.5% target floor at about $1.56B pre-tax loss; the severe scenario is about $1.38B. Earnings are thin (pre-provision ~$66M in Q3), so capital and reserves absorb losses (same report; scenarios are assumptions).
- **Criticized NYC rent-regulated pool:** $4,402M against a < $4.0B line, NOT met ([10/23 boot report](../../reports/2026-10-23_boot/REPORT.md)).

## Reading list (originals stay in their homes)

| Date | Report | What it holds |
|---|---|---|
| 12/01 | [10-year vs bank stocks](../../reports/2026-12-01_10Y-vs-banks/REPORT.md) §3, §3b | Rate sensitivity and why |
| 11/07 | [Call Report run](../../reports/2026-11-07_call-report-run/REPORT.md) | Q3 cohort figures; frozen ranking test |
| 11/05 | [Late-loan review](../../reports/2026-11-05_FLG_late-loan-review.md) · [sources](../../domain/sources/2026-11-05_flg-review/) | 12-quarter path, capital capacity, reset wall |
| 10/23 | [Boot report](../../reports/2026-10-23_boot/REPORT.md) | Rent-regulated criticized-pool check |
| 10/07 | [Funding baseline](../../reports/2026-10-07_WQ318_funding-vs-nonbank-baseline.md) | Funding legs on one basis |
| 9/27 | [Cross-bank CRE transmission](../../reports/2026-09-27_cross-bank_CRE_transmission.md) | FLG is the heaviest-cited name |
| 9/26 | [CRE vulnerability top three](../../reports/2026-09-26_CRE_vulnerability_top3.md) · [loss bridge](../../reports/2026-09-26_CRE_top3_loss_bridge.md) · [dossier](../../reports/2026-09-26_CRE_top3_dossiers/dossier_FLG.md) | Collateral, reserves, conditional loss scenarios |
| 8/20 | [Matrix §3b–3c](../../BANK_EXPOSURE_MATRIX.md) | Trajectory, ACL roll-forward, runway |

## Open questions

- Why the 90+ day accruing loans qualify to keep accruing (UNKNOWN; no source splits late loans by rent regulation or maturity).
- How the 2026–2027 reset wall resolves: retained, refinanced elsewhere, modified or defaulted.
- Whether the 29% reserve cover reflects collateral already written down or under-reserving (no peer base rate for charge-off ÷ provision yet).

## Where to save future work

Dated reports stay in `reports/`, sources in `domain/sources/`. Add a row to the reading list here and update the "Where it stands" table only with a new dated figure, keeping the old basis visible. Single-name thesis work belongs to the FLG desk.
