1 ❌ · 6 ⚠️ · 10 ✓. Verdict: YES, the code may be called fixed to H1 to H8 as amended (no row can be newly hidden); the one ❌ is the builder's REPORT file, which describes an earlier version of the rule and must be corrected before commit.

Read 2026-12-23 20:18-20:20 ET, working tree over HEAD. Baseline = the REAL HEAD module (`git show HEAD:PROME/tools/spawn_list.py`), not the test's copy. Scripts: ce.py, ce2.py, runold.py in this scratchpad. T = PROME/tools/tests.

| # | Claim | Artifact | Command | Observed | Smallest change |
|---|---|---|---|---|---|
| ❌1 | The report describes the shipped rule | T/REPORT_spawn_list_covered_history_2026-12-23.md, "The rule", header, "Limits" (mtime 20:16:50; tool edited 20:18:00) | cat; grep -c "def test_"; ce.py | Report gives regex `\b(?:was\|prior\|history\|superseded)\s*:`, "17 tests", and says `Earlier:`, `prior state:`, `PRIOR STATUS:` are NOT recognised. The code recognises all three; the file has 18 tests | Update regex, count and Limits row 1 (incl. the row 76 "exposed" sentence) |
| ⚠️1 | Declared unread markers are the whole limit | spawn_list.py comment above _COV_HIST; acceptance H6 "NOT read" | ce.py c1-c9, ce2.py counts | Comment lists 3 forms. Also unread and in the ledger before ": PENDING": `prior registration:` 4, `historical record:` 4, `prior text:` 2; also `was (12/1):`, `**was**:`, `superseded 12/1:`, `previously:`. An old annotation behind only these still HIDES the row. No row affected today or on 11/17 (only L140, L198 suppressed). H6 does say unfamiliar markers are not recognised | Say "for example" in the comment |
| ⚠️2 | "the cost is a look, never a missed due row" | acceptance, "What this gives up" | as above | True for the give-up it describes (annotation after a marker); not true of the rule as a whole, because of ⚠️1 | Add "except behind an unread marker (H6)" |
| ⚠️3 | H3 "the current one decides" | coverage(), first form-valid annotation wins | ce.py d5, d6 | Holds when the current annotation comes FIRST. If appended after history: hist COVERED then current COVERED = HISTORY, shown; hist SELF-SLATE then current COVERED = SELF-SLATE, shown (same as HEAD). Declared, and fails toward showing | None |
| ⚠️4 | A marker word in front prose makes a current annotation history | b2 "it was: 16:24 · COVERED:", b5 "price history: see file · COVERED:" | ce.py | Both shown, HISTORY. Declared in H6 | None |
| ⚠️5 | Marker counts in amended H6 | prior 1,072 · was 409 · prior state 95 · earlier state 13 · dated state 13 | ce2.py + whole-file regex, case-insensitive, optional punctuation | I get 1,058 · 397 · 93 · 12 · 12. Match: earlier 186, prior cell 23, it stood 33, before that 9. Counting method not stated; no effect on the rule. Also the section is stamped 20:15 but holds text written after the 20:16:50 report | State the pattern or say "about"; stamp the later addition |
| ⚠️6 | The printed summary explains suppression | spawn_list.py render, "no self-slate, no negation, no lapsed promise date" | runold.py old vs new | Unchanged as H7 requires, but now omits the history rule | None now |
| ✓1 | H5: no row can be newly hidden | coverage() | code path + 300,000 random cells + every ledger row | New branch only returns False, just before the unchanged final `return True`. Fuzz: 0 newly hidden; 8,760 changes, all COVERED to HISTORY with the same clause | - |
| ✓2 | old_coverage is faithful | T/test_spawn_list_covered_history.py | same fuzz + both ledgers against real HEAD | 0 mismatches. It shares the live _COV_* patterns and _promise_dates, which this edit leaves unchanged, so it is not agreeing with itself today; a later edit to those would move both sides | - |
| ✓3 | H5 footprints | --footprint, both ledgers | as instructed | Today 274 rows, 3 to 2, only L143. 11/17: 240 rows, 8 to 2: L143, 185, 490, 554, 784, 811. All UN-HIDDEN. 11/17 file is byte-identical to 98432ea2b2 | - |
| ✓4 | H1 | full L554 and L143 cells | --footprint; as-of run | Both HISTORY; L554 now a printed row on the 11/17 run | - |
| ✓5 | H2 | L140, L198; b1, b3, e7, d2-d4 | ce.py | Both stay suppressed; current-first outcomes unchanged | - |
| ✓6 | H4 | six test files; --selftest | as instructed | 118 OK (100 + 18); 11/11. Existing-test diff is exactly 432 and 522 moved to visible, HISTORY, plus a comment | - |
| ✓7 | H7 | whole tool | AST compare; old vs new output in 7 modes | Only coverage, _in_history, _COV_HIST differ. Outputs differ only by the un-hidden rows, their counts and L143's spawn_suppressed value; no shape change | - |
| ✓8 | H8 | b3, b4, e1, e2, e4 | ce.py; footprint | Notes annotations read as before; 0 rows suppressed through notes on both vintages | - |
| ✓9 | Amendment: 432 and 522 sit after a Prior: marker, no current-reason row lost | 10/30 fixture; six un-hidden rows' contexts | fixture script; ce2.py | Confirmed; each un-hidden annotation follows was/prior/prior state | - |
| ✓10 | Adding earlier/state/cell/status changed no ledger row | fixture, 11/17, today | four-form vs shipped regex | No differences. The FIRST-pass code was not available, so its "identical outcome" claim is NOT CHECKED | - |

## Counterexamples (old = HEAD, new = working tree; C = "COVERED: BOND holds the standing carrier")
| Case | Old | New |
|---|---|---|
| b1 marker inside the annotation's own clause | COVERED | COVERED |
| b2 "it was: 16:24 · C" | COVERED | HISTORY |
| b3 marker only in notes | COVERED | COVERED |
| b4 marker and annotation both in notes | COVERED | COVERED |
| b5 "price history: see file · C" | COVERED | HISTORY |
| c1-c9 previously: / was (12/1): / **was**: / Prior dated state: / superseded 12/1: / was — / _was: / full-width colon / prior states: | COVERED | COVERED (still hidden, unread forms) |
| d1 current SELF, then current C | SELF-SLATE | SELF-SLATE |
| d2 current NOT C, history C | NEGATED | NEGATED |
| d3 current C, history LAPSED | COVERED | COVERED |
| d4 current C, history NOT C | COVERED | COVERED |
| d5 history C, then current C | COVERED | HISTORY |
| d6 history SELF, then current C | SELF-SLATE | SELF-SLATE |
| d7 history SELF in state, C in notes | SELF-SLATE | SELF-SLATE |
| d8 history C in state, C in notes | COVERED | HISTORY |
| d9 current lower-case "covered:", history C | COVERED | HISTORY |
| e1 empty state, C in notes; e2 one character | COVERED | COVERED |
| e3 both empty | none | none |
| e4 state "was:", C in notes | COVERED | COVERED |
| e5 "PENDING was: COVERED" + notes ": BOND holds" (split across cells) | COVERED | HISTORY |
| e6 same split, no marker | COVERED | COVERED |
