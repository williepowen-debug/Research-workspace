# Independent result read: levels_page.py line 566 (WQ-979), 2026-12-24
Read against tool sha256 e97cbaf6…, KREW ledger b95c8d8a…, QUBE ledger 2f2ca3da… (all unchanged after the read). Script: `reader_check.py`, beside this file; committed tool: `old_levels_page.py`.

## Verdict per condition
1. MET. Byte comparison with HEAD: 819 lines each, only line 566 differs, +22 bytes.
2. MET. Old and new `build_calls(2026-12-24)` equal on the real ledgers, with and without the real ex-dividend notes: 9 calls, 0 empty `registered`.
3. MET. Both real ledgers moved to the form return every field identical to the unmoved files.
4. MET. Both columns: `Date_Made` wins (2026-12-02); empty `Date_Made` falls back to `Date` (2026-12-01).
5. MET. Neither column: `registered` '' and the build goes on.
6. MET. `--selftest` exit 0, all ok; missing-day tests 34 passed, 133 subtests passed.

## Findings
No ❌.
- ⚠️ F1. `registered` goes into calls.csv but `PROME/state/levels_page/index.html` never displays it (table fields: id, ticker, call, mark, resolve_by, status). An empty cell would be a data-file defect, not a visible one. Read of the local page source, not a render.
- ⚠️ F2 (predates the line). The page tests `status === 'OPEN'` exactly (index.html 617, 662). `OPEN (was ACTIVE)` passes through the tool unchanged, so the call would leave its chart and lose the "Kept for grading" note, silently. All open KREW/QUBE rows are plain `OPEN` today and the mover keeps them so; but both ledgers' own comment lines allow "nuance in parentheticals".
- ⚠️ F3 (predates the line). A cell that starts with an unclosed `"` swallows what follows: `Resolution_Criteria` = `"unclosed criteria` on row 2 of 3 returned 2 rows, row 2 with status ''. The old tool loses a row the same way from Notes. No cell in either ledger starts with a quote today; the new free-text column sits before Status, so it adds a place for it.
- ⚠️ F4 (predates the line). The level is read from Prediction only. Prediction "KRE falls through its low" with "close AT OR BELOW $60.00" in Resolution_Criteria returned level '', so no chart mark. The mover does not move text; a future row written that way would do it.
- ⚠️ F5. Whitespace-only `Date_Made` ('   ') beside `Date` 2026-12-01 returned '   ', no fallback. The contract says "when that cell has text", so the line is slightly looser than its contract. Neither ledger has such a cell.
- ⚠️ F6. Header `Date_Made ` (trailing space) or BOM + `Date_Made` returned registered ''. BOM at the start of the file returned zero calls, and the page would say "Nothing registered" (predates the line). The mover writes exact names, no BOM.

## Counterexamples run
- CE1 real rows through DAEDALUS's own mover (`prediction_move.py` convert, in memory): IDENTICAL, every field, 9 calls; calls.csv byte-identical. Old tool on the same: every `registered` ''.
- CE1b my own re-heading: IDENTICAL. CE1d only KREW moved: IDENTICAL.
- CE2 six status words: each returned verbatim; HIT, MISS, NO-VERDICT, VOID, STUCK print as written and are not drawn. `OPEN (was ACTIVE)`: F2.
- CE3 F3; CE4 F4; CE5 F6; CE6 F5.
- CE7 short rows: 'K1' alone gave blank fields, no stop; 'K2' cut after Confidence gave registered 2026-12-24, status ''. Old-column short rows identical in old and new tool.
- CE8 11 cells under the 12 headers (criteria cell omitted): status '' with no error. The mover refuses rows of the wrong width; a hand-added row could do it.
- CE9 Resolve_By `MISSING` (the mover's filler) passes through as 'MISSING'; no KREW/QUBE row lacks a date.

## The "Not covered" section
- Moved real file: should have been covered; it could be tested before the move, because the mover exists. Now covered by CE1, clean.
- Status words: the six words are safe. The uncovered risk is a bracketed OPEN (F2).

## Safety
SAFE TO USE for the 12/24 build on unmoved ledgers: yes
SAFE for DAEDALUS to move KREW and QUBE on this line: yes, with the caveat that open rows keep a bare `OPEN` in Status. Separately, outside this tool: DAEDALUS's own plan says calls due 12/31 are graded before their file moves, and KRW-02, KRW-03 and QUB-03 are OPEN and due 12/31.

Not done: main build, page render, any network. Other scripts that read these ledgers were only pattern-searched; no reader of the `Date` column of these two ledgers was found, which is not proof of none.
