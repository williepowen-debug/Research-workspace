# Independent read: BOND closeout_run v5 (commit 7c59078169), self consumer-scan parser

**Reader:** independent verifier, 2026-12-08. Scope: the diff only (`self_hits_split`, `is_record`, `classify_self_consumer`, `context_lines`). Read-only against the repository: `git status --short` was identical before and after all runs. Scripts and outputs are in `/tmp/claude-1000/s/827300795612/scratchpad/runner_v5_read/`: `harness.py`, `harness_out.tsv`, `e2e.py`, `e2e_out.txt`, `falsify.py`, `selftest_mine.txt` and `cato_reproduce_mine.json`.

## Verdict

**The change does what it claims for the two defects CATO named.** Lines are now split on "\n" only, so all eight separators (VT, FF, FS, GS, RS, NEL, LS, PS) stay inside a quoted text line. The exemption no longer covers `CLOSEOUT_LOG.tsv_notes.md`, `.bak`, `closeout_runs_old/` or `..` paths. I re-ran the evidence myself: the selftest gives 69 of 69 and matches the saved file line for line, CATO's `reproduce.py` gives 7 of 7 as expected, and an end-to-end run through the real `consumer_check.py` gives FINDINGS.

**Three of my own counterexamples still produce a wrong RAN through the real producer**, meaning a clean result while a live BOND surface carries the stale value:

- **E3:** a sibling file literally named `CLOSEOUT_LOG.tsv:13  [x].md`.
- **E4 and E5:** a records path whose directory names contain line feeds (E4) or carriage returns (E5). This beats the new "fail closed" guard (A4).

Two more wrong RANs are pure-function only: a CR inside a text line (P1, P2) and a malformed block (P6). The real producer cannot emit those; I checked P1 and P2 end-to-end (E2).

**None of these is a regression.** Every one is also RAN on the old v4 code, so all are PRE-EXISTING. Two of them do show that claims in the change are narrower than written:

- **A2 ("exact path equality"):** the comparison is against a path cut short by a lazy regex match. A file named `CLOSEOUT_LOG.tsv:<digits>  [...` is therefore still exempted. That is the same class as defect 2.
- **A4 (the "fail closed" guard):** it catches only an even number of inserted lines whose next line is hit-shaped. It does not catch the CR example that RUNNER_REPAIR.md itself gives for A4 (P1).

**Reachability today is nil.** A scan of `AGENTS/BOND/` found 0 names containing CR, LF, the other separators, spaces or `:<digits>  [`, and 0 symlinks. All three producer-reachable cases need deliberately odd file names.

## Ledger

| # | Claim / probe | Artifact | Command or snippet | Observed | Verdict | Token |
|---|---|---|---|---|---|---|
| 1 | The selftest passes and matches the saved evidence | `closeout_run.py` `selftest()` | `PYTHONDONTWRITEBYTECODE=1 python3 -B AGENTS/BOND/monitors/closeout_run.py --selftest` from the repo root (it writes only to a `tempfile` dir, outside the repo) | rc 0. 69 ✅, 0 ❌, "ALL PASS". The ✅/❌ lines are identical to `selftest_v5.txt`. Repo tree unchanged. | HOLDS | VERIFIED |
| 2 | CATO's five wrong RANs become FINDINGS; the controls are unchanged | CATO `reproduce.py` (read-only: AST-extracts pure functions, reads files, `git rev-parse`) | `python3 -B AGENTS/CATO/runs/2026-12-05_prome-verification-brief/reproduce.py` | HEAD fc184668e9. closeout_run.py sha256 610d0240…2df2, the same as the working file. Runner record → RAN; live → FINDINGS; `_notes.md` sibling → FINDINGS; U+000C, U+0085, U+2028 and U+001C → FINDINGS. | HOLDS | VERIFIED |
| 3 | "The new checks fail on the old code" | `falsify_old_code.txt` | `falsify.py`: v5 file with v4's `self_hits_split` substituted; ran the 19 new fixtures plus the 9 producer checks | 28 checks: 21 FAIL and 7 pass on the old code. The author reports "20 of 21" and lists only 21 of the 28. One omitted check also fails on the old code ("FF in a record text, no live hit → RAN": v4 gives a false FINDINGS). The 7 passes are controls, plus `closeout_runs_old/` and another desk's paths, which v4 already handled. | HOLDS (the count is understated, not overstated) | VERIFIED |
| 4 | A1: separators inside a text line no longer shift the pairing, through the REAL producer | `self_hits_split` L169 `split("\n")`; `consumer_check.scan()`/`report()` | `e2e.py` E1: a temp workspace with an unmodified copy of `consumer_check.py` and `ledger_staleness.py`, run as the runner runs it (`--agent BOND --strict --self --old X --new Y`) and captured with the runner's own `sh()`. The record line holds FF, NEL, LS and a quoted hit line; a live VX.tsv hit follows. | v5 FINDINGS ("1 live; 1 record exempted"). v4 FINDINGS too in this layout. | HOLDS | VERIFIED |
| 5 | A CR or CRLF in a source file cannot put a hit-shaped line in a text slot (the author's residue says this cannot happen) | `consumer_check.scan()` `path.read_text()` → universal newlines; `txt = line.strip()` | `e2e.py` E2: the record file holds `q OLD\r        <hit-shaped>\r\nz OLD`, then a live hit | The producer splits on CR itself. The quoted hit-shaped line is printed with 11 spaces, so it never matches `_HIT_LINE`. v5 FINDINGS. | HOLDS (the residue claim is confirmed) | VERIFIED |
| 6 | P1/P2: CR (or CRLF) inside a text line, then a quoted hit line, then a live hit | `self_hits_split` with the A4 guard (L180-181) | `harness.py` P1/P2: the real `report()` output put through text=True CR→LF translation | **v5 RAN** (a wrong RAN; the live hit is lost); v4 RAN. A4 does not fire: one inserted line shifts the live hit into a text slot, and the line after the block is the live hit's 11-space text line. | PRE-EXISTING; the producer cannot emit it (see row 5). **The A4 description in RUNNER_REPAIR.md cites exactly this CR case as what A4 covers. A4 does not cover it.** | VERIFIED |
| 7 | P6: the header states 1; a record pair, a BLANK line, then a live pair | A4 guard checks only `lines[i]`, the line right after the block | `harness.py` P6, hand-built | **v5 RAN**; v4 RAN | PRE-EXISTING. `report()` never prints this on its own; it is reachable only through row 10. | VERIFIED |
| 8 | P3/E9: a records-file text line that quotes a full 🔴 header with a count | Position-based reading of the 🔴 text slots | `harness.py` P3 (report()) and `e2e.py` E9 (real producer) | P3: v5 FINDINGS. E9: the producer clears that line itself ("STALE" is a supersession marker); v5 FINDINGS. | HOLDS | VERIFIED |
| 9 | P7/P8: a fake 🔴 header inside a 🟠 CANDIDATE text line (those lines ARE scanned for headers) | `_STALE_HDR.search` on lines outside 🔴 blocks | `harness.py` P7/P8 through real `report()` | P7: v5 FINDINGS. This is a false alarm (🟠 paths get counted) but in the safe direction. P8: FINDINGS, correct. A parity argument says a fake header can only add paths or trip the guard, never hide a 🔴 hit; the runner also makes one `--old` call per invocation, so 🟠 always comes after 🔴. | NOT A DEFECT (safe-direction noise only) | VERIFIED for P7/P8; the general argument is INFERRED |
| 10 | **E4/E5: LF (E4) or CR (E5) inside directory names under `closeout_runs/`, making 2 hit-shaped segments plus a non-hit tail; a live hit sorts after it** | `self_hits_split` + A4 guard; producer prints `rel` raw | `e2e.py` E4/E5: the real producer end-to-end. Path `AGENTS/BOND/registry/closeout_runs/q:1  [x]⏎z⏎        AGENTS/BOND/registry/closeout_runs/r:1  [x]⏎z⏎zz.md`, then `AGENTS/BOND/workbook/VX.tsv` carrying the needle | rc 1 and the header states 2. **v5 RAN** ("2 hit(s), all in the runner's own records"); v4 RAN. The live VX.tsv hit is printed but never parsed. A4 checks `zz.md:1  [..]`, which has no 8-space prefix, so the guard stays quiet. | **WRONG RAN through the real producer.** PRE-EXISTING (not a regression), but it refutes A4 as a general fail-closed guarantee. Needs legal but adversarial names; 0 such names exist in BOND today. | VERIFIED |
| 11 | E6: a single LF in a record path (odd shift) | same | `e2e.py` E6 | v5 FINDINGS ("not parsed completely") | HOLDS (fails closed) | VERIFIED |
| 12 | **E3/X11: a sibling FILE named `CLOSEOUT_LOG.tsv:13  [x].md`, carrying a live claim, as the only hit** | `_HIT_LINE = ^ {8}(\S+?):(\d+)  \[` (lazy match) then `is_record` `p == r` | `e2e.py` E3 (real producer) and `harness.py` X11 | Printed hit line: `        AGENTS/BOND/registry/CLOSEOUT_LOG.tsv:13  [x].md:1  [OLD]`. The parsed path is `AGENTS/BOND/registry/CLOSEOUT_LOG.tsv`, an exact match. **v5 RAN**; v4 RAN. | **WRONG RAN through the real producer.** PRE-EXISTING, but it is the same class as defect 2 (a sibling of the log exempted). A2's "exact path" holds only for names without `:<digits>  [`. A file named `CLOSEOUT_LOG.tsv:1` with no spaces is handled correctly (X10: the regex backtracks, FINDINGS). | VERIFIED |
| 13 | X1: a FILE named `closeout_runs` (no trailing slash) | `is_record` | `harness.py` X1 | v5 FINDINGS | HOLDS | VERIFIED |
| 14 | X2: `closeout_runs_old/x.md` | `is_record` | X2 | FINDINGS (v4 also FINDINGS) | HOLDS | VERIFIED |
| 15 | X3/X5/X9: `./AGENTS/...`, an absolute path, `registry//closeout_runs/` | `is_record` | X3, X5, X9 | All FINDINGS. The producer cannot emit them (`relative_to(workspace)`). | NOT A DEFECT (the safe direction) | VERIFIED |
| 16 | X4: `closeout_runs/x/../../STATUS.md` | `is_record` `".." in p.split("/")` | X4 | v5 FINDINGS; v4 RAN | HOLDS (fixed; the producer cannot emit it) | VERIFIED |
| 17 | X6: different case `closeout_log.tsv` | `is_record` | X6 | FINDINGS. ext4 is case-sensitive, so it is a different file. | HOLDS | VERIFIED |
| 18 | X7: Windows separators | `is_record` | X7 | FINDINGS | HOLDS | VERIFIED |
| 19 | X8: a `.` segment inside `closeout_runs/` | `is_record` | X8 | RAN; it really is inside the directory. The producer cannot emit it. | NOT A DEFECT | VERIFIED |
| 20 | X12/P9: a trailing space, or U+2028, inside a path | `_HIT_LINE` `\S+?` | X12, P9 | FINDINGS ("not parsed completely"): fails closed | HOLDS | VERIFIED |
| 21 | E7: symlink `closeout_runs/alias.md` → `../../workbook/VX.tsv` | producer rglob + `is_record` | `e2e.py` E7 | The alias is exempted, but the target is also scanned at its real path, so v5 FINDINGS | NOT A DEFECT | VERIFIED |
| 22 | E8: symlink `closeout_runs/alias.md` → `BOND/archive/old.md` (archive/ is excluded from the scan) | same | `e2e.py` E8 | RAN. The content is archive material, which is historical by design. | NOT A DEFECT (by the scan's own scope; noted) | VERIFIED |
| 23 | P4/P5: an empty text slot; trailing whitespace | `self_hits_split` | `harness.py` P4, P5 | P4 FINDINGS (correct); P5 RAN (correct; records only) | HOLDS | VERIFIED |
| 24 | A6: `context_lines` uses the same delimiter | L210 | read | Display only; it does not feed classification | HOLDS | INFERRED |
| 25 | Do odd names or symlinks exist in BOND today? | `AGENTS/BOND/` tree | `os.walk` scan for CR, LF, VT, FF, FS-RS, NEL, LS, PS, spaces, `:\d+  \[`, and symlinks | 0 odd names, 0 symlinks | E3, E4 and E5 cannot be triggered today | VERIFIED |

## Not run, and why

- **A full closeout mode of `closeout_run.py`:** NOT TESTABLE READ-ONLY. It writes `AGENTS/BOND/registry/CLOSEOUT_LOG.tsv` and `closeout_runs/`, and it reads the shared tree for the freeze digest. I tested the pure functions, plus the real producer in a temp workspace.
- **`monitors/test_monitor_repairs.py`:** not re-run; it is outside the diff.

## Suggested repairs, if the owner wants to close the residue (not applied)

1. **For E3:** capture the path greedily, anchored to the LAST `:<digits>  [`, for example `^ {8}(.+):(\d+)  \[[^\[]*\]$`. Alternatively, make the producer print the path unambiguously (`repr`, or a tab-delimited form). Note that `\S` already rejects names with spaces; that rejection fails closed, but the lazy prefix match does not.
2. **For E4, E5, P1 and P6:** require every text slot to match the producer's 11-space layout (`^ {11}\S`), and require the line after the block not to be hit-shaped. The author notes this flips the 11/29 fixture, whose quoted 8-space text line is a shape the real producer cannot print (`report()` always prints 11 spaces plus stripped text; see row 5). That fixture should be re-adjudicated before item 2 is adopted. Alternatively, reject any hit whose path contains a control character or line separator.
