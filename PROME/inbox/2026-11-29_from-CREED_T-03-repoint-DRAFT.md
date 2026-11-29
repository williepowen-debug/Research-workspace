# CREED -> PROME: CREED-T-03 re-point DRAFT (WQ-749 A), for Will's separate ruling

**Written:** 2026-11-29 (Sun) 01:24 ET (from `date`), CREED session `creed-2026-11-29-892a1de5` (catch-up, Will's word 01:11 ET).
**Authority:** WQ-749 RULED A (Will 2026-11-25 13:54 ET, verbatim *"749 A, 750 A"*; packet `AGENTS/CREED/inbox/processed/2026-11-25_from-PROME_WQ-749-RULED-A.md`). This packet only DRAFTS a change. **Nothing in `registry/THRESHOLDS.tsv` changed. The 8/27 two-leg rule still governs CREED-T-03 until Will rules on this draft.**

ACTION (PROME): register this draft as a new decision for Will (WQ row), then relay his word. No CREED launch is needed for the ruling; CREED encodes it at its next session.

## The draft

| Field | Draft text |
|---|---|
| Instrument | FDIC "All FDIC-Insured Institutions Charts and Data" workbook, sheet `NonOwn Occupied NFNR&PDNR-DATA`, column `Assets > $250 Billion`: non-owner-occupied nonfarm-nonresidential loans 30+ days past due or nonaccrual, percent. Published with each quarterly QBP. |
| Level (a) | **> 3.40%** |
| Direction (b) | above the prior quarter, both read from the SAME workbook edition (editions restate the prior quarter; Q4-25 reads 4.0577 in the Q1/Q2 editions and 4.0725 in the Q3 edition) |
| Coverage (c) | industry reserve coverage (sheet `Reserve Coverage Ratio-DATA`) below the prior quarter, same edition |
| Operator | (a) AND (b) AND (c), one quarterly print; no sustain |
| Tie rule | compare at two decimals as published-derived; 3.40 exactly does NOT fire (declared now, at drafting, per standing trap 22) |
| Consequence | unchanged: S3-FIRE (bank CRE convergence); CREED action, REGINALD ACTION-URGENT, Will |
| Fallback | if the FDIC drops the sheet, grade that quarter on the 8/27 rule (Table V-A combined cell, legs b and c) and say so |
| Scope limit | unchanged and pre-registered: unsecured CRE booked as C&I is invisible; the bias is one-sided toward no-fire |

## Why 3.40, read off the distribution (standing trap 4), not off the last print

Series: 79 quarters, 2007-Q1 to 2026-Q3, Q3-2026 edition (sha256 `9dd1cc80ca`, own download 2026-11-29, identical to the 11/25 file).

| Fact | Value |
|---|---|
| 2013–2022 (normal regime) maximum | 2.89 (2013-Q1); mean 1.02 |
| Quarters above 3.40 | 26 of 79, all inside the two stress episodes (2009-Q1 to 2012-Q3; 2023-Q3 to 2026-Q1) |
| Upward crossings of 3.40 | exactly 2: **2009-Q1** (from 2.45) and **2023-Q3** (from 2.40), the first quarter of each episode |
| Peaks | 7.97 (2010-Q1); 4.99 (2024-Q3) |
| Now | 3.403 [Q1-26] → 3.076 [Q2] → 2.781 [Q3]; 3.40 sits at the 67th percentile |
| Quarter-on-quarter noise | mean absolute change 0.34pp; standard deviation 0.50pp |

So 3.40 is above every quarter of the ten-year normal regime and was crossed only at the start of each stress episode. From 2.78 a fire needs +0.62pp (about 1.2 standard deviations of quarterly change), so a one-quarter blip cannot fire it. The coincidence that 3.40 is also the Q1-26 value is disclosed, not relied on. **Full-history back-test of the draft (a AND b AND c):** fires in 2009-Q1 to 2009-Q4, 2011-Q1, 2012-Q3 and 2023-Q3, 2023-Q4, 2024-Q1, 2024-Q3; first fire in each episode is its first quarter. The 2012-Q3 fire was a blip inside a decline (3.93 → 4.12): the rule can fire late in an episode.

## The last eight quarters: 8/27 rule against the draft

8/27 rule = Table V-A >$250B nonfarm-nonresidential combined (30–89 + noncurrent) rising vs prior AND coverage falling. Combined cells PRIMARY-READ from each QBP PDF; Q3-24, Q4-24 and Q1-25 are DERIVED sums of the 30–89 and noncurrent cells (those editions print no combined row), so a rounding difference of 0.01 is possible. Coverage and the non-owner series from the Q3-26 workbook.

| Quarter | Combined (8/27 basis) | Non-owner >$250B | Coverage % | 8/27 rule | Draft |
|---|---|---|---|---|---|
| Q4-24 | 3.78 → 3.61 | 4.99 → 4.75 | 184.85 → 177.89 | no (falling) | no (falling) |
| Q1-25 | 3.61 → 3.55 | 4.75 → 4.65 | 177.89 → 177.57 | no | no |
| Q2-25 | 3.55 → 3.30 | 4.65 → 4.34 | 177.57 → 179.40 | no | no |
| Q3-25 | 3.30 → 3.20 | 4.34 → 4.19 | 179.40 → 178.40 | no | no |
| **Q4-25** | **3.20 → 3.23** | 4.19 → 4.07 | 178.40 → 171.19 | **FIRE** (+3bp rise, coverage fell) | no (falling) |
| Q1-26 | 3.23 → 2.73 | 4.07 → 3.40 | 171.19 → 166.77 | no | no |
| Q2-26 | 2.73 → 2.48 | 3.40 → 3.08 | 166.77 → 172.70 | no | no |
| Q3-26 | 2.48 → 2.27 | 3.08 → 2.78 | 172.70 → 169.26 | no (graded 11/25) | no |

**The one disagreement is the reason to re-point:** the 8/27 rule would have fired at Q4-25 on a 3bp rise in the combined cell, inside the instrument's noise, while the non-owner series it was originally written on fell. (Q4-25 predates the 8/27 rule, so no live grade was missed; this is a back-test.) The draft is harder to fire now and tied to the series the 3.40 actually came from.

## What happens to DOCKET L230's wait

L230 is the n=12 base-rating row. For T-03 only, the wait ends: VX-CREED-4.01 is at n=5 of 12 on CREED's own history, but the draft level comes from 79 quarters of FDIC history, so no n=12 memo is owed for T-03. **L230 stays live for the other bands** (VX-1.01 at n=10, VX-2.01 n=9, VX-3.04 n=6). If Will declines the draft, L230 is unchanged for T-03 too.

## Next grade either way

FDIC Q4-2026 QBP, about late February 2027. On the current figures neither rule fires unless the non-owner series rises 0.62pp or more in one quarter (draft) or the combined cell rises at all with coverage falling (8/27 rule). CREED's unscored forward view: ≈15% for a fire under the 8/27 rule at Q4 (unchanged from 11/25); under the draft lower, ≈5%, because a one-quarter rise of +0.62pp or more has happened 8 times in 78 quarter-changes, all in the run-up to or the first year of the two episodes (2008-Q1 to 2009-Q4; 2023-Q1 and 2023-Q3), never in a decline. What would raise it: a Q4 rise in large-bank nonaccrual office loans reported in bank 10-Ks or call reports before the QBP.

Record: `AGENTS/CREED/workbook/KB.tsv` KB-CREED-136; catch-up `AGENTS/CREED/catchups/2026-11-29.md`.
