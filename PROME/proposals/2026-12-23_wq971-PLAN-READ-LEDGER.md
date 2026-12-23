# Blind plan read: PROME/proposals/2026-12-23_wq971-RULED.md (row 971, shell guard)
Nothing in the repository was edited. Cases below are worked from the conditions text; no guard exists to run.

## Commands through the table
| Command | What the conditions require | Note |
|---|---|---|
| git branch -D x | BLOCK (G1, not a listing form) | clear |
| git stash list | BLOCK (G1 names stash) | read-only, yet refused citing limit 2 |
| git config user.name | UNCLEAR | read list omits config (block); parenthesis blocks only "config that sets a value" (allow) |
| cat file \| xargs grep claude | ALLOW (program is grep) | clear |
| python3 -c "...subprocess.run(['git','commit'])" | ALLOW (matches Limits) | clear |
| curl -s https://example.com -o out.json | ALLOW (G4 plain read) | clear |
| for f in a b; do git add $f; done | NOT REQUIRED to block | "do" is not in G5 |
| bash scripts/safe-push.sh | UNCLEAR | G2 "as commands"; G5 names only bash -c |
| eval "git push" | BLOCK (G5) | the imported strip_text drops the quoted string |
| echo "$(git push)" | BLOCK (G5) | same; strip_text drops it |
| find . -exec git add {} + | NOT REQUIRED to block | find is listed as ordinary in G6 |

## WRONG
W1 (Q5) Scope beyond Will's choice. The option he picked reads "refuses commits, pushes and helper launches". G4 adds refusal of outbound sends (curl data, any gh, ssh, mail, rsync), and G1 adds refusal of every non-read git command. The record never says the plan is wider than the option. He was told before that the shell could "send", but the chosen text does not name it. Fix: add a line stating the plan is wider than the option (sends, other git writes) and either tell Will before the build or drop G4.
W2 (Q3) Install command does not fail closed. A syntax error, a top-level import failure of git_guard, or any uncaught exception makes python3 exit 1; a missing python3 exits 127. Neither is 2, so the command runs. G7 cannot cover errors that happen before its own try. (A missing script file does exit 2.) Fix: end the command with `python3 "$R/PROME/tools/hooks/shadow_guard.py" || { echo "shadow guard: failed; shell refused" >&2; exit 2; }` (a normal block keeps code 2).
W3 (Q1) G5's list of places a command runs is incomplete, and a literal builder allows: `do git add x` / `then git commit` / `( git push )` / `{ git push; }` / `find -exec git add` / `bash scripts/safe-push.sh` (or `sh`, `source`). G5 also names `env`, `sudo`, `timeout N`, `xargs` without saying their own options are skipped (`xargs -0 git add`, `timeout -k 5 10 git push`, `env -i claude`). Fix: add shell keywords and grouping, find -exec/-execdir, script-run through bash/sh/source (for G2), and "wrapper options are skipped"; add a test for each.
W4 (Q1) G1 contradicts itself on `git config` reads: not on the read list ("every other subcommand ... is blocked"), but the parenthesis blocks "`config` that sets a value". Fix: either add "config --get/--list (and one-argument read)" to the read list, or say "config, every form".
W5 (Q4) The page sentence says the guard "is narrower than those limits". False: it also refuses things no limit bars (git stash list, git fetch, git config reads, any gh read, ssh, claude --version). A clone told this would read such a refusal as proof the act was limited. Fix: "It does not cover all of those limits, and it also refuses some things they do not name: ..."
W6 (Q6) "It does not guard ... which files are edited. Edits go through tools the guard does not see." False as a reason: the shell edits and deletes files (>, sed -i, cp, rm, mv), and the guard sees those commands and lets them through. Fix: "Shell writes and deletes (redirects, sed -i, rm, cp, mv) pass; so do the Edit and Write tools."

## WEAK
K1 "Listing forms only" is not defined: branch -a/-v/--contains/--merged, tag -n, tag -l PATTERN, remote -v / show / get-url (show contacts the network). `git branch newname`, `git tag v1`, `git remote add` are excluded by intent, but two builders will split on the rest. Name the allowed flags.
K2 Read list omits common reads: reflog (show), stash list, worktree list, for-each-ref, check-ignore, config --get, name-rev, symbolic-ref (read), ls-remote; `git --version` has no subcommand and would fall to "unrecognised".
K3 Listed reads can write or run programs: `git diff|log|show --output=FILE`, `git grep -O<cmd>`, `git -c diff.external=CMD diff`, `-c core.pager=`, `-c alias.`. G1 only says global options do not hide the subcommand.
K4 The suggested helpers work against G5: strip_text drops quoted strings containing spaces (eval "...", "$(git push)") and _drop_heredocs drops every heredoc body, including one fed to bash. "Where they fit" needs this warning.
K5 G6 versus G5 on heredocs: under an unquoted delimiter, $( ) or backticks in the body really run. G6's "heredoc that writes a file" does not say quoted or unquoted.
K6 G4 spelling: combined or attached flags (-sd, -XPOST, -sXPOST, --request=POST), -G -d (a GET with data). Not named, so not necessarily tested.
K7 G3: `npx @anthropic-ai/claude-code` has a different base name.
K8 G9 "each block names the limit number" versus G7's failure line and G8's exact line, which carry none. Say G9 applies to G1 to G4 blocks.
K9 "No file writes": importing git_guard writes __pycache__ unless -B or PYTHONDONTWRITEBYTECODE is set in the hook command.
K10 `git rev-parse` in the hook takes the root of whatever directory the hook runs in. In another repository the script is missing and every command is refused (closed, but confusing). Which directory the hook runs in is UNKNOWN to me.
K11 Step 3/5: whether an edited definition is reloaded in a running session is UNKNOWN to me. If it is not, a silent self-check would be read as "hooks do not fire" and the edit reverted. Retry in a fresh session before concluding.
K12 Limits understate: the hook can be skipped or time out (a timeout does not block, to my understanding; unverified); sends through python/node or in a URL query pass; loops, find -exec and script runs pass unless W3 is fixed. "Catches the direct forms" overstates until then.
K13 "Correction to what he was told" (two reads, not one) does not say whether Will has been told the correction.

## Checked, no finding
YAML block is valid as written (single-quoted scalar, no inner single quote); the `||` group and exit 2 behave under sh -c; outside a repository it exits 2. The two definition copies are identical today. The added sentence loosens no limit. Named files exist (git_guard.py, test_git_guard.py, commit_check.py, safe-push.sh); DOCKET line 1858 is the prediction scorekeeper row.

## Counts
WRONG 6 · WEAK 13
