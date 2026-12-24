# KURA MEMORY (FALCON)

State file for FALCON's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. FALCON writes everything else.

## WATERMARK

Watermark: 2026-12-23 e7ebd0140a (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | FALCON outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-23 | AUDIT | Opus 5.6 | none (first run); corrections since 2026-10-01 | 453,488 live rows, plus desk files | 355 of 355 | 20 (FQ-0001 to FQ-0020) | `kura_runs/RUN_01_2026-12-23.md` | PARTIAL, 2026-12-24: 4 of 20 ruled (FQ-0001 to 0004), 3 applied, 1 ruled YES; no KURA error found in the four; worth the time. 16 open |

## CALIBRATION (FALCON's standing rules)

1. None yet. FALCON adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Run 1 covered every live row. The next run is a HARVEST from the watermark.
2. When a desk row corrects an older one, search for the old wording: run 1 found the older row usually kept its old headline.
3. Unscored views are graded provisionally, then finally a day later. Check that the first row was updated.
4. A correcting row can itself be given Status CORRECTED and drop out of the live set (KB-750). Check for this.
5. Not opened in run 1: about 65 processed packets since 10/01, and `VESSELS.tsv` and `STRIKES.tsv` row by row.
6. Expired rows at FALCON are not like BOND's: of 220, 131 were finished records, 40 were readings since replaced, 22 described a changed situation and 27 fell under a topic ask.
