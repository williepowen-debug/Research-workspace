# Forecast report 2, 2026-12-04

**WQ-619 A, monthly.** Written 2026-12-04 10:43 ET (`date`) by PROME prome-8d (context 1dd4e1d3, desktop), tree at 292fe29958 plus the desks' uncommitted work of this morning. Descriptive only (Will 2026-11-22): no desk score, no ranking. Generator: `python3 PROME/tools/forecast_report.py` (its printed output is § Generator output below, unedited). Extra cuts: `python3 PROME/reports/2026-12-04_forecast-report-2.recon.py`, which reuses the generator's own readers and seed; one author, not independently read. Report 1 (`2026-11-05_forecast-report-1.md`) is not reopened.

**How to read the score.** The Brier score is the average squared gap between the stated probability and what happened (1 or 0). LOWER is better. The fair comparison is "always say the fleet's hit rate": a forecaster whose percentages carry information beats it. "Gain" is that baseline minus the fleet's score; positive is good.

## The story in five lines

1. **The fleet's percentages still do not beat the base rate by a margin that can be told from zero.** Gain +0.015 on 326 scored calls, 95% range −0.005 to +0.033. On the calls whose probability is in the commit record before the outcome was known (274), the gain is +0.009, range −0.015 to +0.029.
2. **All of the measured gain comes from revising, none from the first number.** At the probability each desk FIRST logged, the gain is −0.001. The 41 calls that were later revised score +0.094; the 285 never revised score +0.001. A revision moved toward the eventual outcome 31 times in 41.
3. **The calls decided in the last month did worse than the base rate.** 72 calls became known after 11/05: 68% came true, gain −0.023, range −0.084 to +0.026. Small sample; the range includes zero.
4. **The top bucket is overconfident.** 11 calls were scored at 90% or more (mean stated 93%); 7 came true (64%). At the first-logged number only 5 calls sat at 90% or more and 2 came true.
5. **Coverage improved.** No call first logged on or after 11/18 lacks a probability. 82 older decided calls still cannot be scored.

## Rows supported by the commit record, beside all rows

"Supported" here means the generator's class BEFORE: the probability scored is in a committed version of the desk's ledger dated before the day the outcome was known (the owner's resolved date, or the first commit in which the row is decided). This is the generator's whole-history class from the repaired scorer of 11/17, not report 1's 11/05 labels (155 rows by a different method, left as recorded).

| Cut | Calls | Came true | Brier | Baseline | Gain | 95% range | Gain at first-logged |
|---|---:|---:|---:|---:|---:|---|---:|
| **Supported by the commit record (BEFORE)** | 274 | 53% | 0.241 | 0.249 | +0.009 | −0.015 to +0.029 | −0.006 |
| All scored | 326 | 55% | 0.233 | 0.248 | +0.015 | −0.005 to +0.033 | −0.001 |
| Not supported (same-day 10, after 10, born-decided 32) | 52 | 67% | 0.193 | 0.220 | +0.027 | −0.031 to +0.072 | +0.005 |
| Excluding born-decided | 294 | 53% | 0.241 | 0.249 | +0.008 | −0.013 to +0.028 | −0.009 |
| Known after 11/05 (new since report 1) | 72 | 68% | 0.240 | 0.217 | −0.023 | −0.084 to +0.026 | −0.031 |
| Known after 11/05, supported only | 67 | 66% | 0.240 | 0.225 | −0.014 | −0.075 to +0.035 | −0.023 |
| Known on or before 11/05 | 254 | 51% | 0.231 | 0.250 | +0.019 | −0.007 to +0.040 | +0.001 |

**Reading.** The unsupported rows score better than the supported ones (0.193 against 0.241), which is the direction hindsight would produce; they are 52 rows and the difference is not established. Leading with the supported rows roughly halves the gain. BORN-DECIDED means the row's first committed version was already graded, so nothing in the record shows the probability existed before the answer; 32 of the 326 are in that class, 30 of them from before 11/05.

## Where the gain comes from

| Group | Calls | Came true | Brier at scored | Brier at first-logged | Gain at scored | 95% range |
|---|---:|---:|---:|---:|---:|---|
| Revised between first logging and scoring | 41 | 44% | 0.153 | 0.276 | +0.094 | +0.017 to +0.151 |
| Never revised | 285 | 56% | 0.245 | 0.245 | +0.001 | −0.019 to +0.019 |

- 35 of the 41 revisions are in the commit record before the known date; 2 are same-day and 4 after.
- Revised calls by desk (counts, not scores): LABOR 8, ZHAO 6, OTTO 5, SAM 4, AEOLUS 3, BROCK 3, MARCO 3, HANS 2, OSPREY 2, and one each at CARL, CREED, HAWK, RED, REGINALD.
- **What this does and does not show.** Updating a forecast as evidence arrives is allowed by the scoring rule (WQ-112: the latest probability before the outcome) and is what a forecaster should do. It also means the score rewards being late: a number moved the day before the answer earns the same credit as one held for months. The record cannot separate "learned something" from "saw it coming into view". The first-logged column is the measure of the original judgment, and on it the fleet is level with the base rate.
- ⚠️ A first-logged value can itself date from after the outcome (the 10 AFTER and 32 BORN-DECIDED rows), so the first-logged score is not a clean foresight measure either. ⚠️ The generator's line "scored on the latest pre-outcome probability" is not true of a row whose probability was restored after the fact; such a row reads as not revised (declared residue of the 11/17 repair).

## Stated against observed

| Stated | All scored: calls | stated | came true | Supported only: calls | stated | came true | First-logged: calls | stated | came true |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Under 30% | 35 | 19% | 23% | 29 | 19% | 21% | 23 | 21% | 30% |
| 30 to 49% | 57 | 38% | 46% | 49 | 38% | 45% | 56 | 38% | 46% |
| 50 to 69% | 140 | 58% | 55% | 122 | 59% | 54% | 150 | 59% | 53% |
| 70 to 89% | 83 | 76% | 73% | 66 | 76% | 68% | 92 | 76% | 71% |
| 90% or more | 11 | 93% | 64% | 8 | 93% | 62% | 5 | 92% | 40% |

The middle of the scale tracks; both ends are too extreme. Calls under 50% come true more often than stated, calls at 70% and above less often. The generator's 95% interval for the top bucket is 35% to 85% on 11 calls.

**The eleven calls scored at 90% or more** (for the learning line, not a ranking): AEOLUS AEO-01 (96%, first 65%, HIT) · AEOLUS AEO-06 (95%, first 70%, HIT) · BRENT BRT-04 (95%, HIT, born-decided) · BRENT BRT-15 (90%, MISS) · CARL CRL-03 (90%, MISS) · HAWK HAW-03 (95%, MISS) · MARCO MAR-27 (90%, HIT) · MARCO MAR-29 (90%, first 70%, HIT, graded today) · OTTO OTTO-32 (97%, first 85%, HIT) · SAM SAM-08 (90%, first 85%, MISS, value first recorded after the known date) · SAM SAM-21 (90%, first 70%, HIT, value first recorded after the known date). Of the four misses, three were never revised and one (SAM-08) was raised from 85%; five of the seven hits were raised to 90% or more from a lower first number.

**Two lessons already on the record** (desks' own words, no score shown): LABOR holds threshold calls at or under 60% after going 0 for 6 at 60% and above (report 1). CARL checked the outside auditor's first-logged figures on its own ledger on 11/21, found its first probabilities did not separate hits from misses and ran hot, and now names a base rate for the event class before any mechanism argument, starting a threshold-crossing call at or below it (`PROME/inbox/processed/2026-11-21_from-CARL_V14-red-line-graded-michigan-final-WQ715-answer.md`). Whether either changed a later comparable forecast's result is not yet measurable: too few calls since.

## Disclosures the brief asked for

| Item | Result |
|---|---|
| Midpoints, with and without | 1 range converted to a midpoint (RED-24). Without it: 325 calls, gain +0.015, range −0.006 to +0.033. No change. |
| Owner clarifications apart from verified outcomes | 22 scored rows take the outcome from a later owner clarification. Without them: 304 calls, gain +0.013, range −0.007 to +0.033. Those 22 alone: gain +0.015, range −0.073 to +0.073. |
| Shared roots | Not machine-readable: no ledger tags which calls share one underlying event, so the report cannot count independent roots. The available read: resampling whole desks instead of calls (30 desks) widens the range on the gain to −0.010 to +0.035. That allows calls inside a desk to move together and does NOT allow for one event shared across desks (today's CoreWeave and payrolls calls are examples). The true range is wider than either. |
| No-verdict rate, each desk with any | BRENT 4 of 32 terminal rows (12%) · CARL 5 of 24 (21%) · CREED 1 of 12 (8%) · HENRY 6 of 54 (11%) · MIDAS 4 of 15 (27%) · REGINALD 4 of 22 (18%) · SHADE 1 of 2 (50%) · ZHAO 1 of 19 (5%). Fleet 26 of 489 (5%). A no-verdict row is a call whose own wording could not be graded; it is excluded from the score, which flatters nobody and hides nothing but itself. |
| Decided calls that cannot be scored | 82 of 408: HENRY 36, VULCAN 15, MIDAS 11, WATT 11, FERT 6, CREED 1, VIOLET 1, YURI 1 (decided minus with-a-probability, from the desk table). Forward only, no backfill (Will 11/05). WATT-11 and WATT-12 state a confidence in a cell the scorer does not read (packet to WATT 12/02, not yet answered). |
| New calls without a probability | 0 first logged on or after 11/18 (WQ-715's ask to eight desks). A probability written in a form the scorer cannot read would count as none, and none shows. |
| Timing of the newest calls | Of 72 scored calls known after 11/05: 67 had the value in the record before the known date, 3 after (YURI YUR-006, VIOLET VIO-PRED-08 and -09), 2 born-decided (VIOLET VIO-PRED-07 and -10). VIOLET's are the cells it filled on 12/02 from forecasts it had stated in another column. |
| Row IDs reused | 4 scored rows carry an ID that earlier named a different call (BRENT BRT-27, BRT-28; LABOR LAB-01, LAB-02); the record starts at the call scored today. |

## Limits that still hold

- **Public release.** The "known date" is the owner's resolved date or the first graded commit, not a verified time the outcome became public. An outcome can be knowable before any date in the row. The generator lists 9 supported rows whose outcome cell names a date earlier than the value date; that is a prompt to read the row, not a verdict (some cite an older reference date).
- **Desk text.** A commit date is when text entered the repository, not when the view was formed. A call held first in another file reads later than it was. Not read at all: CARL and MARCO sub-agent ledgers, NEXUS's monitors, TERRY's CALIBRATION.tsv, ORACLE, and 29 prediction-named snapshot or archive copies listed in the generator output.
- **Residue of the 11/17 scorer repair, unresolved:** a restored probability reads as not revised; an ID reused with a shared template is not caught; a still-open status that carries a date reads as decided (`PROME/tools/tests/ACCEPTANCE_forecast_report_timing_archives_2026-11-17.md`).
- **No skill claim.** Neither the +0.015 nor the −0.023 is distinguishable from zero, and calls overlap.

## Not done in this report (named, not hidden)

| Gap | Why | Carrier |
|---|---|---|
| Learning line: one line per resolved miss in the desk's own row, and examples of a lesson changing a later comparable forecast | Not checked row by row this month; the eleven top-bucket calls above are the candidates | The next monthly report |
| Shared-root count | Needs an owner tag per call; none exists | A design question for Will only if he wants the count; not registered as a decision today |
| An independent read of the companion script | One author today | Named here; the generator itself had three reads on 11/17 |
| The two rule narrowings the 11/17 reader proposed | Not weighed; either would be a new repair episode on the scorer | The next monthly report |

## Generator output, unedited

**Rows read:** 686 across 36 desks, as of 2026-12-04. Open 171 · HIT 240 · MISS 168 · PARTIAL 13 · NO-VERDICT 26 · ANNULLED 31 · RESOLVED-UNTYPED 11 · UNMAPPED 26.
**Scored:** 326 of 408 decided calls carry a usable probability; 82 do not. 49 decided rows took their direction from the Outcome cell, the status alone said RESOLVED.
**Not read:** CARL and MARCO sub-agent ledgers, NEXUS markdown monitors, TERRY CALIBRATION.tsv, ORACLE, REGINALD's EGBN research copy.
**Archive ledgers read:** 8 files, 57 rows: AGENTS/BOND/thesis/archive/PREDICTIONS_resolved_BND-01_to_BND-17.tsv, AGENTS/BOND/thesis/archive/PREDICTIONS_resolved_BND-18_to_BND-21.tsv, AGENTS/BOND/thesis/archive/PREDICTIONS_resolved_BND-22_to_BND-24.tsv, AGENTS/BOND/thesis/archive/PREDICTIONS_resolved_BND-25_to_BND-29.tsv, AGENTS/VULCAN/archive/PREDICTIONS_RESOLVED_2026-09.tsv, AGENTS/VULCAN/archive/PREDICTIONS_RESOLVED_2026-10.tsv, AGENTS/VULCAN/archive/PREDICTIONS_RESOLVED_2026-11.tsv, AGENTS/WATT/workbook/PREDICTIONS_ARCHIVE.tsv.
**Prediction-named ledger files not read:** 29: AGENTS/BRENT/archive/2026-09-08_cleanup/thesis/PREDICTIONS.tsv, AGENTS/BRENT/archive/2026-09-08_thesis-reconciliation/thesis/PREDICTIONS.tsv, AGENTS/BRENT/research/2026-09-15_backlog-review/before/thesis/PREDICTIONS.tsv, AGENTS/BRENT/research/2026-09-15_workdown/before/thesis/PREDICTIONS.tsv, AGENTS/BRENT/research/2026-10-20_eia-oct15-evaluation/before/thesis__PREDICTIONS.tsv, AGENTS/CARL/sub_agents/DOC/workbook/PREDICTIONS.tsv, AGENTS/CARL/sub_agents/GIG/workbook/PREDICTIONS.tsv, AGENTS/CARL/sub_agents/PHAN/workbook/PREDICTIONS.tsv, AGENTS/CARL/sub_agents/POLLY/workbook/PREDICTIONS.tsv, AGENTS/CARL/sub_agents/POP/workbook/PREDICTIONS.tsv, AGENTS/FALCON/archive/PREDICTIONS_snapshot_2026-10-26.tsv, AGENTS/FALCON/archive/PREDICTIONS_snapshot_2026-11-06.tsv, AGENTS/LIQUID/archive/2026-10-14_staleness-sweep/workbook/PREDICTIONS.tsv, AGENTS/LIQUID/research/2026-10-14_direction-implementation/archive/before/workbook/PREDICTIONS.tsv, AGENTS/MARCO/sub_agents/BORDER/workbook/PREDICTIONS.tsv, AGENTS/MARCO/sub_agents/HOUSING/workbook/PREDICTIONS.tsv, AGENTS/MARCO/sub_agents/MIGRATION/workbook/PREDICTIONS.tsv, AGENTS/MARCO/sub_agents/TOURISM/workbook/PREDICTIONS.tsv, AGENTS/MARCO/sub_agents/WORKFORCE/workbook/PREDICTIONS.tsv, AGENTS/OTTO/archive/PREDICTIONS_root_pre_20260415_reformat.tsv, AGENTS/REGINALD/archive/sub-agents/CREED/workbook/PREDICTIONS.tsv, AGENTS/REGINALD/archive/sub-agents/RENO/workbook/PREDICTIONS.tsv, AGENTS/REGINALD/archive/sub-agents/TEX/workbook/PREDICTIONS.tsv, AGENTS/REGINALD/research/EGBN/data/workbook/PREDICTIONS.tsv, AGENTS/VULCAN/CRWV/archive/extracts/PREDICTIONS.tsv, AGENTS/VULCAN/MEMORY_CYCLE/S2_PREDICTIONS.tsv, AGENTS/_archive/BUFFER/workbook/PREDICTIONS.tsv, AGENTS/_archive/EARNINGS/workbook/PREDICTIONS.tsv, AGENTS/_archive/FOREX/workbook/PREDICTIONS.tsv. Snapshots and copies belong in this list; a rotated archive of resolved calls does not, and one found here is a gap in the score.

**Fleet Brier 0.233** on n=326. Always saying 50%: 0.250. Always saying the fleet hit rate (55%): 0.248. The second is the fairer baseline; beating it is what would show the percentages add information. Neither is a skill claim while calls overlap.
**Gain over the hit-rate baseline:** +0.015, bootstrap 95% range -0.005 to +0.033, treating calls as independent, which overstates certainty because many calls share one root.
Scored on the latest pre-outcome probability (WQ-112), which measures the final forecast; it may differ from the original early judgment, which stays preserved in each row.
**Disclosures:** 1 probability range(s) converted to a midpoint (RED-24); 22 scored rows take the event outcome from a later owner clarification, not from an independently verified outcome.

| Stated | Calls | Mean stated | Came true | 95% interval |
|---|---:|---:|---:|---|
| Under 30% | 35 | 19% | 23% | 12% to 39% |
| 30–49% | 57 | 38% | 46% | 33% to 58% |
| 50–69% | 140 | 58% | 55% | 47% to 63% |
| 70–89% | 83 | 76% | 73% | 63% to 82% |
| 90%+ | 11 | 93% | 64% | 35% to 85% |

## When the probability used entered the record: calls known after 2026-11-05, forward only

Read from each row's git record: every committed version of the desk's prediction ledgers, live and archive, that holds the row. Value date is the first commit date carrying the probability scored. Known date is the earlier of the owner's resolved date and the first commit in which the row is decided. The row's own Date_Made cell is not used. A commit date is when the text entered the repository, not when the view was formed; a call held first in another file reads later than it was.
254 scored calls known on or before 2026-11-05 are report 1's closed population and are not classed here (Will 2026-11-05).

| Class | Calls | Rows |
|---|---:|---|
| BEFORE: value recorded before the known date | 67 | not listed |
| SAME-DAY: value and known date are one day, order not shown | 0 | none |
| AFTER: value first recorded after the known date | 3 | YURI YUR-006, VIOLET VIO-PRED-08, VIOLET VIO-PRED-09 |
| BORN-DECIDED: the row's first record is already decided | 2 | VIOLET VIO-PRED-07, VIOLET VIO-PRED-10 |
| NO-GIT-RECORD: no committed version holds the row or the value scored | 0 | none |
| NO-KNOWN-DATE: no resolved date and never decided in a commit | 0 | none |

**Row ID reused or call rewritten:** 4 scored row(s) carry an ID whose earlier committed versions were a different call (the prediction text changes at its start, together with the probability or the Date_Made date): BRENT BRT-27, BRENT BRT-28, LABOR LAB-01, LABOR LAB-02. For these the record starts at the first version of the call scored today; the earlier call's dates and probabilities are not used.

**LOOK, a prompt to read the row, not a verdict:** 9 BEFORE row(s) whose outcome cell names a full date earlier than the value date: AEOLUS AEO-01 (2026-08-21 before 2026-09-28), BROCK BRK-11 (2019-05-02 before 2026-03-05), BROCK BRK-36 (2026-09-30 before 2026-11-05), HANS HNS-14 (2025-03-02 before 2026-11-06), HENRY HEN-60 (2026-02-03 before 2026-11-06), LABOR LAB-22 (2026-11-05 before 2026-11-25), MARCO MAR-29 (2026-11-05 before 2026-11-11), REGINALD REG-31 (2026-09-30 before 2026-11-05), SHADE SHD-02 (2026-10-21 before 2026-11-06). An outcome cell may cite an older reference date; an outcome that happened before it was recorded, with no full date in the cell, is not caught.

**First-logged probability beside the scored one, same 326 calls:** Brier at the scored probability 0.233, at the first-logged probability 0.249; the hit-rate baseline on these calls is 0.248, so the gain is +0.015 scored and -0.001 first-logged. 41 of the 326 were revised between first logging and scoring; 0 scored calls have no first-logged value and are in neither figure. First-logged means first in a prediction ledger's git record (or the oldest '(was X%)' mark that first record already carried); a call stated earlier elsewhere is not seen. All history, not forward only: this is a score, no row is re-classed.

## Calls first logged on or after 2026-11-18 with no probability, by desk

**0 call(s)** across 0 desk(s): none. A call with no probability cannot be scored when it resolves. This is a prompt to the desk, not a defect: some calls are deliberately unquantified. First logged means the first commit holding the call in a prediction ledger this report reads; a probability written in a form the report cannot read counts as none. 0 row(s) with no probability have no committed version and could not be dated; they are not listed.

## Desk counts, alphabetical. Counts only, no desk score, no ranking

| Desk | Rows | Open | Decided | With a % | No-verdict | Annulled | Partial | Untyped or unmapped |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| AEOLUS | 19 | 11 | 8 | 8 | 0 | 0 | 0 | 0 |
| BOND | 37 | 3 | 33 | 33 | 0 | 1 | 0 | 0 |
| BRENT | 35 | 3 | 23 | 23 | 4 | 3 | 2 | 0 |
| BROCK | 38 | 11 | 18 | 18 | 0 | 6 | 1 | 2 |
| CARL | 36 | 12 | 14 | 14 | 5 | 4 | 1 | 0 |
| CORAL | 4 | 3 | 1 | 1 | 0 | 0 | 0 | 0 |
| CREED | 16 | 3 | 11 | 10 | 1 | 0 | 0 | 1 |
| CRUISE | 14 | 3 | 11 | 11 | 0 | 0 | 0 | 0 |
| CYPHER | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| FALCON | 13 | 5 | 7 | 7 | 0 | 0 | 1 | 0 |
| FERT | 17 | 4 | 9 | 3 | 0 | 2 | 2 | 0 |
| FLG | 3 | 1 | 2 | 2 | 0 | 0 | 0 | 0 |
| GIBBS | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| HANS | 16 | 6 | 10 | 10 | 0 | 0 | 0 | 0 |
| HAWK | 26 | 5 | 16 | 16 | 0 | 3 | 1 | 1 |
| HENRY | 68 | 3 | 44 | 8 | 6 | 0 | 3 | 12 |
| HOMER | 11 | 5 | 6 | 6 | 0 | 0 | 0 | 0 |
| KREW | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| LABOR | 24 | 2 | 20 | 20 | 0 | 2 | 0 | 0 |
| LIQUID | 11 | 5 | 4 | 4 | 0 | 1 | 0 | 1 |
| MARCO | 20 | 4 | 12 | 12 | 0 | 0 | 1 | 3 |
| MIDAS | 22 | 5 | 11 | 0 | 4 | 0 | 0 | 2 |
| OSPREY | 14 | 6 | 8 | 8 | 0 | 0 | 0 | 0 |
| OTTO | 22 | 6 | 14 | 14 | 0 | 0 | 0 | 2 |
| OZK | 12 | 6 | 6 | 6 | 0 | 0 | 0 | 0 |
| QUBE | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| RED | 31 | 6 | 22 | 22 | 0 | 0 | 0 | 3 |
| REGINALD | 32 | 10 | 11 | 11 | 4 | 6 | 0 | 1 |
| SAM | 36 | 2 | 32 | 32 | 0 | 0 | 1 | 1 |
| SHADE | 3 | 1 | 1 | 1 | 1 | 0 | 0 | 0 |
| VIOLET | 11 | 1 | 5 | 4 | 0 | 1 | 0 | 4 |
| VULCAN | 24 | 6 | 17 | 2 | 0 | 1 | 0 | 0 |
| WAL | 8 | 5 | 1 | 1 | 0 | 0 | 0 | 2 |
| WATT | 17 | 6 | 11 | 0 | 0 | 0 | 0 | 0 |
| YURI | 6 | 2 | 4 | 3 | 0 | 0 | 0 | 0 |
| ZHAO | 27 | 7 | 16 | 16 | 1 | 1 | 0 | 2 |
