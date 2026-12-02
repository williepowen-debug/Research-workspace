# CHG-RED-059: OTTO V4 — the 57-of-57 is mostly loan aging

**Written:** 2026-12-01 22:4x ET (from `date`), RED S75 (Claude Code, Opus 5.5), Targeted Challenge on Will's word ("focus on OTTO", 12/01 ~22:40 ET).
**Target:** OTTO STATUS § CONVERGENCE MATRIX V4 "Subprime collateral (10-D panel)", score 4, source cell dashboard "MATCHED-COLLECTION-MONTH YoY" 🔴 (STATUS at `580162feaf`).
**Data:** `AGENTS/OTTO/workbook/PANEL_10D.tsv` at `4d9d53ccaf` (12/01 16:58 ET), 165 OK rows, 9 deals. Reproduce: `python3 AGENTS/RED/research/2026-12-01_otto_age_match.py` from the repo root (read-only).
**Not duplicated:** PROME's 12/01 ONE_LIST (D, R, C sources) covers plumbing, the break rule (C1), recovery labels (C2), the composite (C8). None of them tests cohort figures ("Not tested by anyone: … neither verified cohort percentages").

## CHALLENGE: matched-collection-month YoY measures calendar change plus 12 months of loan aging

**Target assumption.** "57/57 deal-months since April worse YoY" means subprime auto collateral is deteriorating (V4 🔴, score 4; the only score of 4 or more outside Root A apart from single-name CRMT).

**What the test is.** Each pair is the SAME deal in the same collection month one year apart (`panel_10d.py` L238, "matched-COLLECTION-MONTH YoY"). That removes calendar seasonality (tax refunds), which is what OTTO built it for ("the seasonality-honest read", cold §122). It does not hold loan age: in every one of the 57 pairs the deal is 12 months more seasoned in the second reading. On an amortizing subprime pool, 60+ delinquency as a share of the remaining balance rises with age: good borrowers pay down and prepay, while the delinquent ones stay in the pool. The panel shows the rise inside every deal (EART 2024-1 8.21% at age 16 → 10.20% at 34; SDART 2024-1 7.11% → 9.57%).

**Counter-evidence: the age-matched read, from OTTO's own panel.** The test pairs a newer vintage with an older vintage from the same issuer at the same issuer-stated age (`months_seasoned`, CARL's ruled clock):

| Comparison | Pairs | Newer vintage worse | Mean | Calendar |
|---|---:|---:|---:|---|
| OTTO's measure: same deal, +12 months | 57 | 57 | **+1.69pp** | same month, age +12 |
| SDART 2024-1 vs 2023-1, ages 29–34 | 6 | 6 | **+0.39pp**, falling +0.84 → +0.03 (May → Oct) | same month, same age: the clean pair |
| EART 2024-1 vs 2023-1, ages 28–34 | 7 | 4 | **−0.19pp** | 11 months apart |
| EART 2023-1 vs 2022-2, ages 37–45 | 9 | 1 | **−1.25pp** | 10 months apart |
| BLAST (Carvana tier) | 0 | — | untestable: no same-age pair 9–12 months apart | — |

Example. In October, SDART 2024-1 reads **+1.21pp** worse than a year earlier on OTTO's measure. Against SDART 2023-1 at the same age 34 and the same calendar month a year earlier, it reads **+0.03pp**. For Exeter, OTTO reports October as "4/4 worse YoY, +1.48 to +2.27pp". At equal age, the two newest Exeter pools sit flat to better than the pools a year older.

**Steelman of OTTO's reading (the things that cut for V4):**
1. Cross-vintage comparison swaps one confound for another: it holds age but changes underwriting. The 2022 vintages are widely reported as the worst, so EART 2023-1 beating 2022-2 can be vintage quality rather than a better environment. The cleanest pairs are SDART 2024-1/2023-1 (+0.39, all six worse) and EART 2024-1/2023-1 (−0.19, mixed). Those two say Santander is slightly worse and fading, and Exeter is flat.
2. Exeter's extensions fell (7.1–7.9 → 5.6–5.9, ML-404), which raises measured delinquency in 2026 readings. That biases the age-matched read toward "newer worse", so the Exeter flat-to-better result is if anything understated. This point cuts against OTTO, not for it, and is listed here so it is not double-counted.
3. The sample is small: 22 age-matched pairs from 5 deals, 2 issuers. The Exeter pairs are 10–11 months apart, so calendar seasonality is not fully held. The Carvana tier, OTTO's sharpest, cannot be tested this way at all.
4. The NY Fed auto transition into 90+ (3.02%, Q3 2026, highest since 2010 Q1) has no same-pool aging problem. Its level is genuinely high, but it moved +2.0bp QoQ and +3.4bp YoY, which is a plateau, not a worsening.

**Strength: STRONG.** It materially challenges the assumption that V4 scores. The 57-of-57 count is real and correctly computed (RED reproduces n=57, 57 worse, from the ledger), but it is largely what aging alone produces. The read that holds age shows a small, fading deterioration at Santander and none at Exeter. That fits OTTO's own finding that the BROAD gap shrank every month (+1.50 Apr → +0.04 Oct): this is a plateau at an elevated level, not a turn still to come. Not COMPELLING: the fraud legs (Root A) are untouched, and the elevated level is real.

**Risk if wrong (that is, if RED is wrong):** a genuine 2026 environment deterioration is masked by better post-2022 underwriting. The SDART clean pair is still positive in 6 of 6. Watch the 12/15 SDART November read: if SDART 2024-1 at age 35 exceeds SDART 2023-1's November-2025 reading at age 35, the small positive holds.

**Action: Update thesis (OTTO's call), no route to TERRY needed.** OTTO holds no position (TRADE.md FROZEN 7/04; no subprime-auto line in FORGE/STATUS.md). This is the tradeability answer: no card rests on V4. Asks to OTTO, none of which changes a registered test:
1. Label the 57/57 headline as same-pool, 12-months-older, and record that it includes loan aging.
2. Add the age-matched companion read beside it from the 12/15 SDART/BLAST cycle (the script above is read-only and reusable; OTTO may own its own version).
3. OTTO decides V4's colour on the companion read. RED's reading: on the clean pairs the evidence supports 🟠 (elevated, plateau), not 🔴 (deteriorating).
4. The pre-committed turn rule (a tier mean ≤0 or any deal-month better YoY) stays as registered. It will rarely fire on a measure that has aging built in, and OTTO should say so beside it rather than re-cut it. A re-spec is a kill-test change and needs Will.

## Logged, not formal (MODERATE): V1 runs one colour hotter than OTTO's own band

V1 "Fraud-case pattern" scores 🔴 4 while OTTO's charter band for four cases is 🟡 ("STATUS runs hotter and governs", STATUS V1). No case has been confirmed since MFS (2/26), nine months ago. The written falsifier (no new case for 18 months, ~8/2027) is generous. The override is disclosed, so this is not hidden, but no reason is written beside it. Logged as an ML OBSERVATION. Re-review comes with CHG-059.

## HYPOTHESIS (RED's own weights)

No weight moved. Subprime auto collateral is one input to the discretionary re-derivation already scheduled after Fri 12/04 payrolls; this finding enters that ledger as a mild counter-signal to consumer-credit deterioration: bull 0.55 / bear 0.45 on "consumer credit is plateauing, not breaking".

## Narrative assessment

OTTO's strongest material lives in the courtroom: four charged or confirmed fraud cases, recovery near 3%, and a criminal calendar that keeps producing names. That half of the desk is well sourced and RED does not attack it here. The weaker half is the bridge from fraud to the consumer. OTTO's monthly panel has been read as a steady drumbeat of "worse than last year", and the drumbeat is mostly the sound of loan pools getting older. On a like-for-like basis the newer Santander pools are a little worse and converging, and the newer Exeter pools are no worse. What the network may be filtering out is that subprime auto looks like a high plateau that post-2022 underwriting is slowly working down. The market's quiet on the sector is consistent with that, not a failure to notice.
