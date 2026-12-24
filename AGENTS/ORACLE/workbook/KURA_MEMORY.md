# KURA MEMORY (ORACLE)

State file for ORACLE's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. ORACLE writes everything else.

## WATERMARK

Watermark: 2026-12-19 de409d928f (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | ORACLE outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 2026-12-24 | AUDIT | Opus 5.6 | whole table at ff02f19231; corrections since 2026-10-01 | 224,796 (live rows) | 142 of 142, whole, in ten parts | 20 (ORQ-0001 to ORQ-0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (ORACLE's standing rules)

1. None yet. ORACLE adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Next run is a HARVEST from the watermark ORACLE sets (run 01 proposed `ff02f19231`). Read ORACLE's rulings on ORQ-0001 to 0020 first.
2. About 20 pins end 12/31 and 26 live rows reach their review date by 1/05. Expect one batched ask; the desk sheet's rule (a dated reading does not expire) covers most of them.
3. Check whether these were read: the 12/21 to 12/24 routine reads, SOFR for 12/31 (about 1/04), the January WTI ladder terms, the prediction-market bill (KB-ORC-245).
4. Desk replies in `inbox/` often overturn a row within hours (HENRY's did on KB-ORC-248). Read `inbox/` and `inbox/processed/` against every row that names an open question to a desk.
5. A row that says "Supersedes X" does not mean X was marked. Script it: list X's Status for every such phrase.
6. Many Fact fields hold CSV-style doubled quotes. Pick old text that avoids them.
7. Rows with an empty `Stale_By` never show in the expired list; check them by reading.
8. Put no date inside an inline tag in proposed text. In an EXPIRE ask, name a newer row only if it answers the same question.
