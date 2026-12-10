# KURA MEMORY (v2)

State file for KURA, SAM's workbook librarian. The brief is `KURA.md`. Open work is in `KURA_QUEUE.tsv`, and full run reports are in `kura_runs/`. The v1 state file (Runs 1 to 20, PENDING, STANDING MONITORS, scored CALIBRATION notes) is kept verbatim at the end of `KURA_MEMORY_ARCHIVE.md`. Never read either one at spawn.

**Who writes what:**
- KURA appends one row to `## RUN LEDGER` and rewrites `## NEXT RUN HINTS`.
- SAM writes `## WATERMARK` and `## CALIBRATION`, and fills in the outcome cells of each ledger row when it rules.

## WATERMARK

Watermark: 2026-12-10 dd8381918c (SAM set 2026-12-10 on Run 20's coverage)
Last AUDIT: 2026-12-10 (Run 20, a v1 run that read the whole table)

The harvest window is `dd8381918c..HEAD`. Never find the window with `--since=<bare date>`.

## RUN LEDGER

| Run | Date | Type | Mode | Model | Window | Bytes read | Archived | Queue rows opened | Report | SAM outcome |
|---|---|---|---|---|---|---|---|---|---|---|
| 1-20 | 2026-06-01 to 2026-12-10 | v1 | mixed | not recorded | to dd8381918c | about 727,000 at Run 20 | see archive | v1 prose; 59 still-open asks carried as Q-0001 to Q-0059 | `KURA_MEMORY_ARCHIVE.md`, `KURA_SPEC_HISTORY.md` | M2 sort ruled 2026-12-10: 31 OPEN, 4 DEFERRED, 8 APPLIED, 8 DECLINED, 8 MOOT |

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

1. Run 21 is the first v2 run: HARVEST, `propose-only` (the rule after a brief change). Report the bytes you actually read; M4 compares your catches with Run 20's.
2. The window starts at `dd8381918c`. SAM applied Run 20 in full on 2026-12-10 (KB-269 and KB-270 promoted, the spring-intervention fixes on KB-170, 182, 184 and 214). Do not re-propose them.
3. The spring intervention record is 4/30 ¥6,278.7B · 5/4 ¥780.2B · 5/6 ¥4,675.9B = ¥11,734.9B (MOF Q2 quarterly, 2026-08-07). Never re-cite ~¥5.48T, ~¥4.3T or "twice".
4. After 12/18, a proposal to collapse the December and 160 theme rows (Q-0001) waits for SAM's own outcome entry.
5. The 12/16 customs figures are script-fed (`OIL_IN_YEN.tsv`, `TRADE_BALANCE.tsv`). Harvest only SAM's gap read, and never as a re-base (WQ-863 A).
