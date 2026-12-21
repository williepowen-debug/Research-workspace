**1 ❌ · 4 ⚠️ — verdict: the repair does its main job (on today's 12/21 data check E now passes for the right reason, no other check changes, both page mutants are caught). But acceptance condition 2 ("the check never passes without a filled gap in the tile") can be broken by one status string. Fixing it takes a one-line change to the check's test.**

Reader: independent reader of the rig repair, 2026-12-21. I worked read-only on the repository. Scratch: `/tmp/claude-1000/s/260093043014/scratchpad/reader_rig/`. One write fell outside scratch: Windows Chrome cannot open `/tmp`, so the rig's work folder was `/mnt/c/Users/willi/AppData/Local/Temp/reader_rig_lvtest` (a Chrome temp folder, not the repository). I checked that the working copy of the rig is byte-identical to `lp/rig_fix.diff` (`diff <(git diff -- …rig.py) rig_fix.diff`: no output). Every run used a wrapper (`reader_rig/run.py`) that logs PASS/FAIL for every check, so I could compare results check by check (`*.log`).

## The five conditions

| # | Condition | Verdict | Command | Observed |
|---|---|---|---|---|
| 1 | A filled gap is nearest below, whatever real levels lie between | **MET** (VERIFIED) for every layout I tried | `run.py rig_new.py … --data PROME/state/levels_page`, plus the `between` and `widezone` cases below | Today: 906 of 906 passed, exit 0. The nearest-below tile shows `651.34 to 653.39 … gap · CM-QUB-010 State: Filled (2026-12-09)`. The unedited rig gives 905 of 906 (the tile shows CM-QUB-012). |
| 2 | With no filled gap below the close, the check FAILS | **NOT MET in one case** (VERIFIED), see ❌1 | `data_only017first` (VERIFIED fail, as intended); `data_partly` (passes) | When CM-QUB-017 is the only filled gap: FAIL, the tile shows CM-QUB-012 "Met…". When no gap is filled but the first row below reads "Partly Filled (2026-12-19)": **PASS** |
| 3 | A page mutant that drops a filled gap from the tile fails | **MET** (VERIFIED) on two mutants of my own | `mut_skipgap.html` (the tile skips every row of kind gap); `mut_open.html` (a filled gap is labelled "open gap") | skipgap: E nearest-below FAIL (tile shows CM-QUB-011). open: both E checks FAIL ("State: open gap") |
| 4 | No other check changes; index.html not edited | **MET** (VERIFIED) | `diff <(cut -f1,2 old_today.log) <(cut -f1,2 new_today.log)`; the same for 12/18; `cmp` of HEAD's index.html against the working file | Today: the only difference is line 895, E nearest-below FAIL→PASS. 12/18: the two result lists are identical. index.html is identical to HEAD. |
| 5 | The rig "still passes" on the 12/18 data as committed | **NOT MET as worded, and not caused by the edit** (VERIFIED), see ⚠️3 | `git show HEAD:PROME/state/levels_page/<f>.csv` into `reader_rig/d1218`; old and new rig | Both rigs: 907 of 912, exit 1. The same five "A …" checks fail in both (tile and summary mismatch, "+0.0%"). All three E checks pass in both. |

## Findings (claim → artifact → command → observed → proposed change)

**❌1 — Check E can pass when no filled gap is in the tile (breaks condition 2's "never").** VERIFIED
- Claim: the fixture finds a filled gap with an anchored regex, `/^Filled \(/.test(r.status)`, but the check accepts any tile text containing `"Filled ("` anywhere. When no row qualifies, the fixture removes nothing. If the first row below then carries a status with "Filled (" in the middle, the check passes even though the tile holds no filled gap.
- Artifact: `PROME/tools/tests/levels_page_rig.py` line 323 (the check; outside the diff, but condition 2 is about the check) and line 58 (the fixture regex).
- Command: `python3 reader_rig/mk.py reader_rig/data_partly partly`. This marks CM-QUB-010 and CM-QUB-009 "Tested: held" and CM-QUB-012 "Partly Filled (2026-12-19)". Then `run.py rig_new.py ce_partly.log --data data_partly …`.
- Observed: `PASS E: a filled gap that is nearest below…`, with tile `676.67 … 50-day average · CM-QUB-012 State: Partly Filled (2026-12-19)`.
- Severity: low in practice. All 25 historical filled-gap rows across the last 20 commits of levels_qqq.csv read exactly `gap | Filled (YYYY-MM-DD)` (`git show <h>:…levels_qqq.csv`, grep for "fill"). So this input has never occurred. It is still a counterexample to the condition as written.
- Proposed change: make the check test what the fixture tests, on the tile's state line: `re.search(r"State: Filled \(", tiles[3])`. Optionally also require `" · gap · "` (see ⚠️1). Or weaken condition 2's "never" to "for statuses in the builder's vocabulary".

**⚠️1 — Neither the fixture nor the check requires the selected row to be a gap.** VERIFIED
- Artifact: rig lines 58 and 323.
- Command: `mk.py data_nonGap nonGap`. Here CM-QUB-011, a 20-day average, is the only "Filled (" row besides CM-QUB-017. Then `run.py … ce_nonGap.log`.
- Observed: 906 of 906 passed. The tile shows `651.82 … 20-day average · CM-QUB-011 State: Filled (2026-12-19)`, accepted as "a filled gap".
- Note: this vocabulary has never been seen (all historical "Filled" rows are of kind gap).
- Proposed change: add `r.kind === 'gap'` to the fixture's search, and the gap marker to the check, if the check's name is meant literally.

**⚠️2 — The added comment is true in file order, not in distance.** VERIFIED
- Claim: the comment says "every level between the close and the nearest filled gap below it is removed". The code removes the rows that come before the gap in file order. The builder sorts that order by midpoint (`levels_page.py:321`, `-float(sort)`, where sort = (lo+hi)/2). A wide zone whose midpoint is below the gap's, but whose top is nearer the close, is not removed. CM-QUB-017 is also kept, moved inside rather than removed, when it comes first.
- Artifact: rig line 57, the comment.
- Command: `mk.py data_widezone widezone`. This adds CM-QUB-098, 630.00 to 674.00, dist -0.6%, after CM-QUB-010. Then `run.py … ce_widezone.log`.
- Observed: 906 of 906 passed. The tile shows CM-QUB-010 at -3.6% while a level at -0.6% stays in the data.
- The check is still sound, because the page also picks by file order (index.html around line 862, `.slice(0, 1)`). So this is about the comment's accuracy, not a check failure.
- The rest of the comment, "with no such gap nothing is removed and check E fails", holds for in-vocabulary data (only017first: FAIL), but not for ❌1's input.
- Proposed change: reword the comment to "every 'below price' row before the first filled gap in file order (other than CM-QUB-017, which is moved inside) is removed …".

**⚠️3 — Condition 5 cannot be met as worded.** VERIFIED
- Claim: the rig never fully passed on the committed 12/18 data. The unedited rig fails the same five A checks there. What the edit preserves is "identical results on 12/18, E passes", not "still passes".
- Artifact: `ACCEPTANCE_levels_page_rig_filled_fixture_2026-12-21.md`, condition 5.
- Command: the old and new rig on `reader_rig/d1218` with HEAD's index.html.
- Observed: both 907 of 912. Identical PASS/FAIL lists. The FAILs are A qqq/kre next_above and next_below against the summary, and "A qqq: no distance printed as zero".
- Proposed change: reword condition 5 to "the rig's results on the 12/18 data are unchanged by the edit, and check E passes there".

**⚠️4 — The acceptance file's own record is stale.** VERIFIED
- Claim: its Status says "Nothing edited yet", and the Ordinary row in the neighbours table still says "to run", although the edit exists and the author ran d1218.
- Artifact: the acceptance file, § Status and § Neighbours considered.
- Command: `cat` of the file.
- Observed: as quoted.
- Proposed change: update both lines when this read is recorded.

## Other cases tried that found no defect (VERIFIED)
- `between`: an above-price row (CM-QUB-013) and an extra inside row sit between CM-QUB-004 and CM-QUB-010 in file order. Result: E passes and the tile shows CM-QUB-010. The fixture only considers rows that are 'below price'.
- `firstfilled`: CM-QUB-010 is already first below (k = 0, nothing removed). Result: E passes. The only failure is my unedited summary.csv (A next_below).
- `only017first`: CM-QUB-017 is the only filled gap and sits first below. Result: E fails, as condition 2 requires.
- Both mutants: caught (condition 3).
- I checked for duplicate ids, which could make the remove-by-id step take the wrong rows: there are none in levels_qqq.csv or levels_kre.csv.
- The extra A failures in my data cases come from editing levels_qqq.csv without rebuilding summary.csv. They are expected and unrelated to the diff.
