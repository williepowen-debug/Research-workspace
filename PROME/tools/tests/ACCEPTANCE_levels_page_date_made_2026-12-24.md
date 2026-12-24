# ACCEPTANCE — levels_page.py: read a call's registration date from `Date_Made` or `Date`

**Written 2026-12-24 08:15 ET (`date`), BEFORE the edit, by PROME session prome-a29 (context a2923be0, laptop).** Authority: WILL_QUEUE 979, option A, Will's word in PROME's chat on 2026-12-24 at 08:14 ET (the prompt clock), verbatim "979 A": "allow this one line, with one independent read of the result before it is used". A new episode: a different defect from the missing-day repair of 12/23 (row 976), whose three reads are spent and which this edit does not touch.
**reads: 1**, the one Will's word grants and the last for this episode (the result read, 2026-12-24 about 08:19 ET: one read-only Opus reader with its own counterexamples; ledger and script `PROME/reports/2026-12-24_reader-ledger_wq979-date-made/`). No further read or edit of this line without Will's word. No plan read: one line of a tool, not a canon edit, and Will's word names the read.

## The defect, in its own terms
The one prediction form (WILL_QUEUE 974 A) names a ledger's registration-date column `Date_Made`. `build_calls` reads that date as `r.get("Date", "")` (line 566). KREW's and QUBE's ledgers still say `Date` today. When DAEDALUS moves them, the page's calls file would carry an empty `registered` cell for every call, with no error.

## The contract chosen
The registration date is the row's `Date_Made` when that cell has text, otherwise its `Date`, otherwise empty. The one line becomes `r.get("Date_Made") or r.get("Date", "")`, the wording DAEDALUS asked for. Nothing else in the file changes.

## Acceptance conditions
1. The diff of `PROME/tools/levels_page.py` is that one line and no other byte.
2. On the ledgers as committed today (both still `Date`), `build_calls` returns exactly what it returned before the edit: every call, every field.
3. A ledger in the form's twelve columns (`Date_Made`, no `Date`) gives each call its `Date_Made` as `registered`, and every other field as an old-column ledger with the same cells gives it.
4. A ledger with both columns takes `Date_Made`; where a row's `Date_Made` cell is empty it takes that row's `Date`.
5. A ledger with neither column gives an empty `registered` and does not stop the build, as before.
6. `--selftest` still exits 0 with every line ok; the missing-day tests of 12/23 still pass.

## Neighbours considered
- **Ordinary:** condition 2.
- **Overlap:** condition 4 (both columns; a half-moved file).
- **Wrong owner:** the other `r.get("Date")` in the file (the events reader, a desk's `CALENDAR.tsv`) is a different file with its own `Date` column that the form does not rename; not changed. The price read's `Date` (a CSV) likewise.
- **Missing information:** condition 5, and the empty-cell half of condition 4.
- **Concurrent activity:** N/A by operation: one read of each committed ledger per build and no write to a desk's file. A ledger moved between two builds is condition 3 on the later build.

## Not covered
- Whether the page's other reads of a moved ledger still hold (`ID`, `Prediction`, `Confidence`, `Resolve_By`, `Status` keep their names in the form; PROME read the form's twelve column names against these five, by eye, not by test on a real moved KREW or QUBE file, because neither is moved yet). The first build after DAEDALUS moves them is the test; the build of 12/24 runs before that.
- Status words: the page prints the desk's Status cell as written. What the six words do to the page's wording is not examined here.

## Completion note (2026-12-24 08:20 ET, `date`)
- **IMPLEMENTED:** the one line, as the contract says. The diff of the tool is that line and no other byte.
- **TESTED (by the author):** conditions 2 to 6 by `PROME/tools/tests/check_levels_page_date_made.py` (4 of 4), the before and after dumps of `build_calls` on today's ledgers (identical, 9 calls), `--selftest` (every line ok) and the missing-day tests (34 passed).
- **INDEPENDENTLY VERIFIED:** conditions 1 to 6 all MET by the reader's own checks, and no wrong found. Its strongest counterexample: both real ledgers run through DAEDALUS's own mover (`prediction_move.py`, in memory) give every field identical and a byte-identical calls file, where the old line gave an empty registration date for every call. Nothing was edited after the read.
- **STILL UNRESOLVED:** nothing in this line. The first build on a really moved KREW or QUBE file has not happened.

## Declared residue (weak flags from the read; none fixed, none in this line except the first two)
- A whitespace-only `Date_Made` cell beside a filled `Date` is returned as whitespace, with no fallback: slightly looser than "when that cell has text". No such cell exists; the mover writes none.
- A header cell `Date_Made` with a trailing space or a byte-order mark gives an empty registration date. The mover writes neither.
- The registration date reaches `calls.csv` but the page does not display it (read from the page source, not a render): the defect this line prevents was an empty data cell, not a visible one.
- OLDER THAN THIS LINE, for the page's owner and the desks: the page draws a call only when its Status is exactly `OPEN` (`PROME/state/levels_page/index.html` lines 617 and 662, read by PROME); a Status such as `OPEN (was ACTIVE)` would leave the chart silently. Every open KREW and QUBE row is a bare `OPEN` today.
- OLDER THAN THIS LINE: a cell that begins with an unclosed double quote swallows the rows after it (the new `Resolution_Criteria` column adds a place for one); the price level is read from the Prediction cell only; a byte-order mark at the start of a ledger gives zero calls.
- "Not covered" above said a moved real file could not be tested yet. It could have been: the mover already existed. The reader's run covers it.
