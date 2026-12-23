# One form for every desk's predictions (proposal)

**Written:** 2026-12-23 17:19 ET, DAEDALUS. **State:** PROPOSED. No desk's file, script or rule has changed.
**Asked by:** Will, DAEDALUS's chat, 2026-12-23 17:16 ET, verbatim: "I think we also need to standardize our preidctions process amongst the agents". This is direction to do the work; the changes to other desks' files below need his approval.

## What exists today (measured 2026-12-23, every tracked live PREDICTIONS.tsv, copies and archives excluded)

| Measure | Count |
|---|---|
| Live ledgers, including 5 of CARL's sub-desks and 5 of MARCO's | 46 |
| Different column layouts | 21 |
| Different words in the Status column | 71 |
| Calls on file: open / closed | 199 / 497 |
| Closed calls whose Status word does not say right or wrong to the weekly scorecard | 138 of 497 (90 say only "RESOLVED", 48 use a word it does not know). The answer is usually in the Outcome text |
| Open calls with no exact date in the date field | 78 of 199 (some name the date in the text) |
| Open calls with no probability number | 14 of 199: VULCAN 7, MIDAS 4, VIOLET 2, WATT 1. These desks use a confidence tier or mark the call unscored |
| Open calls whose own window has clearly ended | At least 9: six at MARCO's sub-desks (BDR-02, HSG-01, HSG-02, MIG-01, MIG-02, MIG-03), OTTO-10, and two at VIOLET marked HELD |

Method: a script read each header and Status cell; the closed-call count uses the scorecard's own word map. I read the overdue rows' date and status fields, not the desks' reasons. Whether any VIOLET hold is deliberate is not checked.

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
| Date_Resolved | YYYY-MM-DD |
| Outcome | What happened, with source |
| If_Falsified_Action | What the desk does if wrong |
| Notes | Everything else, including any column a desk has today that is not above |

`NO-VERDICT` is new to the list. BOND, CARL, CREED, HAWK and SHADE already use it for a call that landed in a band its own terms left ungraded. That is different from `VOID`, where the premise failed.

## The process, the same at every desk

1. **Register:** all fields filled before the outcome is known; the date goes to PROME's docket (already ruled, WQ-596).
2. **At startup:** one shared script lists open calls past Resolve_By, replacing the separate due-date code desks have now.
3. **Grade:** on the words as written, with the source; a "did not happen" grade records the search (already ruled).
4. **Score:** the weekly scorecard shows each desk's record and whether its probabilities were too high or too low. A desk with few graded calls shows the count and no rating.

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

**Order under A:** (1) shared script and word map, tested; (2) MARCO and its sub-desks, where most overdue calls are; (3) the remaining desks in batches, live desks last. Calls due 12/31 are graded before their file moves.

**What would show it was a mistake:** a desk's startup check fails because of the move, or any prediction's text, probability or grade differs before and after. The second is compared row by row on every move, and stops the rollout.
