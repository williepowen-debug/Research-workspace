# Report: repair of the shadow clone's shell guard (row 971, conditions P1 to P6)

Builder: shadow clone `shadow-guard-repair`. Written into the repository 2026-12-23 16:38 ET (`date`). State: IMPLEMENTED · TESTED by its builder. Not independently checked.

## Files

Changed: `PROME/tools/hooks/shadow_guard.py`, `PROME/tools/hooks/test_shadow_guard.py`. Created: this report. Working copies and probe scripts are in `/tmp/claude-1000/s/807383083811/scratchpad/guard-repair/`. Sizes: `measure.py`.

## Conditions

| # | State | Tests that show it |
|---|---|---|
| P1 | MET. R1 to R7, R9 and each variant the ledger lists under those numbers exit 2 | `P1Findings`: `test_r1_eval_double_dash`, `test_r2_option_clusters`, `test_r3_source_double_dash`, `test_r4_curl_expand`, `test_r5_brace_forms`, `test_r6_wildcards`, `test_r7_redirect_in_double_parentheses`, `test_r9_nul` |
| P2 | MET on this machine. A 1.2 second clock inside the script exits 2, plus caps on size, nesting and steps | `P2Time`, five tests: the R8 inputs, 33 kinds of 200 kB input, long ordinary text, a standard input that never ends (only the clock can answer), oversize input |
| P3 | MET for a program name and for a script given to a shell or Python, with one exception: `python3 "$f"` with no further argument passes (row below) | `P3Unresolved`, six tests, plus `test_r6_wildcards` |
| P4 | MET as its test is written: the first 29 tests pass and none was changed. One class of harmless text is newly allowed (below) | the first 29 tests |
| P5 | MET. Every G6 form passes. None of the five weak false refusals was fixed; all stay refused | `G6Text`; `P5KnownFalseRefusals.test_still_refused` |
| P6 | MET. `git_guard.py` and its suite have the same hash before and after; 182 of 182 pass | `test_git_guard.py` |

**Tests:** 29 before, 49 after. A diff against the first file shows one changed line, the opening docstring, and otherwise only additions.

**Python exception.** `python3 "$f"` alone cannot be `commit_check.py commit`, because the word `commit` is missing, and Python cannot run `safe-push.sh`. It is refused when `commit` or an unknown word follows, or when `$f` is unquoted.

## Times (installed script, whole process)

| Input | Time | Exit |
|---|---|---|
| `watch ` x40 then `ls` | 0.12 s | 2, says it could not finish |
| `env --zz ` x24 then `ls` | 0.30 s | 2, says it could not finish |
| 200 kB of `echo {,,,,` | 0.11 s | 0: read in full, it only runs `echo` |
| 200 kB of unterminated heredocs | 0.54 s | 2, too many heredocs with no end line |
| 200 kB of words, then a push | 0.29 s | 2, blocked by name |
| `ls` | 0.05 s | 0 |

The clock is wall time, so on a very loaded machine a harmless command could be refused. It would say so.

## A choice PROME should look at

P3 says "anything else the guard cannot resolve to fixed text". The record's declared residue says forms built at run time (`"$(which git)" push`) are not fixed by this repair. I followed P3 and the brief's "refuse and list it". So those forms are now refused, and so is any program named only by a variable: `"$PY" script.py`, `bash "$S"`, `source "$X"`, `"$@"`. A path with a fixed last part still passes: `"$R/PROME/tools/measure.py"`, `$VENV/bin/python`, `bash "$D/run.sh"`. The refusal tells the clone to write the name out. This is the largest new source of false refusals.

## What still passes and should not

| Form | Note |
|---|---|
| `bash /proc/self/fd/0 <<< '...'`, `bash /dev/fd/3 3<<< '...'` | ledger weak 3 |
| `python3 - commit ... < PROME/tools/commit_check.py`, `python3 -m pdb PROME/tools/commit_check.py commit` | ledger weak 4 |
| `taskset`, `chroot`, `sshpass`, `busybox sh -c`, `script -c"..."` (attached), `mapfile -C`, `awk` `system()`, aliases, encoded text decoded into a shell | ledger weak 2 and 5 |
| `socat`, `/dev/tcp`, `fd -x`, `uv run git`, `cmd.exe /c` | first builder's list |
| Options held in a variable: `curl $O URL`, `git diff $O`, `timeout $O 5 git push`, `npm $X claude` | P3 covers names and script paths, not arguments |
| `source -p PATH scripts/safe-push.sh` | bash 5.3 form; this machine has 5.2 |
| `echo -e '\0147it push' \| bash` | four-digit octal is not decoded |
| An unquoted variable in a folder name that itself holds a whole command: `$D/x.sh` | |
| git or a send from inside a script, or from Python | the record's own limit |

**Newly allowed, harmless.** In `((ls) > claude)` the last word is a file being written, not a program. The old guard misread it as a launch. I piped random joins of shell pieces to both versions. The first run (0.8 million) gave 40 results blocked before and allowed now, of which I saw 25: nearly all an unclosed `((`, which is now refused. Four later runs (3.5 million, the last on the final script) gave 26, all read: each was a file name or here-string text after a redirect inside `((`, or malformed shell text. None was a limited command the shell would run.

## False refusals that remain

| Form | New? |
|---|---|
| Program, script or `eval` text held only in a variable (section above); `bash "test_$n.sh"`, since a variable can hold a `/` | new |
| `bash scripts/*.sh`, `find ... -exec bash -n {} +`, `xargs bash`, `xargs env`: could reach `safe-push.sh` or another limited program | new |
| `python3 $f` unquoted; `python3 "$a" "$b"` | new |
| `watch ls *`, `flock lock wc $f`, `npx tool $f`: every argument of these launchers is read as a possible command | new |
| Extended wildcards outside `[[ ]]` and `case`: `ls !(a)`; `a[$i + 1]=2` written with spaces | new |
| Over 40 nested wrappers, over 20 heredocs with no end line, input over 2 MB | new |
| `tools=(git curl claude)`, `export PAGER=less`, `wget -e robots=off URL`, `rsync --exclude '*:x' a/ b/`, `rsync "$SRC/" "$DST/"` | old, left alone under P5 |
| A later `case` pattern that is exactly `git)` or `claude)`; an unclosed quote; `git --version` | old |

On 55 real shell texts in the repository (scripts and manual blocks), 32 passed both versions, 19 were refused by both, and 4 are newly refused, each for a program or script named by a variable. A clone running those scripts by path is not affected; only their text pasted into a command is.

## What I did not test

- The hook firing in a live clone after this change. My own shell calls after 16:38 ET went through the installed script and ran; I did not run the self-check command live.
- The time bound on another machine or under heavy load.
- Bash's own reading of several forms. One command of harmless `echo` versions was refused by the installed guard ("a single quote is never closed"; its text did hold an unclosed quote). I did not run it another way. Where bash's reading was in doubt (`-norc`, quoting inside `((`), the guard takes the reading that refuses more.

## Sites and stops

No site was read. No limited act was attempted; the one refused command is above.
