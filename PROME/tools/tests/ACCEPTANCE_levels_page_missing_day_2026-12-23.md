# Acceptance conditions: the levels page and a trading day missing from its price pull

**Written before any edit**, Wed 2026-12-23 evening, by PROME prome-ffc (context ffc895d1, laptop). Tool: `PROME/tools/levels_page.py`; page `PROME/state/levels_page/index.html`. Authority and plan: `PROME/proposals/2026-12-23_wq976-RULED.md` (Will, WILL_QUEUE 976 A with seven conditions; steps P1 to P10, invariants V1 to V6). Reads: one on the plan before the build, one on the result. Builder: one shadow clone, after the forecast-listing build is committed.

## The defect, verified at the artifact

On 12/23 Yahoo's daily history had no bar for Tue 12/22 for KRE or QQQ. The build ran clean and the rig passed 906 of 906. The summary read QQQ minus 0.11% (true plus 1.21%) and KRE plus 0.51% (true plus 0.66%), and every moving average was one session off. A second defect sits beside it: a failed pull silently falls back to saved files that stopped on 12/01 and 12/02.

## Conditions

Tests never touch the network: the pull is supplied to the loader as a frame. Desk files are fixture files in a temporary folder. "Refuses" means: non-zero exit, the reason printed, and the output folder byte-for-byte as it was.

| # | Will's case | Condition |
|---|---|---|
| D1 | Complete inputs | The pull holds every desk-file date in the window and no overlapping close differs by more than $0.01: the build writes. `prices_*.csv`, `levels_*.csv`, `calls.csv` and `events.csv` are byte-identical to the output of the code before this repair from the same frames; `summary.csv` differs only by an empty `source_note` column |
| D2 | Allowed small gap | One, two and three distinct missing dates for a fund: each is filled with the desk file's Close; the one-day change and the 20, 50 and 200 day averages equal those computed from the complete series; `source_note` names every filled date, its close, the desk and the file. Tested with the missing date in the middle, as the LAST date before the final one (the 12/22 case), and as the final date |
| D3 | Over-cap gap | Four missing dates for one fund: refuses and lists all four. It does not fill three. The other fund's files are not written either |
| D4 | Conflicting prices | An overlapping close differing by $0.02: refuses and prints each conflicting date, both values, the fund and the owning desk. A difference of exactly $0.01 passes. A difference of $0.004 passes. A conflict OUTSIDE the window (a date older than the window's first date, or after the settled cut) is not compared and does not refuse |
| D5 | Fresh-pull failure | The pull raises: refuses. The pull returns 250 rows or fewer: refuses. The pull holds one date twice: refuses. None of these reads the desk file as a substitute. A pulled row with a blank Close is a missing date: filled if the desk file has it (and counted toward the cap of three). The desk file missing or without `Date` and `Close`: refuses |
| D6 | Adjusted-value handling | A filled date has a blank relative value in `prices_*.csv`; no adjusted value exists for it anywhere in the frame; the dates either side keep their relative values; `source_note` says the relative line has no value on the filled dates and why |
| D7 | Window only | The window is the 495 most recent desk-file dates on or before the settled cut. A desk-file date older than those is neither compared, filled nor counted. A desk-file date after the settled cut is neither compared, filled nor counted. A pull that is short at its FRONT by four or more window dates refuses (it cannot shrink the window); short by one to three, those dates are filled like any other. A desk file with fewer than 495 dates on or before the cut: refuses |
| D8 | All checks before any write | Fund one clean and fund two refusing (each of D3, D4, D5): no file of fund one is written or changed |
| D9 | Desk files untouched | The desk fixture files are byte-identical before and after every test above; the loader opens them for reading only |
| D10 | Offline is explicit and labelled | `--offline` reads the running files `AGENTS/KREW/collection/prices/KRE.csv` and `AGENTS/QUBE/collection/prices/QQQ.csv`; `source_note` for each fund says the page was built offline from the desk's saved prices and not checked against a fresh pull; a normal build never takes this path |
| D11 | The page shows the note | With a non-empty `source_note` the built page shows it under that fund's status line; with an empty one nothing is shown. Shown by the rig or by a rendered check the builder names; if the builder cannot render the page, this condition is reported NOT TESTED, never assumed |
| D12 | Nothing else moves | `--selftest` passes with no existing check edited; `python3 PROME/tools/tests/levels_page_rig.py --data PROME/state/levels_page` passes on the committed folder; any rig edit is only what admits the new column and is declared |

## Neighbours considered

| Category | Case to test, or why not |
|---|---|
| Ordinary | D1 |
| Overlap | A fund with one missing date AND one conflict: refuses on the conflict and reports both findings (the gap check and the conflict check both run before the build stops). A duplicate date in the desk file with two different closes: refuses (the reference is not usable), naming the date |
| Wrong owner | The conflict message names the desk that owns the file (KREW for KRE, QUBE for QQQ), from `DESKS`, never guessed from the path |
| Missing information | A desk-file row in the window with a blank or non-numeric Close: if the pull holds that date the build goes on and prints the count of such rows; if the pull also lacks it the build REFUSES (the desk file holds the date and neither source can price it). Two identical rows for one desk-file date count as one |
| Concurrent activity | N/A for the tests (fixtures). In use, the build runs after the desks' close routines; a desk appending a row during a build can only add a date after the settled cut or equal to it, and the file is read once (operation checked: one `read_csv` per fund) |

## Outside this repair (Will's condition 7)

A date missing from both sources. Independent confirmation of any close. The cap of three is Will's number.

## Completion note

**2026-12-23 20:45 ET (`date`), PROME prome-ffc.** reads: 2 (the plan read before any edit, ledger `PROME/proposals/2026-12-23_wq976-PLAN-READ-LEDGER.md`; the result read on the finished code, one Opus reader with its own counterexamples, ledger `PROME/proposals/2026-12-23_wq976-RESULT-READ-LEDGER.md`). Nothing was edited after the result read.

| State | What it covers |
|---|---|
| IMPLEMENTED | Plan steps P1 to P10 in `levels_page.py`; one optional `source_note` paragraph per fund and one script line in `index.html`. The rig was not edited |
| TESTED | 21 new tests (no network; a fixed clock); `--selftest` passes with no check edited; the rig passes 906 of 906 on the committed folder and on the builder's trial folder. One real-data trial by the builder at 20:37 ET, to a scratch folder, with the evening refusal overridden by `--allow-evening`: one date filled per fund, one-day change KRE +0.66% and QQQ +1.21% (the desks' own figures). That trial is not a valid publishable build |
| INDEPENDENTLY VERIFIED | Verdict: may be called fixed to Will's seven conditions and D1 to D12. 0 wrong · 8 weak · 16 hold. The D1 byte-identity claim reproduced; the author's tests caught all nine faults the reader put into the tool; desk fixture files unchanged by a build |
| STILL UNRESOLVED | The residue below. NOT DONE: no valid current page has been built or published with this code (see DOCKET line 1832) |

**Declared residue (eight weak findings, not fixed):**
1. ⚠️ **The original wrong number can still be produced when BOTH sources lack the day.** A date blank in the pull and absent from the desk file builds silently: the reader reproduced plus 0.51% where the truth was plus 0.66%. This is the case Will's condition 7 puts outside the repair. It is why PROME's hand check against the desks' closes stays part of every rebuild.
2. A desk-file close of 0 would be accepted as a fill and enter the averages.
3. A desk file up to about 10 sessions stale still builds; the unchecked recent dates are only printed.
4. Dates older than the window are not checked; a 2025 average could differ by about a cent.
5. A non-numeric close in the PULL crashes without naming the fund; nothing is written.
6. When the FINAL date is a filled date, the relative line, its dot and its end number stop one session early, and the chart's screen-reader text still says "at the last close".
7. A filled date in the middle: the relative line is drawn straight across it with no visible gap; the note under the status line is the only tell.
8. The builder's report does not say its 20:37 ET trial used `--allow-evening`.

**Also open, found by the builder:** a write failing part way (a full disk) could leave new and old files mixed; the rig writes its harness page to its default work folder outside the scratch area.

**How the build went (Will asked):** the plan read cost one round of four wording fixes by PROME before the build. Brief of about 45 lines plus the record and this file; one run of about seven minutes; no stop, no rework, no PROME edit to the code.

## Patch conditions E1 to E3 (written 2026-12-23 20:54 ET, `date`, before the patch; Will 20:53 ET, verbatim in the record)

Same rules as above: no network in tests, a fixed clock, fixture desk files, "refuses" means non-zero exit, the reason printed, the output folder byte for byte as it was.

| # | Condition |
|---|---|
| E1 | **A known date is never dropped.** A pulled date on or before the settled cut whose close is blank or NaN stays a known date through validation. (a) The desk file holds a valid close for it: it is filled, counted toward the cap of three, and named in `source_note`. (b) The desk file lacks the date, or holds it with no valid close: the build REFUSES before any write and names the date. (c) The reader's counterexample: the second-to-last date blank in the pull and absent from the desk file: refuses (before the patch it wrote a wrong one-day change). (d) Three blank pulled dates the desk file can price plus one more missing date: four in all, refuses. (e) A blank pulled date older than the window that the desk file can price: filled and counted; one it cannot price: refuses. A pulled row dated AFTER the settled cut is still left out as today |
| E2 | **Zero and negative closes are not prices.** (a) A pulled close of 0 or below is treated as a blank pulled close (E1 applies). (b) A desk-file close of 0 or below is never used as a fill: where a fill needs it, the build refuses and names the date. (c) A desk-file close of 0 or below on a date the pull holds with a valid close: the build goes on, prints the count with the blank reference rows, and runs no conflict check on that date. (d) `--offline`: a close of 0 or below inside the last 495 desk dates refuses, as a blank does |
| E3 | **The relative line's end says its own date.** When the last relative value's date is earlier than the last price close's date: the number drawn at the line's end is followed by that date, and the chart's accessible label gives the value "on" that date and does not contain the words "at the last close". When the two dates are equal: the end number and the label are exactly what they are before the patch |
| E4 | **Nothing that passed stops passing.** The 21 existing tests of `test_levels_page_missing_day.py` pass; a test may be edited only where E1 or E2 changes the required outcome of that exact case, and each such edit is listed in the report with its reason. `--selftest` passes unedited. The rig passes 906 of 906 on the committed folder. D1's byte-identity on complete inputs still holds |

**Files the builder may change for the patch:** `PROME/tools/levels_page.py` · `PROME/state/levels_page/index.html` (the relative line's end label and its accessible label, nothing else) · `PROME/tools/tests/test_levels_page_missing_day.py` · `PROME/tools/tests/REPORT_levels_page_missing_day_2026-12-23.md` (a dated section added). All other residue stays as declared. No desk file is touched.

## Completion note for the patch (2026-12-23 21:04 ET, `date`; PROME prome-ffc)

reads: 3, the ceiling for this episode and the last (plan; result; this patch's read, authorized by Will by name at 20:53 ET; one Opus reader with its own counterexamples; ledger `PROME/proposals/2026-12-23_wq976-FINAL-READ-LEDGER.md`). Nothing was edited after the read. No further repair or read starts on this episode without Will's word.

| State | What it covers |
|---|---|
| IMPLEMENTED | E1: a pulled date on or before the cut with no valid close is kept and is filled from the desk file (counted, named) or the build refuses. E2: a close of zero or below is not a price in either source, offline included. E3: the relative line's end number and accessible label carry the line's own date when it ends before the last close |
| TESTED | 34 tests (the 21 earlier ones unedited, 13 new), E3 rendered in headless Chrome; `--selftest` unedited; rig 906 of 906 on the committed folder. No vendor pull and no evening override were used for the patch |
| INDEPENDENTLY VERIFIED | Verdict: the three items are met with previously passing behaviour preserved, and nothing found should stop the page being built with this code. 0 wrong · 5 weak · 16 hold. The main counterexample (second-to-last date blank in the pull and absent from the desk file) refuses; the code before the patch wrote plus 1.66% where the truth was plus 1.81%. With equal dates the rendered page has zero differences from the code before the patch at three widths. D1 still holds |
| STILL UNRESOLVED | The five limits below and the earlier residue (items 2 to 5, 7 and 8 of the first completion note; items 1 and 6 are closed by E1 and E3 for the cases they name). NOT DONE: no valid current page has been built or published with this code; that is 12/24, 16:30 to 20:00 ET, no evening override (DOCKET line 1832) |

**Declared residue of the final read (five weak findings, not fixed):** (1) if the vendor returns a row with a blank close for a day the market was shut and the desk file has no row for it, the build refuses BOTH funds on every run while that row persists; nothing is written and the refusal names the date; offline still builds. (2) The page note says the pull "had no bar" for a date whose bar was there with a blank, zero or negative close. (3) An infinite pulled close still builds if the desk file lacks that date, as before the patch. (4) A zero or negative ADJUSTED close could distort the relative line only, as before the patch. (5) `--offline` drops invalid desk closes older than the last 495 dates without a message.

**Still outside the repair (Will's condition 7):** a date NEITHER source knows about at all.

**How the patch went:** brief of about 40 lines plus E1 to E4; one run of about five minutes; no stop, no rework, no PROME edit.

