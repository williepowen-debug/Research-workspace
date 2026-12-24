❌ 0 · ⚠️ 5 · ✓ 13. Verdict: yes, this may be called done to F1 to F8, with scoring unchanged; the five ⚠️ are limits to declare or one-line wording fixes.

Read Wed 2026-12-23, 20:27 to 20:30 ET. T = PROME/tools/forecast_report.py. Scripts and outputs: /tmp/claude-1000/s/807383083811/scratchpad/reader-f/ (chk.py, fix.py, l/).

| # | Claim | Artifact | Command | Observed | Smallest change |
|---|---|---|---|---|---|
| ⚠️1 | The new scorekeeper sentence agrees with the rest of the page | PROME/.claude/agents/scorekeeper.md step 3, last sentence | read against step 2 and Limits | "never filter, sort, total or summarise a listing by desk" is stricter than the page elsewhere. Step 2 asks for "Decided calls with no usable probability, by desk"; Limits allows by desk "which calls lack a probability", and carries Will's 973 B exception. A literal reader could refuse permitted work. It weakens no limit | add "except where that limit allows it" |
| ⚠️2 | No per-desk accuracy by any route | T render_list, columns desk + class | awk on the undated rows of `--list decided` | The tool computes none. But F5 requires desk and class side by side, so an outside grep can tally one desk. F6's own order also puts the 32 undated decided rows in desk blocks (BROCK 10, HENRY 5, LABOR 2, MIDAS 1, OTTO 6, VIOLET 8). Only the scorekeeper page's wording prevents that use | declare as residue |
| ⚠️3 | A listing can be piped to `head`, which the scorekeeper page allows | T main(), print of render_list | `--list decided \| head -3` with pipefail | correct lines, then a BrokenPipeError traceback, rc 1. The page says stop if the report fails | catch BrokenPipeError, or declare |
| ⚠️4 | Class can be understood from the row | T LIST_COLS | code read; builder's Limits table | class may come from the outcome cell (55 decided rows) or an owner convention (22 scored rows); no column says which. Those two counts also have no listing name (outside F1). The builder declares the class limit | none needed; keep the disclosure |
| ⚠️5 | Builder's report: the status map runs `git rev-parse` once | REPORT_forecast_report_list_2026-12-23.md, Limits | live `--list decided` with a logging git wrapper on PATH | three `rev-parse --show-toplevel` calls in one run; no other git command | correct "once" |
| ✓1 | F4, --no-history unchanged | T vs `git show HEAD:` copy | own old and new runs back to back, `cmp` | identical, 6410 bytes | none |
| ✓2 | F4, full run unchanged | same | old and new run concurrently, `cmp` | identical, 9700 bytes; stderr identical | none |
| ✓3 | render() predicates unchanged | T render() | fix.py: 120 synthetic rows, 8 classes x 15 probabilities (None, 0, 1e-9, just under and exactly .3 .5 .7 .9, 1, 1.005), dates half missing | old and new output equal | none |
| ✓4 | Row reading unchanged | T read_all, norm_rows | fix.py, live ledgers, old vs new | rows and defects equal; header and rows equal for every ledger on disk | none |
| ✓5 | Counterexample: bands vs scored | live listings | chk.py | 39+71+154+91+11 = 366, 366 unique, same set as scored; live edge values .3 (14), .5 (24), .7 (29), .9 (6) in the right bands | none |
| ✓6 | Counterexample: scored + no-probability vs decided | live listings | chk.py | 366 + 82 = 448, disjoint, same set | none |
| ✓7 | Counterexample: six statuses + decided vs Rows read | live listings | chk.py | 714 = 714, all unique; no row unreachable | none |
| ✓8 | F1, F2: names and counts | `--list help`, all 14 names | run each; compare with report text | 14 names; every count matches the report; `hit` gives rc 2 and prints the names | none |
| ✓9 | F6: order, no desk option | live listings | chk.py; `--desk BOND` | all 14 sorted by date, desk, ID, undated last; `--desk` rc 2; no rate or subtotal printed | none |
| ✓10 | F5: file and line | live listings | chk.py on every row; 12 also viewed by eye | all 714 rows, 47 files (10 archive): ID and status cell found at the stated line; 0 bad | none |
| ✓11 | F7: writes nothing, refuses combinations | T main() | git status incl. ignored before and after; find -newer; --write, --sample, --sample-out, empty --write= | no file changed; each combination rc 2, no output file; no git record read | none |
| ✓12 | F8: breaks inside a cell | T render_list | synthetic rows with tab and newline in the prediction; field count on live rows | row count unchanged; 10 fields on every live row | none |
| ✓13 | Tests; selftest unedited; norm_rows() leak fix neutral; page copies identical | T, test file, both scorekeeper.md | --selftest; unittest; md5 of selftest(); cmp | PASS 73; 11 tests OK; selftest text identical; same open arguments and same rows, handle now closed; copies identical | none |
