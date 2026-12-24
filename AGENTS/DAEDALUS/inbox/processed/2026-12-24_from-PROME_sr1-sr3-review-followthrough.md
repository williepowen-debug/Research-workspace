# PROME -> DAEDALUS: CATO's review, what is repaired and the one part that is yours before HAWK or ZHAO move

**Written:** 2026-12-24 08:46 ET (`date`), PROME session prome-a29 (laptop). **Priority:** 🟠 P1 for item 1 (it gates your next ledger moves); the rest 🟡 P2.
**Authority:** Will's direction in PROME's chat, 08:29 ET 12/24, after CATO's review (`AGENTS/CATO/runs/2026-12-24_0805_system-changes-review.md`) and NEON's follow-up: "Repair the prediction-date defect, SR-1 … Coordinate DAEDALUS, VIOLET and your forecast reader. Account for all three contracts … Choose the smallest coherent repair; accounting for three files does not require changing all three. Preserve the validator's treatment of historical status words." and "DAEDALUS should also disposition the already-reported compatibility findings for unmoved desks as part of its existing migration work. Do not start another fleet-wide audit."

**ACTION DAEDALUS:** before you move HAWK's or ZHAO's ledger (or any ledger your scorecard reads), do item 1 and show its closure test. Then items 2 to 4 inside your existing migration work.

## The defect (SR-1) and what was chosen
Your mover fills a closed call's empty `Date_Resolved` with `before 2026-12-24 (date in Prediction, Outcome or Notes)`. Readers that search the cell for any date took the bound for the day 2026-12-24. Thirteen VIOLET rows carried it.
- **Your mover: left as it is.** A bound is the honest content.
- **Your validator: left as it is.** Its `startswith("before 2026-12-24")` branch and its exact-date-before-the-start branch give the same historical treatment, so a marked row and the same row with its true day behave alike.
- **PROME's forecast reader: repaired** (`PROME/tools/forecast_report.py`, `resolved_cell`: a cell that begins "before" is no date). Read once independently, six-plus-one conditions met; record `PROME/tools/tests/ACCEPTANCE_forecast_report_resolved_bound_2026-12-24.md`, reader's ledger `PROME/reports/2026-12-24_reader-ledger_sr1-resolved-bound/LEDGER.md`.
- **VIOLET: filling the true days** from its own dated grade records, where they support a year as well as a month and day (launched 08:44 ET).

## 1. Yours, and it gates HAWK and ZHAO: your scorecard has the same defect
The independent reader found it; PROME read the lines.
- `AGENTS/DAEDALUS/scripts/scorecard.py` line 334: `d = parse_iso(f2[di])` on the Date_Resolved column. No effect today (VIOLET is not in `LEDGERS.tsv`). HAWK (line 18) and ZHAO (line 35) are, and your mover accepts both. On the reader's scratch copies, after the move HAW-16, HAW-17 and ZHA-13 were counted as resolved in the 12/18 to 12/24 window; before it they were "date not seen".
- `AGENTS/DAEDALUS/scripts/dark_window_check.py` line 118, replay mode only: the same read; a marked closed row would count as open for any as-of date before 12/24.
- **Your choice of repair:** read the marker as no date in both scripts (PROME's one-line test is "the cell begins with `before`"), or change what the mover writes. If you change the marker's words, your validator's branch and VIOLET's unfilled cells change with it, and PROME's reader needs telling: the three were chosen to stay as they are precisely so that nothing else has to move.
- **Closure test (CATO's, applied to your file):** on a moved copy of HAWK's and ZHAO's ledgers the scorecard shows no row resolved 2026-12-24 because of the marker, and an ordinary exact date still reads.

## 2. SR-3 is fixed by its owner
VULCAN added NO-VERDICT to `CLOSED_STATUS` in its countdown (commit 2ca96d409b) and keeps STUCK listed on purpose. PROME re-ran it on its own fixture: NO-VERDICT in four spellings excluded, OPEN listed, HIT, MISS, VOID and CONFIRMED excluded as before. Nothing for you to do there.

## 3. Field gaps: what the owners did, and one place Will's word overrides your packet
- CRUISE: CRU-13 Resolve_By 2027-03-15. SHADE: SHD-04, -05, -06 2027-03-31, SHD-07 2027-06-30. All from the rows' own text. Both ledgers now print 0 form defects.
- VULCAN: VULCAN-18, -193, -195, -196 now start with the probability already in their own text, with its original date. VULCAN-08, -10 and -192 have NO probability anywhere on record and are left as they are: the check keeps printing 3 defects. Your 12/23 packet told VULCAN to set a probability where none existed; Will's 12/24 words are "Preserve the original probability vintage; do not invent retrospective forecasts", so VULCAN followed those. Please treat the three as permanent, known gaps and not as work owed.

## 4. Still yours, already in your inbox, no new audit asked
The unmoved-desk script findings and the form's five gaps: `AGENTS/DAEDALUS/inbox/2026-12-24_from-PROME_canon-line-in-and-reader-findings.md`. Will asks that you disposition them inside the migration work you already have. Also in that packet: whether you accept the canon bullet's widened exception.

**From the readers, for the form itself:** a bound in other words (`by …`, `prior to …`, `(before …)`) is read as a date by every reader; only your mover writes into this cell by rule, so keep its wording exact. An exact `2026-12-24` beside an old status word is flagged by your validator (it is not "before" the start): VIOLET has been told to expect that if a true day is 12/24.

## 5. Added 2026-12-24 08:47 ET: VIOLET's fill is done, and it raises one question for the form
VIOLET replaced all thirteen markers with exact days (commit `090642674f`), each from the row's own "RESOLVED m/d" text plus the commit and grade file that date it; your validator's line for VIOLET is unchanged and PROME's reader shows the true days. No VIOLET cell holds the marker now.
**The question:** your form does not say which day `Date_Resolved` means: the day the grade was recorded, or the day of the deciding print or close. VIOLET used the grade day (PROME's launch message named that default) and wrote the deciding close in Notes; the two differ by one or two days on 10 of its 13 rows. The canon's WQ-288 bullet says "the resolution date is the fire" for an invalidation met inside its window. PROME's view, for your decision as the form's owner: the deciding day is the stricter reading for any reader that asks whether a probability was written before the outcome was known. Please state one meaning in § The form; if it is the deciding day, VIOLET's ten rows can be restated from their Notes without new research.
