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
| D4 | Conflicting prices | An overlapping close differing by $0.02: refuses and prints each conflicting date, both values, the fund and the owning desk. A difference of exactly $0.01 passes. A difference of $0.004 passes. A conflict OUTSIDE the window (a date before the pull's first date, or after the settled cut) is not compared and does not refuse |
| D5 | Fresh-pull failure | The pull raises: refuses. The pull returns 250 rows or fewer: refuses. Neither reads the desk file as a substitute. The desk file missing or without `Date` and `Close`: refuses |
| D6 | Adjusted-value handling | A filled date has a blank relative value in `prices_*.csv`; no adjusted value exists for it anywhere in the frame; the dates either side keep their relative values; `source_note` says the relative line has no value on the filled dates and why |
| D7 | Window only | A desk-file date before the pull's first date is neither filled nor counted toward the cap. A desk-file date after the settled cut is neither filled nor counted |
| D8 | All checks before any write | Fund one clean and fund two refusing (each of D3, D4, D5): no file of fund one is written or changed |
| D9 | Desk files untouched | The desk fixture files are byte-identical before and after every test above; the loader opens them for reading only |
| D10 | Offline is explicit and labelled | `--offline` reads the running files `AGENTS/KREW/collection/prices/KRE.csv` and `AGENTS/QUBE/collection/prices/QQQ.csv`; `source_note` for each fund says the page was built offline from the desk's saved prices and not checked against a fresh pull; a normal build never takes this path |
| D11 | The page shows the note | With a non-empty `source_note` the built page shows it under that fund's status line; with an empty one nothing is shown. Shown by the rig or by a rendered check the builder names; if the builder cannot render the page, this condition is reported NOT TESTED, never assumed |
| D12 | Nothing else moves | `--selftest` passes with no existing check edited; `python3 PROME/tools/tests/levels_page_rig.py --data PROME/state/levels_page` passes on the committed folder; any rig edit is only what admits the new column and is declared |

## Neighbours considered

| Category | Case to test, or why not |
|---|---|
| Ordinary | D1 |
| Overlap | A fund with one missing date AND one conflict: refuses on the conflict and reports both findings. A duplicate date in the desk file with two different closes: refuses (the reference is not usable), naming the date |
| Wrong owner | The conflict message names the desk that owns the file (KREW for KRE, QUBE for QQQ), from `DESKS`, never guessed from the path |
| Missing information | A desk-file row with a blank Close inside the window: that date is not usable as a reference; if the pull also lacks it, it is the both-missing case and outside this repair; the build prints the count of blank reference rows |
| Concurrent activity | N/A for the tests (fixtures). In use, the build runs after the desks' close routines; a desk appending a row during a build can only add a date after the settled cut or equal to it, and the file is read once (operation checked: one `read_csv` per fund) |

## Outside this repair (Will's condition 7)

A date missing from both sources. Independent confirmation of any close. The cap of three is Will's number.

## Completion note

*(PROME writes this after the build and the result read: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED · STILL UNRESOLVED.)*
