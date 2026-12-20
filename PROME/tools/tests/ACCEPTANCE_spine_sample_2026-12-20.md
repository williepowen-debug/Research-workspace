# Acceptance: the spine audit's calendar sample and its date guard (DOCKET line 1777)

**Written before any edit** by PROME session prome-d78 (context d78c254a, laptop), Sun 2026-12-20, on Will's assignment of 14:08 ET (Group B2; `PROME/reports/2026-12-20_spine-audit-23-followup/ASSIGNMENT.md`). Defects established by CATO (`AGENTS/CATO/runs/2026-12-20_spine-audit-23-review.md`, SA23-1 and SA23-4) and not re-investigated here.

reads: 2

## The two defects, in their own terms

1. **A missing date ran silently.** `spine_audit.workflow.js` turned an absent or malformed `args.today` into the text "UNSTAMPED" and week zero, then launched all ten readers. At least four of the last eight audits ran that way. Both runner copies (`spineaudit/SKILL.md`) call the workflow with no date.
2. **The tail was unreachable.** The reader was told to do the arithmetic itself: STEP = floor(N/8), keep rows whose index mod STEP equals the week remainder, first eight only. On the 12/20 population (N = 230, STEP 28) that reaches 224 positions; the last six can never be chosen in any week.

## Acceptance conditions (properties, not symptoms)

- **AC1. No reader launches without a real date.** With `today` absent, not a string, not `YYYY-MM-DD`, or not a real calendar date (2026-02-30, 2026-13-01, 2026-00-10), the workflow throws before `phase()` and before any `agent()` call. A JSON-encoded string argument is still accepted when it parses to a valid object.
- **AC2. The sample is computed by a command, never by a reader.** `PROME/tools/spine_sample.py --today YYYY-MM-DD` prints the date, the week number, the eligible count N, k, the positions and the selected rows (physical DOCKET line, date, owner, source, the head of the description). The workflow receives that output and hands the reader the selected lines.
- **AC3. The workflow refuses a sample that is not this run's.** A missing sample, a sample whose date differs from `today`, a sample whose row count is not min(8, N), or duplicate lines: throw before any launch.
- **AC4. Every eligible position is reachable.** Selection: k = min(8, N); zero-based positions (week + floor(j × N / k)) mod N for j = 0..k−1. On a FIXED population of size N, each run returns k distinct positions, and every position 0..N−1 is selected at least once when one run falls in EACH of ceil(N / k) consecutive calendar weeks, whatever the starting week. This is a property of a fixed list; a list that changes between runs carries no such guarantee and is never reported as covered.
- **AC5. Small and empty populations.** N < 8: every eligible row once. N = 0: the tool says so explicitly, the workflow launches no calendar reader and its result says the sample was empty.
- **AC6. Eligibility is unchanged from the old rule** so audits stay comparable: a six-column data row whose status begins `PENDING` and whose first ISO date is strictly after `today`. On the DOCKET at commit `c9f9c4c4ad` with today 2026-12-20, N = 230 (CATO's independent count).
- **AC7. Missing coverage is disclosed.** The reader returns one entry per selected line; the workflow compares returned lines with selected lines and returns the selected list, the returned list and the missing list. A reader that returns nothing for a selected row shows up as missing, never as clean.
- **AC8. The report keeps the evidence.** The workflow result carries date, week, N, k, positions and selected lines, so the audit report can retain them; the runner says to copy them in.
- **AC9. Runner copies agree** with each other and with the workflow: the date is passed, the sample command is run first, the reader count is stated as nine readers of two files each plus one calendar reader.

## Neighbours considered

| Category | Case | Test or N/A |
|---|---|---|
| Ordinary | N = 230 on the 12/20 DOCKET, dated run | tested (AC4, AC6) |
| Overlap | a row both PENDING and carrying a date range `A..B`, or a RESOLVED row whose text contains the word PENDING | tested: first date decides; status must BEGIN with PENDING |
| Wrong owner | rows of every owner are eligible; the sample never filters by owner | N/A by design, stated: the sampler audits the calendar, not a desk |
| Missing information | no date, bad date, impossible date; a row with no ISO date in column 1 (undated, session-keyed); short or over-long rows | tested: date errors throw (AC1); undated and malformed rows are counted and reported as excluded, never silently dropped |
| Concurrent activity | DOCKET edited between the sample command and the reader's read | not prevented; disclosed: the sample records the file's crc32 and the reader is told to report a selected line whose date no longer matches |

## What is deliberately not done

- No full spine audit is run to test this (Will's instruction). The workflow file is exercised in `node` with its agent calls replaced by stubs; the real Workflow runtime is first exercised at the next authorized audit. That gap is stated in the completion note.
- The reader's judgment on each row is not tested; only that its coverage is compared with the selection.

## Completion note (2026-12-20, PROME prome-d78)

- **IMPLEMENTED:** `spine_sample.py`, the guard and coverage block in `spine_audit.workflow.js`, both `spineaudit/SKILL.md` copies.
- **TESTED (author):** `test_spine_sample.py`, 19 tests, through `spine_workflow_harness.mjs` for the workflow.
- **INDEPENDENTLY VERIFIED:** one read-only Opus reader, own counterexamples (bad argument shapes, a 16-row odd fixture, every N from 1 to 3000, malformed reader returns): 0 blocking, 9 minor; AC1 to AC9 hold as written. Its read covered the files BEFORE the three fixes below.
- **Fixed after that read, so UNREVIEWED:** M2 (the coverage wording said "weekly runs"; the guarantee needs one run in EACH consecutive calendar week), M3 (only SUPPORTED and CONTRADICTED count as covered), M4 (a malformed reader return no longer crashes the run), and M8 in part (a reader returning fewer files than its pair is named).
- **STILL UNRESOLVED:** behaviour in the real Workflow runtime (a top-level throw, how `args` arrives, whether the reader schema is enforced): first exercised at the next authorized audit.

## Declared residue (reader's minors not fixed)

- **M1.** The guard checks the sample's date, row count and line numbers, not its week or positions; a hand-edited sample passes. The sample comes from the command; hand-editing is not the failure this repair is for.
- **M2, the part wording cannot fix.** The seed is the calendar week, so coverage depends on cadence: at the real one-to-two-week gaps since 10/15, 29 runs on a fixed list of 230 would reach 186 rows; a strict two-week cadence reaches half of an even-sized list. A run counter would fix it and needs stored state; not done. Every position is reachable; no cadence but weekly guarantees it is reached.
- **M5.** A status of " PENDING" or "pending" is neither eligible nor listed; a five-column RESOLVED row is listed as an excluded PENDING row. Neither shape is in the live DOCKET.
- **M6.** A wrong `--docket` path that exists and is empty reads as an empty population.
- **M7.** `PROME/CLOSEOUT_PROCEDURES.md` line 23 names the workflow file directly and `PROME/BOOT_MODULES.md` line 21 describes "9 paired readers"; a run from either now stops with instructions instead of misleading. Wording goes with DOCKET line 1778. The runner says "rc 2 = a bad date"; rc 2 is also a DOCKET that was not found.
- **M9.** The runner does not tell the report to carry the excluded PENDING rows.

## Later the same day: the seed moved from the calendar week to the audit's run number

M2's unfixable half (coverage depended on cadence) is closed by seeding on `--run N`. AC4 now reads: every position within ceil(N / k) consecutive RUNS on a fixed list. A second independent Opus read (the recurring-findings batch reader; record `PROME/reports/2026-12-20_spine-audit-23-followup/B3_PLAN.md`) checked it with 9,600 cases of its own and marked nothing wrong in the code. New residue from that read: a run number used twice, or a relabeled sample, is not caught. 20 tests.
