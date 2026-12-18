# KURA MEMORY (v2)

State file for KURA, SAM's workbook librarian. The brief is `KURA.md`. Open work is in `KURA_QUEUE.tsv`, and full run reports are in `kura_runs/`. The v1 state file (Runs 1 to 20, PENDING, STANDING MONITORS, scored CALIBRATION notes) is kept verbatim at the end of `KURA_MEMORY_ARCHIVE.md`. Never read either one at spawn.

**Who writes what:**
- KURA appends one row to `## RUN LEDGER` and rewrites `## NEXT RUN HINTS`.
- SAM writes `## WATERMARK` and `## CALIBRATION`, and fills in the outcome cells of each ledger row when it rules.

## WATERMARK

Watermark: 2026-12-18 2d39442a91 (SAM set 2026-12-18 16:00 ET on Run 22's coverage)
Last AUDIT: 2026-12-10 (Run 20, a v1 run that read the whole table)

The harvest window is `2d39442a91..HEAD`. Never find the window with `--since=<bare date>`.

## RUN LEDGER

| Run | Date | Type | Mode | Model | Window | Bytes read | Archived | Queue rows opened | Report | SAM outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| 1-20 | 2026-06-01 to 2026-12-10 | v1 | mixed | not recorded | to dd8381918c | about 727,000 at Run 20 | see archive | v1 prose; 59 still-open asks carried as Q-0001 to Q-0059 | `KURA_MEMORY_ARCHIVE.md`, `KURA_SPEC_HISTORY.md` | M2 sort ruled 2026-12-10: 31 OPEN, 4 DEFERRED, 8 APPLIED, 8 DECLINED, 8 MOOT |
| 21 | 2026-12-10 | HARVEST | propose-only | Opus | dd8381918c..8bee2bc6c9 | 148,756 measured (plus an unmeasured remainder estimated under 20,000) | none (propose-only; no SUPERSEDED rows) | 6 CORRECT: Q-0060 (answers MONITOR Q-0041), Q-0061 K1-VELOCITY, Q-0062 and Q-0063 RUN20-RESIDUE, Q-0064 and Q-0065 MOF-SPRING-SUM; 0 ADD | `kura_runs/RUN_21_2026-12-10.md` | SAM 2026-12-10: 6 of 6 applied as drafted, 0 declined; errors caught 3 (stale Run 20 text on KB-269/270, a false sum on KB-170/269, a contested claim on KB-229); KURA errors found 0; SAM found the same residue class on KB-246 (Q-0066). Read 148,756 B measured, over the ~108,000 B design estimate (step 4 diff 16,757 B) |
| 22 | 2026-12-18 | HARVEST | full | Opus | 8bee2bc6c9..2d39442a91 | 217,258 measured (plus unmeasured searches and table tails) | none (no SUPERSEDED rows) | 11: CORRECT Q-0067, Q-0068 to Q-0070 ME-SHARE, Q-0071 LANDED-COST, Q-0073 combo-rows; XREF Q-0072 LANDED-COST, Q-0076 CFTC-OI-STEP; ADD Q-0074, Q-0075 CFTC-OI-STEP; MONITOR Q-0077 | `kura_runs/RUN_22_2026-12-18.md` | SAM 2026-12-18: 10 of 10 asks applied (3 with wording changes), 0 declined; monitor Q-0077 kept; Q-0036, 0039, 0048 closed; KB-263 collapsed under Q-0001. Errors caught by KURA: 2 (KB-255 wrong since 10/1; KB-271 cross-reference) |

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

1. Run 22 opened Q-0067 to Q-0077. Check their State cells before proposing anything on KB-188, 218, 254 to 257, 260, 263, 270 or 271. KB-272 and KB-273 were provisional IDs.
2. The window starts at the watermark SAM sets. Run 22 proposed `2d39442a91`.
3. Intervention: the MOF total about 12/30 covers 12/17 (Q-0035). Until then the 12/17 yen jump has no established cause. 2026 total so far ¥27,134.2B; the spring components sum to ¥11,734.8B against MOF's stated ¥11,734.9B (rounding).
4. KB-270's fourth point (Q-0077): +5, +10 and +20 completed sessions after 12/18, from the 12/17 close 161.496. Do not write "four rises" before the horizons elapse.
5. Issuance plan about 12/25 and the food-tax funding feed KB-266 only. KB-262 review is due 12/21.
6. BOJ: the transcript of the 12/18 press conference upgrades the SECONDARY Ueda line in Q-0074; Summary of Opinions 12/28; next decision 1/22. Grade from the statement, never Totan.
7. December customs 1/21: Middle East share (Q-0038) and the landed premium (Q-0037).
8. Q-0001 (combo-row collapse) is due; RUN_22 holds a draft for KB-263. Do KB-265 after the MOF total.
9. At an AUDIT, check processed inbox packets against the rows they correct: KB-255 stayed wrong from 10/1 because its correction arrived that way.
