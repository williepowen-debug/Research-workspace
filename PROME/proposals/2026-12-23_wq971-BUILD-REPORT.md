# Report: shell guard for the shadow clone (row 971)

The guard is built and its tests pass. It is not installed, and whether a definition's own hook fires in this session is untested (plan step 3, PROME's).

## Files
Created: `PROME/tools/hooks/shadow_guard.py`, `PROME/tools/hooks/test_shadow_guard.py`. `git status --short` shows only these two plus `AGENTS/BRENT/SCRATCH.md`, which was already modified before I started. Scratch files are in the scratchpad: `live.py`, `live.txt`, `attack.py`, `REPORT.md`.

## Conditions
| # | State | Test class |
|---|---|---|
| G1 | TESTED | G1Git |
| G2 | TESTED | G2Tools |
| G3 | TESTED | G3Helpers |
| G4 | TESTED | G4Sends |
| G5 | TESTED | G5Everywhere |
| G6 | TESTED | G6Text |
| G7 | TESTED | G7Doubt |
| G8 | TESTED | G8SelfCheck |
| G9 | TESTED for limits 2, 4 and 5: every blocked case checks the number, the ending and two lines at most | Base.blocked |
| G10 | TESTED: the tests call the script as a process; `test_git_guard.py` passes unchanged | both suites |
| Neighbours | TESTED | Neighbours, G6Text, G7Doubt |

## What I ran
Test command, from the repository root:
`PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -W error::ResourceWarning -m unittest PROME/tools/hooks/test_shadow_guard.py`

Last three lines:
```
Ran 29 tests in 10.650s

OK
```
Count: 29 tests, which pipe 436 commands through the guard, plus the malformed inputs in G7Doubt.

`python -B PROME/tools/hooks/test_git_guard.py`: `git_guard self-test: 182/182 pass`.

Self-check, piping {"tool_name":"Bash","tool_input":{"command":": shadow-guard-selfcheck"}}: exit code 2, stderr `shadow guard is active (self-check)`.

Second case set of my own (`attack.py`, 94 to block, 46 to allow): the first run let two through, `bash -c "$(cat <<'E' ...)"` and the same with `eval`. Fixed and added to the tests; the rerun had no misses.

Real text, piped and never run (before that fix; not repeated after it):
| Source | Allowed | Blocked | Could not be read |
|---|---|---|---|
| 38 tracked .sh files | 21 | 17 | 0 |
| 29 shell blocks in PROME and docs manuals | 20 | 9 | 0 |

One allowed script, `scripts/orphan_check.sh`, holds a `git add` line; it is printed help inside a heredoc, so the allow is right. One ordinary call took 0.026 s.

Sizes (`measure.py`): guard 36165 B, 901 lines; tests 17521 B, 311 lines.

## Sites
None read.

## What I found: choices on the weak points
| Item | What I chose |
|---|---|
| K1 | `branch` and `tag`: named listing flags only; a name is allowed only beside a list flag (`--list`, `--contains`, `-n` for tag). `remote`: bare or `-v` only, so `get-url` and `show` are refused |
| K2 | All stay refused, `git --version` and `git stash list` included |
| K3 | Refused: `--output`, `--ext-diff`, `--textconv`, `cat-file --filters`, `grep -O`, `--exec-path`, `--config-env`; any `-c` key not on a short harmless list; variables such as `GIT_EXTERNAL_DIFF` and `GIT_PAGER` unless the value is harmless (`cat`) |
| K4 | `git_guard.py`'s helpers are not used at all. The guard has its own small shell parser, which is why it is long |
| K5 | `$( )` and backticks in an unquoted heredoc body are checked; the rest of the body is text |
| K6 | Attached, combined and shortened flags are read. `-G -d`, `--url-query` and `-K` (a config file) are refused |
| K7 | `claude-code`, `@anthropic-ai/claude-code` and `@openai/codex` count as helpers, through npx, npm exec, pnpm dlx, bunx or node |
| K8 | G7 lines carry the ending but no limit number; the G8 line is exactly the text given |
| K9 | The guard writes no files and imports only the standard library |
| K10 to K13 | Not the script's; nothing done |

Beyond the named forms, all toward refusing:
- Text piped or here-stringed into a bare shell is checked (`echo "git push" | bash`).
- `trap` bodies and wrappers such as `exec`, `nice`, `setsid`, `tmux`, `screen`, `watch` and `script` are checked.
- `netcat` spellings and `curl` with a non-web scheme are refused.
- `rsync` with an argument that starts with a variable is refused.

## Open
1. **Not caught, beyond the record's limits:** `socat`, bash's `/dev/tcp` redirect, `fd -x`, `uv run git ...`, `cmd.exe /c ...`, aliases, and values filled in at run time (`${X:-git} push`). None is named in the conditions, so I did not add them.
2. **Known false refusals:** a later `case` pattern that is exactly `git)` or `claude)`; `tmux` or `npx` with an argument that is exactly `git` or `claude`; a command with an unclosed quote.
3. **Unattended risk:** a hook that times out or is skipped does not go through this script (K12), so nothing here covers it.
4. No SendMessage tool was available to me; this final message is the report.
