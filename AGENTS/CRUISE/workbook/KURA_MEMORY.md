# KURA MEMORY (CRUISE)

State file for CRUISE's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. CRUISE writes everything else.

## WATERMARK

Watermark: 2026-12-24 0ce4dd323d (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | CRUISE outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 2026-12-24 | AUDIT | Opus 5.6 | first run, whole table at 1d4a2a04b5 | 227,961 (live rows) | 202 of 202 | 18 (CRQ-0001 to 0018) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (CRUISE's standing rules)

1. None yet. CRUISE adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Run 1 was the AUDIT. Next is a HARVEST from the watermark: check first that each ruled ask was applied as written.
2. The common fault here: a ruling, grade or later print gets its own new row and the older row keeps its old state. For each new grade or ruling, search the live rows for the old score, conviction and count.
3. Due soon: Disney offer read (2027-01-12), Carnival's 10-K (about late January; North America ticket prices, KB-CRU-138 and 304), Norwegian's Q4 print (by 2027-03-15; CRU-13, VX-CRU-05, the 11/17 revolver grade in KB-CRU-258).
4. Price-tape rows and "date not announced" checks expire in batches. One current reading row replaces them all.
5. Rows due 2027-01-31 are mostly Norwegian Q3 results (KB-CRU-208 to 211): clear the date on the reported figures, but expire the guidance when the Q4 print lands.
6. Check ledger text as well as `STATUS.md`: in run 1 STATUS was right and `VX.tsv`, `PREDICTIONS.tsv` and `TRADE.md` lagged.
7. Not opened in run 1: long cells of `VX.tsv`, graded prediction rows, most of `inbox/processed/` and `research/`.
8. Put no date inside an inline tag in proposed text. In an EXPIRE ask, name a newer row only if it answers the same question; if none does, say "none".
