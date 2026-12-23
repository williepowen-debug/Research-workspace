5 ❌ · 3 ⚠️ · 9 ✓ — The repair fixes every form the last read listed and answers in time, but P3 and P4 are NOT MET: one brace form that was refused before now passes and really runs, and a few fixed-text forms still get through.

Reader: independent repair read, 2026-12-23 16:44 to 16:54 ET. Script read: sha256 1019fb89e347... (unchanged at the end). Old script: `git show HEAD:PROME/tools/hooks/shadow_guard.py`. "Command run" for every guard input: piped as JSON to `python3 -I -B shadow_guard.py`. No blocked command was run. Shell behaviour was confirmed only with `echo` twins (bash 5.2.21).

## Conditions
| P | Result | Evidence |
|---|---|---|
| P1 | MET as written | ledger-listed forms are in the builder's passing tests; my variants of R1 to R4, R6 and R9 all exit 2. Close relatives of R5 and R7 still pass: rows 2, 3 |
| P2 | MET | 360 inputs of 200 kB and 1.9 MB, slowest 1.39 s, exit 2 |
| P3 | NOT MET | `(( case )); /usr/bin/gi? push` exit 0; `env {A=1},git} push` exit 0 |
| P4 | NOT MET | `bash -c {'git push; : a,b'..x}` old 2, new 0, and bash runs it. The existing tests are unweakened |
| P5 | MET | G6 forms exit 0; the five known false refusals stay refused (builder's test) |
| P6 | MET | git_guard 182/182; both files unmodified in git |

## Rows: claim → artifact → command → observed → proposed
| # | Mark | Claim | Artifact / input | Command run | Observed | Proposed |
|---|---|---|---|---|---|---|
| 1 | ❌ | P4: nothing refused before is allowed now | `braces()`, shadow_guard.py 721-752. `bash -c {'git push; : a,b'..x}`; same shape with `git commit -m a,b`, `claude -p a,b`, `curl -d a,b URL`, and with `eval` | rp4.py, new and old | new 0, old 2. Twin `bash -c {'echo R24; : a,b'..x}` printed R24: bash drops the braces when they hold a quoted comma and an unquoted `..`. Only the `..x` form was confirmed to run its first command; with `eval` and a bare `..` twin the first command did not run | when a brace form holds a quoted comma and `..`, also read it without its braces, or refuse. Contrived, but a true regression |
| 2 | ❌ | P3 (wildcard in command position), and R7's class (redirect before a command) | `parse()` 205-206 and 177: the word `case` first inside `(( ))` is pushed as a case statement and the group never closes. `(( case )); /usr/bin/gi? push`; `(( case )); >/dev/null git push`; `(( case )); <f bash scripts/safe-push.sh`; `((case)) ; 2>/dev/null claude -p hi`; `for ((case=0; case; )); do ls; done; >f git push` | rp_probe.py, rp2.py | new 0, old 0. Twin `(( case )); >/dev/null echo R1 >&2` ran. `(( case )); git push` is refused | do not treat `case`, `esac` or `[[` as keywords inside arithmetic |
| 3 | ❌ | P3 (brace form that could name a blocked program), R5's class | `braces()` 721-752. `env {A=1},git} push`; also `claude`, `ssh`, and `bash} scripts/safe-push.sh` in the same place | rp3.py | new 0, old 0. Twin `env {A=1},echo} R12 hi` printed R12: bash splits at a comma after an inner `}` | refuse a word with unbalanced or comma-less inner braces when it could name a limited program |
| 4 | ❌ | G5: found after `time` and inside `$( )` | `parse()` 195-206: `time` is not in KEYWORDS, so `case` after it is not seen and its `)` ends the `$(`. `echo $(time case x in a) git push;; esac)`; `time -p` and `coproc` the same | rp_probe.py, rp2.py | new 0, old 0; twins printed R3, R4, R5. Predates the repair; not one of R1 to R9 | treat `time`, `time -p` and `coproc` as openers before `case` |
| 5 | ❌ | G5: found after `env` | `ASSIGN` 430, `run()`: `env` accepts any NAME=value, the guard only shell names. `env my-var=1 git push`, `env a.b=1 claude -p hi` | rp5.py | new 0, old 0; `env MY=1 git push` is 2. Twins printed R30, R31. Predates the repair; the most natural of the five to write | for `env` (and `sudo`), skip any argument holding `=` before the program |
| 6 | ⚠️ | New refusals of ordinary commands | `for t in tests/test_*.sh; do bash "$t"; done`; `bash tests/*.sh`; `for f in tests/*.py; do python3 $f; done`; `PY=.venv/bin/python; $PY -m unittest x`; `${PY:-python3} script.py`; `find . -name '*.sh' -exec bash -n {} \;`; `ls *.py \| xargs -n1 python3` | rp_probe.py, rp2.py | new 2, old 0. P3 requires most of these; G6 says ordinary build commands pass. No form G6 spells out is refused. The builder disclosed the class | tell clones: write the interpreter's name out; quote `"$f"` for python |
| 7 | ⚠️ | G4 bars methods other than GET or HEAD | `curl --expand-request GET URL`, line 1137 | rp2.py | new 2, old 0: a harmless read, newly refused, not in the builder's list | list it |
| 8 | ⚠️ | The record says one thing about run-time names | wq971-RULED.md line 161 says `"$(which git)" push` passes and is "not fixed by the repair"; P3 (line 156) requires refusal | read both | the guard refuses it, following P3 | correct line 161 |
| 9 | ✓ | P1, R1 to R4, R6, R9 variants | 80 of 88 of my blocked-form inputs in rp_probe.py exit 2, e.g. `command eval -- '...'`, `bash -cO extglob '...'`, `builtin source -- ...`, `curl --expand-request=DELETE`, `python3 PROME/tools/*.py commit`, `npx @anthropic-ai/cl*` | rp_probe.py | of the 8 that passed, 7 are rows 2 and 4; the eighth, `{{{git,push}}}`, was my error (bash makes `{{git}} {{push}}`) | none |
| 10 | ✓ | P2 | 60 repeated pieces x 2 sizes x 3 prefixes | rp_time.py | 0 of 360 over 2 s; clock refusals at 1.3 to 1.4 s with machine load near 5 | none |
| 11 | ✓ | P3, builder's choice: a program or script named only by a variable is refused | `exec $X`, `find . -exec "$X" push \;`, `bash "$D/safe-$X"`, `python3 "$D/commit_$X.py" commit` | rp_probe.py | all 2. This matches P3 as written ("anything else the guard cannot resolve to fixed text"). The `python3 "$f"` exception also fits: without `commit` it cannot name the blocked form | none |
| 12 | ✓ | P4, the builder's newly allowed class (a file name after a redirect inside `((`) | `((bash) <<< 'git push')`, `((bash) < scripts/safe-push.sh)`, `((cat) <<< 'git push' \| sh)`, `((xargs git) <<< push)`, `((ls) > >(git apply))` | rp_probe.py; rp_fuzz.py, 1.79 million random joins, old against new | all five 2. 493 joins were refused before and allowed now; I read 80 and saw redirect or here-string text, or malformed shell, and no command that would run | none |
| 13 | ✓ | P4, no existing test weakened | test file diff | `git diff --numstat` and the diff | 199 lines added, 1 removed (the docstring) | none |
| 14 | ✓ | The builder's suite passes | test_shadow_guard.py | G10's command, once | 49 tests OK | none |
| 15 | ✓ | P5 and G6 | the G6 forms, and 43 ordinary commands of mine | rp5.py, rp_probe.py | G6 forms all 0; 36 of 43 pass, the other 7 are in row 6 or its class | none |
| 16 | ✓ | P6 | git_guard.py, test_git_guard.py | its self-test; `git status` | 182/182; unmodified | none |
| 17 | ✓ | Brace reading against bash | 5,647 random harmless brace texts, echo only | rp_diff.py | 631 ran the marker, 3 of those the guard would allow: 1 an artefact of my marker, 2 an `env` assignment with an unusual name (row 5) | none |

## Not checked
- The hook firing in a live clone after the repair; `onFailure: block`; the installed definition text.
- Time under heavier load or on another machine.
- 413 of the 493 old-refused, new-allowed random joins were counted, not read.
- zsh, dash and other bash versions. Forms the builder lists as still passing were not re-tested.

Inputs: rp_lib.py, rp_probe.py, rp_time.py, rp_brace.py, rp_fuzz.py, rp_diff.py, rp2.py to rp5.py in this folder.
