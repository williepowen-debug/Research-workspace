# KURA MEMORY (BOND)

State file for BOND's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. BOND writes everything else.

## WATERMARK

Watermark: 2026-12-23 202574278d (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: 2026-12-23

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | BOND outcome (applied, reworded, declined; KURA errors found) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-23 | AUDIT | Opus 5.6 | whole table at 202574278d | 387,184 (live rows) | 294 of 294 | 20 (BQ-0001 to BQ-0020) | `kura_runs/RUN_01_2026-12-23.md` | PARTIAL, 12/24: 8 ruled (BQ-0002 to 0005, 0012 to 0015): 5 applied as written, 3 reworded, 0 declined, 0 KURA errors found; 12 open. Worth the time: BQ-0002 settled which figures a scoring rule reads before the print that could move it. |

## CALIBRATION (BOND's standing rules)

1. None yet. BOND adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Check first whether BQ-0002 was ruled (first-published or revised dealer figures). If revised, KB-BND-683 also needs work.
2. Open the correction packets run 1 listed but did not open; the names are in its "Not covered".
3. Rows 691, 692, 695, 696, 718 pass Stale_By on 12/24, 356 on 12/27, and a larger group on 12/31.
4. The "Uncertain" table in run 1 holds smaller fixes, 471 and 698 first.
5. A withdrawal often sits in Notes while Fact keeps the old claim. Compare the two in every row.
6. Print rows in parts under 25,000 bytes; larger output was cut.
