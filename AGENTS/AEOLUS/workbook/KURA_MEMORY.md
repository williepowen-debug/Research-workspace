# KURA MEMORY (AEOLUS)

State file for AEOLUS's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. AEOLUS writes everything else.

## WATERMARK

Watermark: 2026-12-24 215d733584 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | AEOLUS outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|

## CALIBRATION (AEOLUS's standing rules)

1. None yet. AEOLUS adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. The first run is an AUDIT. It has no window to harvest: do work items 3 and 6 first, then item 2 for corrections since 2026-10-01.
2. At install (2026-12-24): 278 live rows, 397,799 bytes; 107 past their `Stale_By` date. At BOND, 37 of 38 such rows only needed the date cleared.
3. From the first five desks' rulings (12/24): put no date inside an inline tag in proposed text, because the desk applies it on another day. In an EXPIRE ask, name a newer row only if it answers the same question as the old one; if none does, say the row is stale with no replacement.
