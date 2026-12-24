0 ❌ · 5 ⚠️ · 16 ✓. The three items are met with previously passing behaviour preserved; no finding is consequential enough that the page should not be built with this code tomorrow.

Reader 3 of 3, WQ-976, Wed 2026-12-23. Harness: `reader-l3/ce.py`, output `reader-l3/ce.log`; page render `reader-l3/render.py` (both in this scratchpad). HEAD's tool and page equal commit 58ff7def6a. No vendor contact: `yfinance` was stubbed. KRE fixture, true one-day change +1.81%. "C" = `.venv/bin/python -I reader-l3/ce.py reader-l3`; "R" = the same with `render.py`.

## Limits (⚠️)

| # | Claim | Artifact | Command | Observed | Smallest change |
|---|---|---|---|---|---|
| W1 | A vendor blank row for a closed day blocks the build | `levels_page.py` check_and_fill, `missing`/`unpriced`; Sunday 12/20 row, blank, desk has no row | C | NEW refuses, both funds, nothing written, names the date. HEAD built correctly (+1.81). It repeats every run until the vendor drops the row or the desk file has a price for it. Fails safe; follows from item 1 as written; `--offline` still builds | none; declare |
| W2 | The page note is loose for a blank bar | load_prices, `note` "had no bar for" | C | A blank, 0 or negative bar that is filled is described as "had no bar"; the vendor had a bar without a valid close. The filled date, price and source are right. Builder declares it | none; or "no valid close" |
| W3 | An infinite pulled close is accepted if the desk file lacks the date | read_pull (`closes <= 0` only); desk side does convert infinity to blank | C | inf at -2: builds, chg -100.00. inf at -1: builds, chg +inf. Identical at HEAD. With the desk row present: CONFLICT, refuses. Outside the owner's words (blank/NaN, zero, negative) and not a known vendor output. The build does print the date as "not compared" | treat infinity as blank in read_pull |
| W4 | Zero or negative ADJUSTED closes, fund or peer, are not screened | add_relative; Adj Close 0 or -5 | C | rel cell becomes inf, 0.00000 or -0.06989. Identical at HEAD. Never touches close, one-day change or averages; relative line only. Item 2 and E2 are read here as the unadjusted close | none; declare |
| W5 | `--offline` drops a blank/0/negative desk close older than the last 495 dates with no message | load_prices offline branch, `desk.dropna()` | C | Builds; a 0 no longer enters (at HEAD it did, row 2025-01-22 printed 0.00). E2(d) requires refusal only inside 495. Averages near the left edge can be one session off | none; declare |

## Met (✓)

| # | Claim | Artifact | Command | Observed | Smallest change |
|---|---|---|---|---|---|
| 1a | -2 blank, desk lacks | ce.py 1a | C | NEW refuses, files untouched, names 12/22. HEAD built +1.66 | none |
| 1b | -1 blank, desk lacks | ce.py 1b | C | NEW refuses. HEAD built with last date 12/22, -0.14 | none |
| 1c | blank, desk prices it | ce.py 1c, 1d' | C | Filled, named, +1.81; 2 blank + 1 lacking = 3, builds | none |
| 1d | 2 blank + 2 lacking | ce.py 1d | C | Refuses, "missing 4 dates", all listed | none |
| 1e | blank older than the window | ce.py 1e | C | Priced: filled and named. Unpriced: refuses. HEAD dropped both silently | none |
| 1f | blank row after the cut | ce.py 1f | C | Left out, builds, as HEAD | none |
| 1g | no remaining drop path in a normal build | read_pull, load_prices, check_and_fill, add_relative | code read + C | The only `dropna` on the pull now follows `known = df.index`; None in an object column also refuses. Peer dates only reindex onto the fund's. W3 is the one non-price that passes, as a value | none |
| 2a | pulled 0, -1, -0.0, 0.0001 | ce.py | C | First three: filled if the desk prices it, else refuses (HEAD: conflict, crash, or -5732.00). 0.0001 treated as a price: conflict against the desk; builds if the desk lacks it, as HEAD | none |
| 2b | desk 0, -5 | ce.py | C | Needed for a fill: refuses, also older than the window. Beside a valid pulled close: builds, counted as not compared. Offline in the window: refuses. No zero or negative close reached the change or an average | none |
| 2c | cap and plain missing dates unchanged | ce.py plain 1, 3, 4; drop1, drop3 | C | Same results; all output files byte-identical to HEAD on the drop cases | none |
| 3a | earlier relative end | index.html 809-822 | R | RENDERED at 1163, 700, 320 px: "100.0 · Dec 22, 2026" (320: "100.0 · 12/22"); label "100.0 on Dec 22, 2026"; no "at the last close" | none |
| 3b | equal dates, and nothing else moved | index.html | R | RENDERED, complete and middle-filled: 0 differing nodes against HEAD, whole page. In the late case only the SVG label, end text and the harness's own results node differ | none |
| 4a | suites | test file, tool, rig | the three commands in the brief | 34 of 34 OK, none skipped; selftest ok; rig 906 of 906 | none |
| 4b | earlier tests intact | git diff of the test file | `git diff ... \| grep '^-'` | One removed line, the module docstring; all else added | none |
| 4c | D1 | complete frames, NEW against 53a8f6fa0a | C | Only summary.csv differs; removing the empty `source_note` makes it equal | none |
| 5 | scope and messages | git diff HEAD | read | Tool, chart end/label, tests, report only. The three reworded refusals are true in every case run | none |
