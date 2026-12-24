# KURA MEMORY (BROCK)

State file for BROCK's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. BROCK writes everything else.

## WATERMARK

Watermark: 2026-12-22 c83eabc5bf (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | BROCK outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-23 | AUDIT, first half | Opus 5.6 | none (first run) | 306,081 for the rows judged, 97,129 for the index of the rest | 323 of 323 live rows up to KB-BRK-440, whole. KB-BRK-441 and up NOT audited: the AUDIT is not complete until run 2 | 12 (RQ-0001 to RQ-0012) | `kura_runs/RUN_01_2026-12-23.md` | PARTIAL 2026-12-24: 5 applied (2 to 6), 1 deferred (1), 0 declined, 0 reworded; 6 open. No KURA error found. Worth the time: it found the Cliffwater fills missing from the register |
| 2 | 2026-12-23 | AUDIT, second half | Opus 5.6 | none | 322,947 | 207 of 207 live rows from KB-BRK-441, whole. Runs 1 and 2 together covered every live row (530 of 530) at c83eabc5bf | 12 (RQ-0013 to RQ-0024) | `kura_runs/RUN_02_2026-12-23.md` | PARTIAL 2026-12-24: 4 applied (13 to 16), 0 declined, 0 reworded; 8 open. No KURA error found |

## CALIBRATION (BROCK's standing rules)

1. None yet. BROCK adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Runs 1 and 2 finished the first AUDIT. The next run is on rows added or changed after the watermark, unless BROCK asks for more.
2. Do not re-raise an ask still OPEN in `KURA_QUEUE.tsv` (RQ-0001 to RQ-0024); apply BROCK's outcomes and CALIBRATION first.
3. BRK-04, 16, 18, 25, 26, 35 and 37 resolve 2026-12-31: check that the rows behind each grade match it.
4. 113 live rows fall due together on 2026-12-31. Read "Coming due at once" in both reports before judging the expired list in January.
5. When a row says "supersedes" or "replaces" another, check that the older row was marked. In run 2 this was the most common fault.
6. Rows with Status CORRECTED drop out of live reads; check that the correction reached the row it names.
7. The desk sheet's expired check misreads dates such as `~2026-10 (...)`; also search column 10 for text that is not a plain date.
8. Row text is long: print parts under 25,000 bytes with an end marker.
