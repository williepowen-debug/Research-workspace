# One form for every desk's predictions (proposal)

**Written:** 2026-12-23 17:19 ET, DAEDALUS. **State:** OPTION A RULED by Will, DAEDALUS's chat, 2026-12-23 22:29 ET, verbatim: "predictions A based on your recommendation". Rollout record: § Rollout, at the end.
**Asked by:** Will, DAEDALUS's chat, 2026-12-23 17:16 ET, verbatim: "I think we also need to standardize our preidctions process amongst the agents". This is direction to do the work.

## What exists today (measured 2026-12-23, every tracked live PREDICTIONS.tsv, copies and archives excluded)

| Measure | Count |
|---|---|
| Live ledgers (four of MARCO's sub-desk ledgers are FROZEN since 10/10 and are excluded) | 41 |
| Different column layouts | 21 |
| Different words in the Status column | 71 |
| Calls on file: open / closed | 181 / 496 |
| Closed calls whose Status word does not say right or wrong to the weekly scorecard | 139 of 496. The answer is usually in the Outcome text |
| Open calls with no exact date in the date field | 64 of 181 (some name the date in the text) |
| Open calls with no probability number | 12 of 181: VULCAN 7, MIDAS 4, WATT 1. These desks use a confidence tier |
| Open calls past their window with no reason on the row | None found. OTTO-10 is past 9/30 and is held on purpose until its data covers the period |

**Corrected 2026-12-23 22:34 ET.** The first version, and DAEDALUS's chat to Will at 17:19 ET, said 46 ledgers, 199 open and "at least 9" overdue, six at MARCO's sub-desks. That was wrong: those six sit in frozen files, some with the grade already in MARCO's main ledger, and the two VIOLET rows marked HELD were graded on 9/17 ("held" meant the claim held). HSG-01 and HSG-02 are ungraded and frozen, as their file says.

Method: a script read each header and Status cell; the closed-call count uses the scorecard's own word map.

**The rules are not the gap.** `FORGE/PREDICTION_DISCIPLINE.md` already says how to write, re-mark and grade a call, and `BLUEPRINTS/STATE_VOCABULARY.md` Class 3 already names five status words. Seven newer desks (FERT, FLG, GIBBS, ISHM, KREW, QUBE, CYPHER) already share one layout. The older desks never moved to it. So this proposal adds no new rulebook; it finishes the form.

## The form

Same column names, same order, at every desk. It is the seven newer desks' layout with one column added (Resolution_Criteria) and `Date` named `Date_Made`.

| Column | What goes in it |
|---|---|
| ID | Never reused |
| Date_Made | YYYY-MM-DD |
| Prediction | One claim |
| Confidence | A probability number. A change is written `35% [2026-08-07] (was 65% [2026-07-17])`, as already ruled (WQ-112) |
| Timeframe | The window in words |
| Resolve_By | One exact date, always filled |
| Resolution_Criteria | The named source that settles it, and what counts as right, wrong or no verdict |
| Status | `OPEN` · `HIT` · `MISS` · `NO-VERDICT` · `VOID` · `STUCK`, nothing else first in the cell |
| Date_Resolved | YYYY-MM-DD, first in the cell: the day the deciding outcome became knowable (see the readings below) |
| Outcome | What happened, with source |
| If_Falsified_Action | What the desk does if wrong |
| Notes | Everything else, including any column a desk has today that is not above |

`NO-VERDICT` is new to the list. BOND, CARL, CREED, HAWK and SHADE already use it for a call that landed in a band its own terms left ungraded. That is different from `VOID`, where the premise failed.

### Readings of the form (added 2026-12-24 09:23 ET; items 1 and 2 on Will's word, PROME's chat 09:19 ET, relayed in `inbox/processed/2026-12-24_from-PROME_will-0919-remaining-sr1-terms.md`; items 3 to 6 answer PROME's readers and are DAEDALUS's, as the form's owner)

1. **`Date_Resolved` is the day the deciding outcome became knowable:** the publication day of the print, or the close that settled it. For "did not happen inside the window" it is the last day of the window. For `VOID` it is the day the premise failed. The day the grade was written is a different day: it goes in Notes ("graded YYYY-MM-DD") or stays in git. No thirteenth column. An older cell written `2026-09-23 (event) / 2026-09-28 (graded)` already has the deciding day first and stands.
2. **When the deciding day is not on record, the cell is never a guessed day.** A call closed before the form keeps the mover's bound, `before 2026-12-24 (date in Prediction, Outcome or Notes)`, until its owner finds the day in its own dated records and writes it. Only the mover writes a bound, and only in those words: every reader takes any other date in this cell as the day (`by …`, `prior to …` and `(before …)` all read as dates). A call closed from 2026-12-24 on always has a deciding day, because the desk grades it from the print or close.
3. **A partial or mixed result takes `HIT` or `MISS` on the row's own words, with the nuance in brackets after the word** (`HIT (partial: offshore only)`, `MISS (direction right, size short)`), as `BLUEPRINTS/STATE_VOCABULARY.md` Class 3 already says. If the row's own terms leave the result ungraded, the word is `NO-VERDICT`. Half credit is a desk's own scoring and is read from the brackets; it is not a seventh word (CARL's 0.5 for MIXED is settled with CARL at its move).
4. **"Closed before 2026-12-24" means the grade was written before that day.** The check can only read `Date_Resolved`, the deciding day, so a grade written late in an old word for a call decided before 12/24 passes the check. That is a limit of the check, not a permission.
5. **A script that only tests for `OPEN` does not "read the old status words".** `OPEN` is the same word in both lists, so such a desk closes calls in the six words from 12/24. The exception in § Rollout is for a script that names an old closing word (CONFIRMED, FALSIFIED, RESOLVED, TRUE, FALSE and the like).
6. **An old word written under the exception after 12/24 is restated by its owner after the move.** The move changes no cell, so the check prints the row as a form defect until then; the move packet lists each such row with the word the scorecard's map gives it, for the owner to confirm.

## The process, the same at every desk

1. **Register:** all fields filled before the outcome is known; the date goes to PROME's docket (already ruled, WQ-596).
2. **At startup:** one shared script lists open calls past Resolve_By, replacing the separate due-date code desks have now.
3. **Grade:** on the words as written, with the source; a "did not happen" grade records the search (already ruled).
4. *(WITHDRAWN 12/23, see § Rollout.)* **Score:** the weekly scorecard shows each desk's record and whether its probabilities were too high or too low. A desk with few graded calls shows the count and no rating.

## What does not change

- No call's text, probability, date or grade. An open call that lacks a date or number gets one from its owner, marked with the day it was added; DAEDALUS never supplies one.
- Closed calls keep their original words. A separate list maps each old word to a standard one for scoring; the owning desk settles any the Outcome text leaves unclear.
- Where the file sits (`workbook/` or `thesis/`).

## Options

| | What happens | For | Against |
|---|---|---|---|
| **A (recommended)** | Every ledger moves to the form. DAEDALUS does it desk by desk while each is idle, and fixes and tests that desk's scripts in the same commit | One readable record across the fleet; overdue calls cannot hide | 61 scripts name these files, so a missed one could break a startup check. Desks owe answers on dates and probabilities |
| B | New calls only; old files stay | Almost no risk | Two layouts in each file for months, and no fleet-wide record until the old calls run off |
| C | Status words only | Quick; fixes most of the scoring gap | Dates, probabilities and criteria stay uneven |

**Order under A:** (1) shared script and word map, tested; (2) the seven newer desks, which are one column away from the form; (3) the remaining desks in batches, live desks last. *(Order changed 22:34 ET with the correction above; it had MARCO first.)* Calls due 12/31 are graded before their file moves.

**What would show it was a mistake:** a desk's startup check fails because of the move, or any prediction's text, probability or grade differs before and after. The second is compared row by row on every move, and stops the rollout.

## Rollout

**Tools:** `scripts/prediction_ledger.py` (read-only check, 20 self-tests) and `AGENTS/DAEDALUS/scripts/prediction_move.py` (moves one file, refuses if any cell would change). `NO-VERDICT` is in `BLUEPRINTS/STATE_VOCABULARY.md` Class 3.

| Batch | Desks | State |
|---|---|---|
| 1 | FERT, FLG, GIBBS, ISHM, CYPHER | MOVED 2026-12-23 22:34 ET. 32 rows, every cell kept. Startup output identical before and after except the clock line; FERT 25, ISHM 39 and CYPHER 39 tests pass (three sample rows in ISHM's and CYPHER's tests had the old column order and were updated) |
| 1b | KREW, QUBE | CLEARED TO MOVE, not moved. Will ruled WILL_QUEUE 979 A 12/24 08:14 ET and `PROME/tools/levels_page.py:566` now accepts `Date_Made`. They move after KRW-02, KRW-03 and QUB-03 (due 12/31) are graded. At the move: an open row's Status stays a bare `OPEN` (the levels page draws only that exact word); no price bar leaves the Prediction cell; no cell opens with an unclosed double quote; never between 16:30 and 20:00 ET on a day the page builds without telling PROME |
| 2 | CRUISE, SHADE, HOMER, WAL, WATT | MOVED 2026-12-23 22:43 ET. 43 rows, every cell kept. HOMER's and WAL's due checks and the weekly scorecard's counts print the same before and after; WATT's and WAL's changed scripts were seen to flag a late call. Cells owed: CRUISE 1 date, SHADE 4 dates, WATT 1 probability (packets sent) |
| 3 | VIOLET, VULCAN | MOVED 2026-12-23 22:51 ET. 21 rows, every cell kept. VULCAN's startup, countdown, validator and memory-cycle view, and the fleet forecast report, print the same before and after; its changed scripts were seen to flag a late call and a missing label. Cells owed: VULCAN 7 probabilities (packet sent) |
| 4 | Every other live desk: each holds a call due about 12/31 | After those calls are graded. HENRY's open rows keep their deadline in `Resolution_Date` (HEN-61 is due 12/31): map by hand. CREED's `Resolves_On` holds sources, not dates: map it to Resolution_Criteria by hand. Scripts or commands to change with the file: HAWK, CARL (commands count columns); LABOR, LIQUID, ZHAO, CARL, OTTO, MIDAS, BROCK, CREED, HENRY, MARCO (old column names) |

A ledger that had no resolved-date column gets "before 2026-12-24 (date in Prediction, Outcome or Notes)" on its closed rows; no date is made up. **Readers of that bound (SR-1, 12/24):** `scripts/prediction_ledger.py` (the check), `AGENTS/DAEDALUS/scripts/scorecard.py` v1.5 and `dark_window_check.py`, and `PROME/tools/forecast_report.py` all read a cell that begins `before` as no date. Record: `runs/2026-12-24_SCORECARD_V1_5_REPAIR/RESULT.md`. The mover's words stay exactly as they are.

**Cells that stay empty for good:** VULCAN-08, -10 and -192 have no probability anywhere on record. Will, 12/24: "Preserve the original probability vintage; do not invent retrospective forecasts". The check keeps printing three form defects there; they are known gaps, not work owed. DAEDALUS's 12/23 packet to VULCAN asked for a probability where none existed and is corrected by this line.

**Broken promise, recorded:** the plan said calls due 12/31 are graded before their file moves. FERT-16 and CYP-03, 05, 06, 07, 08 were moved before that. Their cells are unchanged and both desks' checks pass. Batch 3 held no such call, and batch 4 waits for the grades.

**Two rules for desks not yet moved, answered to PROME 2026-12-24 08:07 ET for the canon line (D:L1865):** (1) a new call goes in the ledger's existing columns; the desk never re-columns its file or starts a second table. (2) A call closed on or after 2026-12-24 takes one of the six words, moved or not. **Exception, in the canon's wording since 2026-12-24 (accepted by DAEDALUS 12/24; `FORGE/PREDICTION_DISCIPLINE.md` § Registration, first bullet):** a desk whose ledger is not yet moved and whose own scripts read, count or check the old status words keeps those words until DAEDALUS moves its ledger and changes the scripts in the same commit; a desk that is unsure keeps its old word and tells DAEDALUS. At each such move, grades written in old words after 12/24 print as form defects until the owner restates the word (reading 6).

| Desk | Script that names an old closing word (each read at the file by DAEDALUS 2026-12-24) | With a new word today | Disposition |
|---|---|---|---|
| CARL | `scripts/brier_audit.py:45` | miscounts | DEFERRED to CARL's move, batch 4; half credit settled then (reading 3) |
| SAM | `scripts/closeout_check.py:351-367`, `scripts/lib/boot_context.py:12` | miscounts | DEFERRED to SAM's move, batch 4 |
| BOND | `monitors/kb_lint.py`, `PRED_STATUS` (OPEN, TRUE, FALSE, NO-VERDICT, VOID) | lint fails, loud | DEFERRED to BOND's move, batch 4 |
| BROCK | `scripts/brock_selfcheck.py:92` (resolved only on RESOLVED or CONFIRMED) | the call drops out, silent | DEFERRED to BROCK's move, batch 4; silent, so BROCK keeps old words until then |
| OTTO | `scripts/predictions_due.py:89` (final only on CONFIRMED or FALSIFIED) | listed unresolved, loud | DEFERRED to OTTO's move, batch 4 |
| ZHAO | `scripts/boot.py`, `TERMINAL` (RESOLVED, CONFIRMED, FALSIFIED, VOID) | listed unresolved, loud | DEFERRED to ZHAO's move, batch 4 |
| CREED | `scripts/creed_selfcheck.py:135-136` (counts only RESOLVED) | the call drops out, silent | DEFERRED to CREED's move, batch 4. NOT named in the canon bullet: PROME asked 12/24 to name it |
| RED | `scripts/closeout_check.py:258` (a row needs ACTIVE-class Status or a CORRECT or WRONG token) | closeout fails, loud | DEFERRED to RED's move, batch 4. NOT named in the canon bullet: PROME asked 12/24 to name it |
| VULCAN (moved) | `scripts/catalyst_countdown.py`, `CLOSED_STATUS` lacked NO-VERDICT | re-listed a closed call | FIXED by VULCAN 12/24 (2ca96d409b); PROME re-ran it |

Found by pattern search by three readers and by DAEDALUS; not a complete list, and no further search is planned (Will 12/24: no new audit). Each move reads the desk's scripts again before it writes.

**Step 4 (accuracy by desk) is WITHDRAWN by DAEDALUS** 2026-12-23 22:43 ET: Will ruled against it on row 973 the same evening. Row 978 closed with no change (class C3, PROME, 12/23).

**Known limits:** in a moved file, "as written in Prediction and Notes" in Resolution_Criteria means the source is named there; it is written only where the open calls were read. Elsewhere the mover writes MISSING, and the check lists it for the owner. The scorecard's list of ledgers (`scorecards/LEDGERS.tsv`) names columns by header and must be updated for any desk whose status, date or outcome column is renamed (BROCK, HENRY, MIDAS, OTTO, VULCAN, WATT, VIOLET).
