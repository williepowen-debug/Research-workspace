# KURA MEMORY (HAWK)

State file for HAWK's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. HAWK writes everything else.

## WATERMARK

Watermark: 2026-12-22 9a8a6c3681 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: 2026-12-23

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | HAWK outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 2026-12-23 | AUDIT | Opus 5.6 | none (first run); `KB.tsv` at `9a8a6c3681` | 365,829 of live rows, plus about 100,000 of other surfaces (listed in the report) | 303 of 303 | 21 (HQ-0001 to HQ-0021) | `kura_runs/RUN_01_2026-12-23.md` | Ruled 12/24: 18 applied as proposed, 3 reworded (0001, 0005, 0020), 0 declined. 283 field edits matched exactly; no KURA error found in a quoted value. Two weak successors named in HQ-0018 (KB-469, KB-568). Worth the time: yes, it found an unrun test and a withdrawn claim feeding a forecast |

## CALIBRATION (HAWK's standing rules)

1. In an EXPIRE ask, the named successor must answer the same question as the old row. A newer quote on one war-risk leg does not replace a finding about another leg (from HQ-0018, KB-568).

## NEXT RUN HINTS

1. Next run is a HARVEST from `9a8a6c3681`, unless HAWK sets another watermark.
2. First check what HAWK applied from run 1. All 21 asks were closed 12/24; only KB-252, KB-343 and KB-429 remain live past their date (U2, U10, U12).
3. N6: November and December 2026 are recorded CANNOT-FIRE (KB-687); look for the January 2027 reading.
4. Rulings outrun rows here: when Will rules, search the table for "sent to PROME", "pending ruling", "until ruled", "returned to PROME".
5. Corrections are usually logged as a new row that names the old one. Search Notes for "CORRECT", "withdrawn" and "Supersedes", then check the named row was changed.
6. Still open from run 1, under Uncertain in the report: Lithuania stand-down date (628, 643), EU 22nd package dates (429, 433, 651), the Chinese ministry's 12/17 wording (653, 673).
7. Late rows sit at file line = ID + 4. Compute lines by script anyway.
8. Do not use WALTER's `SIG-W-*` cards to settle an item; the brief rules them out and they settled nothing in run 1.
