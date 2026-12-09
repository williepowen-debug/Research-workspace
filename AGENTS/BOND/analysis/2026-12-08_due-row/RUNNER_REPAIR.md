# FROZEN 2026-12-09 — dated record, not maintained; STATUS is canonical · Closeout-runner repair, DOCKET line 1321: acceptance conditions (written BEFORE editing)

**Written:** 2026-12-08 13:07 EST (`date`), BOND, 12/08 due-row session. File under repair: `monitors/closeout_run.py` (last code commit 8fb485afb7, 11/29). Source of the defects: CATO `AGENTS/CATO/runs/2026-12-05_prome-verification-brief/README.md` section 3 and its `reproduce.py`.

**Choice made: option (i).** Make and unit-test the two code fixes today; leave only the clean closeout run (C12 RAN end to end, then `--verify` FREEZE MATCH) for a quiet tree. Why, by my own written condition: the row's condition ("a session with no other desk committing") exists because the C12 freeze/verify step reads the shared working tree and index; the two defects are in pure classifier functions that are testable in isolation (selftest fixtures, CATO's AST probes, the real producer's print function in a subprocess), so their repair does not depend on tree quietness. The full-run acceptance stays open.

## Producer format (read at the source, 12/08)

`scripts/consumer_check.py` `report()` prints, after the header "🔴 STALE ON A LIVE SURFACE ... (N)", N pairs of lines with `print()`: a hit line (8 spaces, path:line, 2 spaces, [needles]) and a text line (11 spaces, the source line stripped, cut to 140 characters). Source lines come from `path.read_text()` (universal newlines, so CR and CRLF are already line breaks there) split on "\n". So the record delimiter in the producer's output is "\n" only; a text line can still contain FF, VT, FS/GS/RS, NEL, LS, PS. The runner captures with `subprocess.run(text=True)`, which converts CR and CRLF to "\n" but leaves those other characters alone.

## Acceptance conditions

| # | Condition (in the defect's terms) |
|---|---|
| A1 | The self-scan parser breaks records on "\n" only. FF U+000C, VT U+000B, FS/GS/RS U+001C to U+001E, NEL U+0085, LS U+2028 and PS U+2029 inside a text line stay inside it. CATO's four embedded-separator cases return FINDINGS. |
| A2 | *(Narrowed 2026-12-09, ledger row 12: "exact" held only for names without `:<digits>  [`; a file named `CLOSEOUT_LOG.tsv:13  [x].md` parsed as the log and was exempted (E3), closed in v6.)* The runner-record exemption is exact path equality for `AGENTS/BOND/registry/CLOSEOUT_LOG.tsv` and a directory prefix ending in "/" for `AGENTS/BOND/registry/closeout_runs/`. Not exempted: `CLOSEOUT_LOG.tsv_notes.md`, `CLOSEOUT_LOG.tsv.bak`, another desk's `registry/closeout_runs/` or `CLOSEOUT_LOG.tsv`, a path with a ".." segment. CATO's sibling case returns FINDINGS. |
| A3 | Behaviour kept: hits only in runner records give RAN; any live hit gives FINDINGS; a header count that does not match the parsed hit lines, or no parsable block, gives FINDINGS (fail closed); rc 0 gives RAN; a crash gives FAILED; every existing selftest fixture still passes. |
| A4 | Added fail-closed guard: a hit-shaped line immediately after a block's declared N pairs means the count and the positions disagree; the parse is marked incomplete, so FINDINGS. **Corrected 2026-12-09 (independent read, `PROME/reports/2026-12-08_runner-v5-independent-read/LEDGER.md` rows 6 and 10):** this row first gave "a CR that capture turned into a line break, letting a quoted hit line take a real hit's slot" as its example; the v5 guard does NOT catch that case (P1), nor LF/CR inside path names (E4/E5). It catches only an even number of inserted lines whose next line is hit-shaped. Those cases are closed in v6 (`analysis/2026-12-09_runner-packet/RUNNER_V6.md`). |
| A5 | Checked beside the real producer: the producer's own `report()` function, run in a subprocess and captured exactly as the runner captures it, with text lines carrying each separator, gives FINDINGS where a live hit follows. |
| A6 | `context_lines()` (display only) uses the same "\n" delimiter, so the printed context matches what was parsed. |

## Neighbours considered (PROME/CLAUDE.md § Repair-completion discipline)

- **Ordinary:** runner-record-only block and live-hit block (A3).
- **Overlap:** one block holding both a runner record and a live hit; a text line that quotes a hit line (the 11/29 counterexample, kept).
- **Wrong owner:** another desk's closeout_runs/ and CLOSEOUT_LOG.tsv paths; a BOND path that only starts with the log's name (A2).
- **Missing information:** header count larger than hit lines; output cut mid-block; no header (A3).
- **Concurrent activity:** N/A to these pure classifiers. Concurrency lives in the freeze digest (unchanged since v4) and is exactly what the deferred clean closeout run on a quiet tree tests.

## Separate case, not repaired today: false alarms on dated records

On 12/07 run 2 the self scan for 17/35 -> 18/35 flagged 14 live-surface hits; most are dated records that truly said 17 of 35 at their date (`analysis/2026-10-07_catchup/`, `analysis/2026-10-08_ninth-wake/`, `analysis/2026-10-14_post-CPI/before_*`, `reports/2026-10-20_startup-recovery.md`, `thesis/CHANGELOG.md`, KB rows 384 and 404), beside true live surfaces (NEXUS_BRIEF, SCRATCH, RECEIPT) that a closeout rewrites anyway. CATO's instruction stands: no rewriting of historical facts and no broad directory exemption. The cause is a fit question, not a parser bug: a composite score that moves 17 -> 18 -> 17 is not the kind of superseded figure (a threshold, a band) whose old value should disappear from every file. Disposition options for PROME (none taken today): (a) declare only thresholds, bands and splits with --superseded, and record score moves through the VX/KB rows they already have; (b) the producer's existing file-level dead-banner mechanism on dated evidence folders, one banner per folder, which adds a label and rewrites nothing. STILL UNRESOLVED.

## Result (written 2026-12-08 13:09 EST by `date`)

| Check | Result | Evidence |
|---|---|---|
| Runner selftest | 69 of 69 pass (the 41 earlier fixtures unchanged + 19 new classifier fixtures + 9 real-producer fixtures) | `selftest_v5.txt` |
| CATO `reproduce.py` after the edit | all five known wrong RAN results now FINDINGS (U+000C, U+0085, U+2028, U+001C, the CLOSEOUT_LOG.tsv_notes.md sibling); both controls unchanged (runner record RAN, live hit FINDINGS) | `cato_reproduce_after.json` (records HEAD and the edited file's sha256) |
| New checks run against the OLD code (HEAD before this commit) | 20 of 21 fail, as they should; the one that passes is the runner-records-only control. **Corrected 2026-12-09 (ledger row 3): 28 new checks, of which 21 fail on the old code; this row listed only 21 of them.** | `falsify_old_code.txt` |
| Real producer format (A5) | `scripts/consumer_check.py` `report()` run in a subprocess, captured with text=True as the runner does, eight separators: FINDINGS each; records-only with FF inside: RAN | selftest, `_producer_format_test` |
| Other monitor tests | `monitors/test_monitor_repairs.py` 28 tests OK | run 12/08 13:09 ET |

**Residue declared (not fixed today):**
- A CR inside a text line could, after capture, put a quoted hit line into a hit slot. Unreachable from the real producer (it reads sources with universal newlines, so CR is a line break before the text line is built), so N/A by the producer's construction. Catching it in the parser would mean checking that every text slot has the producer's 11-space layout, which would flip the 11/29 fixture adjudicated as RAN; that is a behaviour change for a reviewer, not a quiet edit. The A4 guard covers the case where more hit lines follow a block than its header stated. *(Corrected 2026-12-09: it covers only an even shift followed by a hit-shaped line; the CR case above is NOT covered by A4. v6 closes it.)*
- `sh()` still appends stderr after stdout; a warning printed on stderr cannot sit inside a block because the streams are concatenated, not interleaved.

## Four states (PROME/CLAUDE.md § Repair-completion discipline)

| State | Covers |
|---|---|
| IMPLEMENTED | both code fixes (A1, A2), the A4 guard, A6 display delimiter, fixtures, header note v5 |
| TESTED | by BOND (author's own tests and CATO's preserved script): the rows above |
| INDEPENDENTLY VERIFIED | NO. BOND cannot verify its own fix; PROME arranges that read (a reader who writes its own counterexample) |
| STILL UNRESOLVED | (1) a clean closeout run end to end with `--verify` FREEZE MATCH, owed at a quiet tree (DOCKET line 1321's condition); (2) the dated-records false alarms (section above), a disposition for PROME; (3) the CR residue above |
