# KURA MEMORY (BROCK)

State file for BROCK's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. BROCK writes everything else.

## WATERMARK

Watermark: 2026-12-22 c83eabc5bf (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | BROCK outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|

## CALIBRATION (BROCK's standing rules)

1. None yet. BROCK adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. The first run is an AUDIT. It has no window to harvest: do work items 3 and 6 first, then item 2 for corrections since 2026-10-01.
2. At install (2026-12-23): 530 live rows, 629,028 bytes; 156 past their `Stale_By` date. At BOND, 37 of 38 such rows only needed the date cleared.
