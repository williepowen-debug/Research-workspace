COUNTS: 0 ❌ · 8 ⚠️ · 16 ✓. VERDICT: yes, this may be called fixed to the owner's seven conditions and D1 to D12, with the eight limits below declared; the first one matters most.

Read 2026-12-23 20:42 to 20:46 ET. Harness: /tmp/claude-1000/s/807383083811/scratchpad/reader-l/cx.py (cases a to g), cx2.py (adjusted values, extras), mut.py (faults). Frames: last 502 closes of copies of the real desk files, made-up Adj Close, stub `yfinance`, clock fixed at 2026-12-23 17:05, real ledgers copied to scratch. No vendor contact by this reader. cx.py stopped at its section 2 on an error of the reader's own (a peer name missing from a lookup); that section was rerun in cx2.py.
CMD = `.venv/bin/python -I <scratch>/reader-l/<script>`

## ⚠️ WEAK
| # | Claim | Artifact | Command | Observed | Smallest change |
|---|---|---|---|---|---|
| W1 | The original wrong number can still be built, silently, when a date is unpriced in both sources | levels_page.py:138; desk file ends 12/21, pull row 12/22 present with blank Close, 12/23 good | cx2.py "extra" | exit 0, KRE +0.51% (true +0.66%), averages differ, `source_note` empty, 12/22 never printed. Outside scope by condition 7 and plan P1 (a blank row counts as not held), and the report's Limits declares it. But here the pull does carry the date | Declare in the completion note; printing dropped blank dates is one line if Will wants it |
| W2 | A desk close of 0 is accepted as a price | levels_page.py:115, 171 | cx.py e / cx2.py extra | Desk 0 mid-window and pull lacks it: exit 0, 0.00 enters the averages, note says "close 0.00". On 12/22: ZeroDivisionError, nothing written. More generally a filled close is unverified by construction | Declare; the hand check against desk closes (V6) covers it |
| W3 | A stale desk file passes for longer than the plan's "a few sessions" | levels_page.py:147, 166 | cx.py e | Stale by 4, 7, 9, 10 sessions: builds; refused at 11. The unchecked dates are printed, not on the page | Declare "up to about 10 sessions" |
| W4 | Dates older than the 495-date window but still in the output are unchecked | levels_page.py:147, 202 | cx2.py "older than window" (positions -497, -499 dropped) | exit 0, no message; 19 rows differ from the complete build, which include old 200 day averages (about $0.01, Oct 2025) and the absent dates' row shift. One-day change and current levels unaffected. As ruled (condition 1, D7) | Declare |
| W5 | A pull whose Close holds text is not refused cleanly | levels_page.py:149 | cx.py d "text close" | Uncaught TypeError, non-zero exit, nothing written, but no message naming the fund (P1) | Declare; not a shape the vendor is known to send |
| W6 | Final date filled: relative line stops one session early | index.html:804-815 | read of code | CONFIRMED. `relv` drops blanks, `lastR` is the previous session. Sighted reader: line and dot end one session left of the price dot, end number carries no date and is the prior session's; only `source_note` under the status line says that date has no value. Screen-reader text says "at the last close", wrong by one session | Declare (chart is outside the repair) |
| W7 | A blank in the middle is bridged | index.html:814 | read of code | Path is drawn over `relv`, so one unbroken stroke; pointer omits the relative value there. No invented number, but the line itself shows no gap | Declare |
| W8 | The report omits how its trial ran at 20:37 ET | REPORT "The real trial"; levels_page.py:82-89 | read of code; grep "evening" in the report: no hit | A normal build at or after 20:00 ET is refused without `--allow-evening`, so the trial must have used it or bypassed the guard (INFERRED). The report does not say so | One sentence in the report |

## ✓ HOLDS
| # | Claim | Artifact | Command | Observed |
|---|---|---|---|---|
| 1 | D1/V5 byte-identical except empty `source_note` | HEAD copy vs working tool | cx.py D1 | Six files identical; summary.csv: one added column, rest equal; the old run did not fall back. TRUE. HEAD's tool equals the test's base 53a8f6fa0a |
| 2 | D2 three filled | :169-171, 200 | cx.py b, 4 patterns x 2 funds, incl. last three and window's first two | One-day change, all closes, 20/50/200 averages and levels equal the complete build |
| 3 | D3/D8 four missing, last included | :154 | cx.py a, each fund | Refused, all four listed, nothing written for either |
| 4 | D4 tolerance and window edge | :149-150 | cx.py c | 0.011 and 0.0101 refuse at window first date, second date, and 12/22; 0.01 passes both signs; one date outside the window not compared |
| 5 | D5 unusable pull | :125-138 | cx.py d, g | Raise, None, empty, 250 rows, 251 rows, no Adj Close, duplicate date, duplicate last date with a later time stamp: all refuse. Blank last Close: filled, change correct. Reversed order: correct |
| 6 | D5 / neighbours, desk file | :106-122, 158-161 | cx.py e | Blank and pull lacks: refuse. Blank and pull holds: builds. Two closes, one close plus one blank, 494 dates, binary file: refuse. 495 dates, reversed file, trailing blank line, future blank row: build correctly |
| 7 | D7 window | :147 | cx.py c, e | As above |
| 8 | D8/V2 folder unchanged | :763-770, 808 | cx.py f and every refusal | Same hashes and write times; absent folder not created. QQQ fillable with KRE in conflict: nothing written. Cap and conflict together: both reported |
| 9 | (g) No wholesale substitute in a normal build | :188-191 | cx.py g, code read | None found. The desk file is read only as reference and for at most three closes; the full-file path is under `if offline` alone |
| 10 | D6/V4 adjusted values | :170-171, 211-213 | cx2.py "2 mix" | Adj NaN on the filled date even though the pull held an Adj there; every other Adj equals the pull's; rel blank on it and on dates the peer lacks. No fillna or forward fill in the tool; peer side uses Adj Close only |
| 11 | D9/V3 desk files | :111 | grep of opens; byte check in every run | One read_csv per fund, read only; the only write-mode open is :742, under OUT. Bytes unchanged every run |
| 12 | D10 offline | :178-187 | cx2.py offline | Vendor never called, running files read, both notes say built offline and unchecked |
| 13 | D11 note shown as text | index.html:135, 203, 371-381, 864; style :73 | read; author's Chrome test ran, not skipped | `textContent`, never HTML; empty is collapsed by `:empty` |
| 14 | D12 | selftest, rig | the three commands named in the brief | 21 tests OK; selftest exit 0; rig 906 of 906. Selftest function identical to HEAD; rig not in the diff |
| 15 | The author's tests bite | test file | mut.py, nine faults of the reader's choosing | All nine caught (cap both ways, tolerance, window both ways, Adj from Close, Adj carried forward, duplicate check off, cut off) |
| 16 | The builder's report | REPORT | all of the above | Nothing untrue found; W8 is an omission. NOT CHECKED: its thirteen faults, and the trial's figures (no raw pull kept) |
