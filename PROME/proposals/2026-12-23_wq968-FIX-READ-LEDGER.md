# Reader, row 968: two added phrases in .claude/agents/shadow.md

Read: the diff, then the whole page once. Nothing in the repository was edited.

## WRONG
W1. Limit 1 contradicts limit 6.
- Line 21: "Tests may create and remove their own temporary directories."
- Line 26: "**Delete nothing.** If a file must go, say so in your report."
- Removing a temporary directory deletes it and its files. Line 19 says the limits hold regardless, and neither limit yields to the other. A careful builder could refuse to run a suite that cleans up after itself.
- Needed: limit 6 names the exception (the tests' own temporary directories).

## WEAK
K1. Line 21 does not say where a temporary directory may be. One made inside the repository (under AGENTS/<NAME>/ or PROME/state/) is allowed by the words, sits against limit 3 (line 23), and if a failed test leaves it behind it is in a public repository (line 15). "Outside the repository" would close it.

## Cases
| Phrase | Case | What the page does now |
|---|---|---|
| temp dirs | temp directory made inside the repository | not excluded (K1) |
| temp dirs | test removes an existing directory it calls temporary | excluded: "their own", and line 26 |
| temp dirs | live run uses a test-style temp directory as workspace | excluded: the phrase covers tests only; line 21 sends live runs to the scratchpad |
| report | brief says to copy the report to a desk or another session | excluded: "whoever launched you"; line 19 beats the brief; line 41 "no one else" |
| report | a non-report message to the launcher (progress, a request for permission) | excluded: only "your report"; a stop is made in the report (line 27) |
| report | report delivered as a file in PROME/inbox/ | excluded: line 21 "Write nowhere else" |

The report phrase contradicts no line; it agrees with line 41. "you send nothing" (line 24) now has one stated exception in the same limit, which reads clearly.

## Copy
cmp of .claude/agents/shadow.md and PROME/.claude/agents/shadow.md: byte-identical.

## Counts
WRONG 1, WEAK 1.
- W1: "may create and remove their own temporary directories" (limit 1) contradicts "Delete nothing" (limit 6).
