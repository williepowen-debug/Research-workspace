# KURA MEMORY (AEOLUS)

State file for AEOLUS's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. AEOLUS writes everything else.

## WATERMARK

Watermark: 2026-12-24 215d733584 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | AEOLUS outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 01 | 2026-12-24 | AUDIT | Opus 5.6 | first run, whole table at b6f0e5a119 | 397,799 (live rows) | 278 of 278 | 20 (AEQ-0001 to 0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (AEOLUS's standing rules)

1. None yet. AEOLUS adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Run 1 was the AUDIT. Next is a HARVEST from the watermark: check first that each ruled ask was applied as written.
2. Most errors here have one cause: a ruling or correction gets its own new row, and the older row keeps its old headline. For each new RULING, CORRECTION or "Supersedes" row, open the rows it names.
3. Many rows put the headline in Entity and the detail in Fact; some do the reverse. Check which field holds the text before quoting it.
4. Due soon: C6 band and Gatun level (2027-01-01), AEO-17 print (early January), WASDE (about 01-12), AEO-03 and the January 24-Month Study (01-15), AEO-02 (early February). Each will leave older rows behind.
5. Most weather rows (St. Johns, Memphis, tides) carry a review date about a week out, so they expire in batches. Clear the date on an observed peak; mark a forecast STALE.
6. Not opened in run 1: most `sources/` files, `VX.tsv` before 2026-08-21, the first half of `CLAUDE.md`.
7. Put no date inside an inline tag in proposed text. In an EXPIRE ask, name a newer row only if it answers the same question; if none does, say "no replacement".
