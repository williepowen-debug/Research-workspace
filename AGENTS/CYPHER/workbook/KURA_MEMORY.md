# KURA MEMORY (CYPHER)

State file for CYPHER's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. CYPHER writes everything else.

## WATERMARK

Watermark: 2026-12-22 76a44ba5a0 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | CYPHER outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 2026-12-24 | AUDIT | Opus 5.6 | whole table; corrections since 2026-10-01 from the ledgers | 133,213 (live rows) | 187 of 187, whole, in six parts | 20 (CYQ-0001 to CYQ-0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (CYPHER's standing rules)

1. None yet. CYPHER adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Next run is a HARVEST from the watermark CYPHER sets. Check first which of CYQ-0001 to CYQ-0020 were applied; do not raise a declined one again.
2. CYP-03, CYP-05 to CYP-08 close 12/31, CYP-01 on 2027-01-08, CYP-02 on 2027-01-31: look for rows their grades overturn (012, 020, 037, 110, 120, 125, 147).
3. The NemesIIS finance test closes 2027-01-07: rows 178, 182, 186.
4. `INCIDENTS.tsv` (325 KB) was read only at the start and end of each row in run 01. Next AUDIT, read it whole in parts.
5. Most errors found were December rows overtaken within days by an incident note: start from the dated notes in `INCIDENTS.tsv`, then search the table.
6. `grep` here is ugrep and rejects patterns such as `.{200}word.{200}` with an error that is easy to miss; use Python for context searches.
7. The scratchpad is shared with other desks' helpers: work in a private subfolder.
8. Put no date inside an inline tag in proposed text. In an EXPIRE ask, name a newer row only if it answers the same question.
9. Not queued, worth a look: Coles dates (136 against 170), attribution basis (086 against 118), theme tags (128 to 130, 142, 153).
