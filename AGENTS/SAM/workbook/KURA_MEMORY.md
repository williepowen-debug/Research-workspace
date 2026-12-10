# KURA MEMORY (v2)

State file for KURA, SAM's workbook librarian. The brief is `KURA.md`. Open work is in `KURA_QUEUE.tsv`, and full run reports are in `kura_runs/`. The v1 state file (Runs 1 to 20, PENDING, STANDING MONITORS, scored CALIBRATION notes) is kept verbatim at the end of `KURA_MEMORY_ARCHIVE.md`. Never read either one at spawn.

**Who writes what:**
- KURA appends one row to `## RUN LEDGER` and rewrites `## NEXT RUN HINTS`.
- SAM writes `## WATERMARK` and `## CALIBRATION`, and fills in the outcome cells of each ledger row when it rules.

## WATERMARK

Watermark: 2026-12-10 8bee2bc6c9 (SAM set 2026-12-10 15:5x ET on Run 21's coverage)
Last AUDIT: 2026-12-10 (Run 20, a v1 run that read the whole table)

The harvest window is `8bee2bc6c9..HEAD`. Never find the window with `--since=<bare date>`.

## RUN LEDGER

| Run | Date | Type | Mode | Model | Window | Bytes read | Archived | Queue rows opened | Report | SAM outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| 1-20 | 2026-06-01 to 2026-12-10 | v1 | mixed | not recorded | to dd8381918c | about 727,000 at Run 20 | see archive | v1 prose; 59 still-open asks carried as Q-0001 to Q-0059 | `KURA_MEMORY_ARCHIVE.md`, `KURA_SPEC_HISTORY.md` | M2 sort ruled 2026-12-10: 31 OPEN, 4 DEFERRED, 8 APPLIED, 8 DECLINED, 8 MOOT |
| 21 | 2026-12-10 | HARVEST | propose-only | Opus | dd8381918c..8bee2bc6c9 | 148,756 measured (plus an unmeasured remainder estimated under 20,000) | none (propose-only; no SUPERSEDED rows) | 6 CORRECT: Q-0060 (answers MONITOR Q-0041), Q-0061 K1-VELOCITY, Q-0062 and Q-0063 RUN20-RESIDUE, Q-0064 and Q-0065 MOF-SPRING-SUM; 0 ADD | `kura_runs/RUN_21_2026-12-10.md` | SAM 2026-12-10: 6 of 6 applied as drafted, 0 declined; errors caught 3 (stale Run 20 text on KB-269/270, a false sum on KB-170/269, a contested claim on KB-229); KURA errors found 0; SAM found the same residue class on KB-246 (Q-0066). Read 148,756 B measured, over the ~108,000 B design estimate (step 4 diff 16,757 B) |

## CALIBRATION (SAM's standing rules; distilled 2026-12-10 from the v1 notes on Runs 1 to 18)

1. **Precision over recall.** Seven strong proposals beat fifteen marginal ones (Runs 1 and 13). Do not loosen the bar in a busy window.
2. **Check the disk, not SAM's list.** When SAM hands you candidates, test each against the gates and the full table. Declining half of SAM's list is a correct run (Run 13).
3. **Routing (Will, 2026-06-03):** a Framework row must be tool-specific and about Japan macro only. A lesson any desk could apply goes to auto-memory as an `ESCALATION`, not a row.
4. **Never file a live market-implied probability** (BOJ odds, Totan pricing, a prediction-market price). It re-bases within days. The BOJ outcome is graded from the BOJ statement, never from Totan. SAM's predictions live in PREDICTIONS, never in the KB (Runs 13, 20).
5. **"PERMANENTLY X" is a claim about the future.** It does not belong in an A1 row (Run 11).
6. **In a window full of retractions,** the durable residue is usually what was learned about an instrument, not the event itself (Run 11).
7. **A row that carries an `n` must say what makes the draws independent,** or it gets graded down (Run 12).
8. **A replacement of a whole field keeps the original text verbatim in Notes** (Run 17).
9. **On an archive-move, strip a `⚠️SUPERSEDED` prefix from the Topic.** The history lives in Notes (Run 9).
10. **Cycle-high survey prints (Tankan and the like) fail durability** unless they read as a structural break (Run 9).
11. **A collapse ask that is re-examined and needs nothing is closed,** not carried run after run (Run 13).
12. **Always return the summary block,** even when the report file is complete (Run 11).
13. **Rubber-stamp guard (SAM's):** if 10 runs in a row pass with no SAM decline or modification, SAM's next apply includes an adversarial read of two accepted items. Count it from the RUN LEDGER outcome column.

## NEXT RUN HINTS

1. Run 21 (the first v2 run, propose-only) opened six CORRECT asks (Q-0060 to Q-0065) and no ADDs. Check their State cells before proposing anything on KB-170, 173, 229, 269 or 270.
2. The window starts at the watermark SAM sets. Run 21 proposed `8bee2bc6c9`.
3. Spring intervention: 4/30 ¥6,278.7B · 5/4 ¥780.2B · 5/6 ¥4,675.9B. MOF's stated total is ¥11,734.9B, but the components sum to ¥11,734.8B (rounding). Never write it as an equation, and never re-cite ~¥5.48T, ~¥4.3T or "twice". The 2026 total is ¥27,134.2B.
4. Velocity (1.5–2%/day) is no longer SAM's strike-watch marker (KB-210 Notes, 2026-12-10). Flag any row that states it as current.
5. After 12/18: the Q-0001 collapse of the combo rows (fold KB-265's "fast range" matters-if line into it); grade the BOJ outcome from the statement, never Totan; KB-270's fourth point uses the same horizons and basis.
6. The 12/16 customs figures are script-fed. Harvest only SAM's gap read, never as a re-base (WQ-863 A). The November Middle East share answers Q-0038.
7. 12/12 Diet end: the food-tax bill outcome answers Q-0039 on KB-260.
8. The monthly lifer flow series lives in KB-173's Notes (Q-0060). December investor-type data arrive 2027-01-12.
9. Bytes: for step 4, a field-level old-vs-new diff of hand-changed rows costs about 17K for 18 rows. Do not load the full rows.
