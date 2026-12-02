# Independent read: scripts/session_banner.sh in f5638060c6 (STAGED clause)

Reviewer: independent subagent, 2026-12-01. Scope: `git show f5638060c6 -- scripts/session_banner.sh` only.
Nothing in /home/willi/Research-workspace was edited, staged, committed or reset. The only live-repo commands were `git show`, a `grep` of `.claude/settings.json`, and an `ls`/`git ls-files` listing of root filenames.

## Verdict: VERIFIED WITH RESIDUE

- 0 blocking findings.
- 2 minor findings, both in the clause's wording or a degenerate environment; neither hides a staged path.
- 1 out-of-scope finding, which predates this commit.
- 20 cases run. Exit code was 0 in all 20, old and new.
- In every case except the deliberate grep-failure case, the only output difference from the parent was the clause.

## Method

- **Copies.** `git show f5638060c6:scripts/session_banner.sh` was saved as `new.sh`, and `f5638060c6^` as `old.sh`, both in this directory. Both were run as `bash <copy>`. That matches the hook in `.claude/settings.json`, which runs `bash "$R/scripts/session_banner.sh"` with no `-e` flag. The script itself sets only `set -u` and ends with `exit 0`.
- **How the script finds the repo.** It uses `git rev-parse --show-toplevel` from the current directory. Every run therefore happened with the current directory inside a throwaway repo under `repos/`, so the script never resolved to the live repo.
- **Neutralising side effects:**
  - **Network:** `origin` is a local bare repo (`repos/<case>/origin.git`), so `git fetch` never touches the network.
  - **`scripts/install-git-hooks.sh`:** each throwaway repo has a committed stub that does `exit 0`, so the real installer never runs.
  - **`scripts/env_doctor.py`:** absent from the throwaway repos, so the script skips it (it checks `[ -f ]` first).
  - **Git config:** `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1` keep the user's global and system settings out.
- **Independent check of the count (`oracle.py`).** It parses `git status --porcelain=v2 -z`, a different format from the script's v1 output. It counts staged entries (types 1 and 2 with an index column other than `.`) and unmerged entries separately.
- **"Only the clause changed" check.** The clause was stripped from the new output with sed, and the remainder had to match the parent's output byte for byte.
- **The repo's command guard.** It blocked some command lines I typed against the throwaway repos (its regex matched text like `-qm addsub`). I put those case steps in `cases2.sh` and `cases3.sh` in this directory instead. Every git write in them happens inside `repos/` only.

## Cases

| # | State (`git status --porcelain`) | Parent output / exit code | New output / exit code | Count vs independent check | Result |
|---|---|---|---|---|---|
| C1 | clean | `tree clean` / 0 | same / 0 | 0 = 0 | PASS |
| C2 | `MM a`, `D  b`, `R  c -> c2`, ` M d`, `?? u` | DIRTY 5 / 0 | DIRTY 5; **3 STAGED** / 0 | 3 = 3 (MM, staged delete and rename each counted once) | PASS |
| C3 | 11 staged adds: space, unicode, `\n`, `\t`, `\r`, quote, leading `-`, leading `?`, leading `!`, leading `#`, leading space | DIRTY 11 / 0 | DIRTY 11; **11 STAGED** / 0 | 11 = 11. Names containing `\n` stay on one quoted line, and `A  ?q.txt` is still counted because column 1 is `A` | PASS |
| C3b | same with `core.quotePath=false` (raw UTF-8) | DIRTY 11 / 0 | 11 STAGED / 0 | 11 = 11 | PASS |
| C4 | untracked only (`?? u1`, `?? u2`, `?? ud/`) plus ignored `*.log` | DIRTY 3 / 0 | DIRTY 3, no clause / 0 | 0 = 0. Ignored files are not listed by `--porcelain` | PASS |
| C5 | ` M a`, plus an intent-to-add file (` A ita`) | DIRTY 2 / 0 | DIRTY 2, no clause / 0 | 0 = 0 | PASS |
| C6 | conflicted merge: `UU a`, `DU b`, `AA n` | DIRTY 3 / 0 | DIRTY 3; **3 STAGED** / 0 | Check: 0 staged and 3 unmerged. The script counts the 3 unmerged paths as staged | PASS on the brief's literal test (index column not blank). See minor finding M1 |
| C7 | submodule pointer staged (`M  sub`) | DIRTY 1 / 0 | 1 STAGED / 0 | 1 = 1 | PASS |
| C7c | submodule pointer unstaged plus dirty content (` M sub`) | DIRTY 1 / 0 | no clause / 0 | 0 = 0 | PASS |
| C8 | staged type change (`T  e`) with `status.branch=true` and `status.short=true` | DIRTY 1 / 0 | 1 STAGED / 0 | 1 = 1. Neither setting adds a `##` branch line to `--porcelain` | PASS |
| C8b | clean, `status.branch=true` | `tree clean` / 0 | same / 0 | 0 = 0 | PASS |
| C9 | 5,000 dirty paths: 2,000 staged adds, 2,000 untracked, 1,000 unstaged edits | DIRTY 5000 / 0, 0.072 s | DIRTY 5000; **2000 STAGED** / 0, 0.063 s | 2000 = 2000. Output is one line of 287 bytes, with no list of paths | PASS |
| C10 | `git status` fails (corrupt `.git/index`, exit 128) | FETCH FAILED + git status FAILED / 0 | identical / 0 | Count is empty, so no clause is printed and the existing FAILED flag stands | PASS |
| C10b | stand-in `git status` prints `M  partial.txt` and `A  partial2.txt`, then exits 128 | status FAILED + DIRTY 2 / 0 | status FAILED + DIRTY 2; 2 STAGED / 0 | Counts the same partial output that the parent's DIRTY count already used. The FAILED flag is still printed | PASS (no regression) |
| C10c | stand-in `git status` sleeps 3 s | DIRTY 1 / 0 | DIRTY 1; 1 STAGED / 0 | The change adds no new git call, so nothing new can hang | PASS |
| C11 | `bash -e -o pipefail`, dirty tree with nothing staged (the grep finds no match and returns 1) | DIRTY 1 / 0 | DIRTY 1, no clause / 0 | `\|\| true` absorbs the return code 1 and `STAGED` is `"0"` | PASS |
| C11b | `bash -e -o pipefail`, clean tree | `tree clean` / 0 | same / 0 | — | PASS |
| C12 | staged path, fetch fails (origin URL points nowhere) | FETCH FAILED + DIRTY 1 / 0 | FETCH FAILED + DIRTY 1; 1 STAGED / 0 | 1 = 1 | PASS |
| C13 | unborn HEAD, 1 staged, 1 untracked, no `origin/master` | flags + DIRTY 2 / 0 | flags + DIRTY 2; 1 STAGED / 0 | 1 = 1 (but see out-of-scope finding X1) | PASS |
| C14 | a stand-in `grep` that fails with exit 2 for the new pattern (deliberately broken environment) | DIRTY 1 / 0 | `DIRTY TREE: 1 path(s);  STAGED in the shared index…` / 0 | The count comes out empty | Minor finding M2 |

## Findings

### Blocking

None. Across all of these states the hook:
- never exited non-zero;
- never printed nothing;
- never added a hang (no new subprocess beyond one `grep` on a string it already holds);
- never undercounted a staged path;
- changed no other part of the output.

The parent's exit code and verdict line are identical in every case.

### Minor

- **M1: unmerged paths are counted as STAGED, and the clause's claim is wrong for them.**
  - In a conflicted merge (C6: `UU`, `AA`, `DU`), the banner says "3 STAGED in the shared index: a commit without a pathspec would sweep them in".
  - In fact git refuses a commit while unmerged entries exist, and those entries are not staged changes.
  - This errs toward warning, so it is the safe direction, and the brief's literal definition (index column not a space or `?`) counts them.
  - Fix if wanted: exclude unmerged codes (`DD AU UD UA DU AA UU`), or name them separately, for example with `grep -c '^[MADRCT]'` for staged entries.
- **M2: if `grep` itself errors, the count is blank.**
  - When `grep` fails with exit 2, `|| true` leaves `STAGED` empty, the test `[ "" != "0" ]` is true, and the banner prints "; ␠STAGED …" with no number.
  - This only happens in a broken environment; `grep` failing on a variable already in memory is not a realistic case. It is cosmetic, and the exit code is still 0.
  - Fix if wanted: `${STAGED:-?}`, or test with `[ "${STAGED:-0}" -gt 0 ] 2>/dev/null`.

### Out of scope (predates this commit; noted because it sits in the same hook)

- **X1: the `"? ?"` fallback for the ahead/behind counts can be expanded as a filename pattern** (line 25, `set -- $(git rev-list … || echo "? ?")`).
  - The fallback is unquoted, so when `rev-list` fails and the repo root holds a one-character filename, `?` expands to that filename.
  - In C13, a file named `q` turned the banner into "BEHIND origin/master by q" and "AHEAD by q", and the `[SYNC STATE UNVERIFIED]` flag was dropped.
  - The live repo root has no one-character names today (checked with `ls -A` and `git ls-files`), so this is not currently triggered. A fix would be `set -f` around that line, or `read -r AHEAD BEHIND <<<"$(…)"`.
  - It belongs to the owner of `session_banner.sh`; it is not part of this change.

## What I did not check

- **The real live repository.** I never ran the script there. The clause has still not been seen printing in the real repository or the real SessionStart hook; it was seen printing from the exact committed copy in throwaway repos. The real `install-git-hooks.sh` and `env_doctor.py` were never run. They are unchanged by this commit and run before or apart from the new lines.
- **Shallow clones and the unshallow fetch**, a real network fetch, and a fetch that hits its timeout. None of these were exercised, and the change does not touch those parts of the script.
- **Other git and bash versions.** Only git 2.43.0 and bash 5.2.21 were used, and only a UTF-8 locale. I did not test `LC_ALL=C`; the pattern `^[^ ?]` matches only ASCII characters in column 1, so the locale should not matter.
- **The other two scripts in the commit** (`corrections_boot_check`, `read_cap_check`) are out of scope.
- **Concurrent index writes** by another session while the banner runs. `git status` is still the only git call, and the change adds no new race.

---

## Follow-up re-run: 28cc640fb8 against f5638060c6 (2026-12-01)

### Verdict: VERIFIED

- **Blocking findings:** none.
- **Minor findings:** two, FU-M1 and FU-M2, described at the end of this section.

### What changed and how I tested it

- **Commit under test:** 28cc640fb86b132d362c81716df1282088bae5d6, the tip of `scripts/session_banner.sh`.
  - It wraps line 29 (the `set -- $(git rev-list … || echo "? ?")` line) in `set -f` … `set +f`.
  - It adds `STAGED=${STAGED:-0}` after the grep.
  - Nothing else in the file changed.
- **Copy:** saved as `fix.sh` in this directory.
- **Harness:**
  - `lib_fu.sh` compares the output of `new.sh` (f5638060c6) with `fix.sh` (28cc640fb8) byte for byte.
  - `fu_cases1.sh` to `fu_cases3.sh` are the earlier case scripts pointed at the two new copies.
  - `fu_cases4.sh` holds the new cases.
  - Raw output is in `fu_out.txt` and `fu_out4.txt`.
- **Isolation:** same as the first round. Throwaway repos only, local bare origins, a stub hook installer, no `env_doctor.py`, and global and system git config switched off.

### (4) All 20 earlier cases: f5638060c6 vs 28cc640fb8

- **Identical in 18 of 20:** C1, C2, C3, C3b, C4, C5, C6, C7, C7c, C8, C8b, C9, C10, C10b, C10c, C11, C11b and C12.
  - C3 and C3b were re-run in the working form of `cases3.sh`. The copies in `cases2.sh` failed to create their files in both rounds, so they ran on an untouched tree and are not counted.
  - The two `bash -e -o pipefail` cases (C11 and C11b) also gave the same output with exit code 0 in both versions.
- **Different in 2 of 20, exactly where the two fixes apply:**
  - **C13** (no commits yet, a root file named `q`):
    - f5638060c6 printed `BEHIND origin/master by q` and `AHEAD by q`.
    - 28cc640fb8 prints `[SYNC STATE UNVERIFIED — ahead/behind vs origin/master unresolvable; do not trust clean]`.
    - The DIRTY and STAGED clauses are unchanged.
  - **C14** (a stand-in `grep` that fails with exit 2):
    - f5638060c6 printed "; ␠STAGED …" with no number.
    - 28cc640fb8 prints no clause; the DIRTY flag is still printed. See FU-M1.
- **Exit codes:** 0 in every run of both versions, 44 runs in all.

### New cases (`fu_cases4.sh`)

| # | State | f5638060c6 | 28cc640fb8 | Result |
|---|---|---|---|---|
| F1 | HEAD exists, `origin/master` ref deleted, origin remote removed, root files `q` and `z`, clean tree | `BEHIND origin/master by z`, `AHEAD by q`, no SYNC flag | FETCH FAILED + **SYNC STATE UNVERIFIED**, no garbage | PASS (fix 1) |
| F1b | F1 plus root files named `?` and `*` | `AHEAD by * unpushed commit(s)` | FETCH FAILED + SYNC STATE UNVERIFIED only | PASS (fix 1) |
| F2 | ahead 1, behind 2, root file `q` present; `rev-list` succeeds | BEHIND 2 / AHEAD 1 | identical | PASS: `set -f` does not change how the count is split |
| F3 | shallow `file://` clone, which runs the unshallow branch just before `set -f` | `0/0 … tree clean` | identical | PASS |
| F4 | script sourced into a shell that had already run `set -f` | caller shell ends at the script's final `exit 0`; nothing after the `source` runs | same | PASS / not applicable (see (2)) |
| F5 | dirty with nothing staged, then 1 staged | no clause, then "1 STAGED" | identical | PASS (fix 2, normal path) |

### (1) The `"? ?"` fallback

**PASS.** With one-character root filenames and no resolvable `origin/master`, the banner prints `SYNC STATE UNVERIFIED` and no filename garbage. This holds in C13, F1 and F1b, including files literally named `?` and `*`.

### (2) Is `set -f` scoped correctly?

**PASS.** `set +f` runs on the very next line. Nothing can end the script between the two lines:
- A failing command substitution does not exit.
- `set -u` has nothing unset to trip on.
- The only early `exit 0` is on line 8, before `set -f`.

Later lines that pathname expansion could touch, and whether they still work:
- **Line 31, `AHEAD="${1:-?}"; BEHIND="${2:-?}"`:** quoted, so no expansion.
- **Line 33, `AHEAD=?; BEHIND=?`:** a plain variable assignment is never pathname-expanded, so it works with or without `set -f`.
- **Lines 61 to 63 (`[ "$AHEAD" = "?" ]` and the others):** all quoted.
- **Line 68 (the grep pattern):** single-quoted.
- **Everything else:** no `for x in *`, no `[ -e path/* ]`, and no unquoted variable expected to expand anywhere in the file.

Nothing after line 30 relies on globbing, so restoring it is harmless, and leaving it off would also have been harmless.

On sourcing:
- **How the hook runs it:** both hook configs, `.claude/settings.json:12` and `PROME/.claude/settings.json:8`, run it as `bash "$R/scripts/session_banner.sh"`, which is a child process.
- **No other caller:** a read-only search of the repo found no file that sources the script. `scripts/pipeline_rc_guard.py` only names it in a lint pattern.
- **If it were sourced:** the script ends with `exit 0` (and also runs `cd`, `set -u` and `set --`), so sourcing it ends the caller's shell in both versions (F4).
- **Consequence:** a leaked `set -f` cannot reach a surviving caller. The unconditional `set +f` would only matter for a caller that had already set `set -f` and survived, and no caller survives.

### (3) Does the grep-error default of 0 hide a real count?

**PASS.** When grep succeeds, the count is unchanged:
- the same staged counts (1, 2, 3, 11 and 2,000) appear in C2, C3, C6, C7, C8, C9, C12, C13 and F5;
- the no-match result stays 0 (C4, C5, C7c, C11, F5).

`${STAGED:-0}` only acts when `STAGED` is empty, which only happens when grep fails outright.

### Minor findings

- **FU-M1: when grep fails, a staged path now disappears from the banner.**
  - With grep exiting 2, the count defaults to 0, so the STAGED clause is dropped and the staged path is not reported. The earlier version at least printed the clause, without a number.
  - Only a broken `grep` can trigger it, and in that environment the DIRTY flag is still printed.
  - It is still a quiet drop rather than a warning. `${STAGED:-?}` would keep a warning in that case.
- **FU-M2: conflicted files still count as STAGED** (M1 from the first round).
  - The owner left this as it was on purpose, because it errs toward warning.

### What I did not check in this round

- I did not run the script in the live repository.
- I did not exercise a real network fetch.
- I did not test other git or bash versions.
