# KURA MEMORY (LABOR)

State file for LABOR's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. LABOR writes everything else.

## WATERMARK

Watermark: 2026-12-23 aac32ef87a (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | LABOR outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-24 | AUDIT | Opus 5.6 | whole table at aac32ef87a | 222,863 (live rows) | 232 of 232 | 20 (LBQ-0001 to LBQ-0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (LABOR's standing rules)

1. None yet. LABOR adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Check first which of LBQ-0001 to LBQ-0008 were ruled: they touch live rules (freeze-thaw kill, Kill B, v3, v11, T-07, payroll revisions).
2. LBQ-0018 clears dates and LBQ-0017 marks rows STALE. If LABOR prefers one treatment for old prints, use it from then on.
3. Rows 312, 314, 315 and 319 reach Stale_By on 12/24; 216, 299, 300, 323 and 330 on 12/31, then a larger group 1/5 to 1/8.
4. After the 1/8 payroll report, check rows 246, 248, 297, 298 and 303 against the new revisions, and 174 and 175 if PAYROLL_VINTAGES.tsv was rerun.
5. Not read in run 1: most correction packets since 10/01, and the graded cards whole. The report's "Not covered" lists the ones read.
6. A correction often sits in a new row while the old row keeps its headline. Search the figure, and also words such as FINAL, earliest, reverts and Nothing installed.
7. Put no date inside an inline tag in proposed text; the desk applies it on another day. Name a newer row only if it answers the same question.
8. Keep working files in a private scratch folder; helpers for other desks use the same file names.
