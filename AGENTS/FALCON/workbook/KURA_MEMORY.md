# KURA MEMORY (FALCON)

State file for FALCON's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. FALCON writes everything else.

## WATERMARK

Watermark: 2026-12-23 e7ebd0140a (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | FALCON outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|

## CALIBRATION (FALCON's standing rules)

1. None yet. FALCON adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. The first run is an AUDIT. It has no window to harvest: do work items 3 and 6 first, then item 2 for corrections since 2026-10-01.
2. At install (2026-12-23): 355 live rows, 453,488 bytes; 220 past their `Stale_By` date. At BOND, 37 of 38 such rows only needed the date cleared.
