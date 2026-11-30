# Independent read: DAEDALUS brief_pin_check.py (rows 12/13) and test_fleet_view.py

**Reader:** independent reader spawned by PROME (context cf672e9c), 2026-11-30 ~01:10 ET. Commit under review: b8c52a245a (the only commit to either file since 2026-11-28). Read-only on the repository; all runs in scratch copies under the session scratchpad.

## Verdicts (one per artifact)

- `scripts/brief_pin_check.py`: **DEFECT FOUND**: unprefixed owner commit fails open.
- `AGENTS/DAEDALUS/scripts/tests/test_fleet_view.py`: **ACCEPT WITH RESIDUE**: no live write; date unpinned.

## Defects the repairs claim to fix (my words)

1. **Pin check, rows 12/13:** STALE-AT-COMMIT (blocking, rc 1) judged the plain last commit of the brief. A later commit that changed only the file mode, or another desk's sweep that edited the brief, became "the moment the brief was committed". Ordinary pin lag (advisory since WQ-719 A) was then turned into a blocking verdict. NEXUS amendment 11 wording (376a66c550): such commits are "not that moment". The repair judges the desk's own last content commit and falls back to the plain last commit when none is attributable.
2. **test_fleet_view:** fixture commits carried wall-clock dates, but the same-day rename scan compares commit dates against `collect()`'s fixed `NOW` (2026-11-09). So `test_foreign_inbox_rename_with_arrow_subject` passed only on 2026-11-09. The repair stamps fixture commits at `NOW`. (This is DAEDALUS's WQ-717 disposition **row 2**, not finding 1, and it is not a live-write fix; see the last section.)

## Claims table

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | Pin selftest 28/28 | `scripts/brief_pin_check.py` @ b8c52a245a | `python3 -I new.py --selftest` (scratch copy) | `BRIEF-PIN SELFTEST 0 PASS: 28/28` | none | VERIFIED |
| 2 | Live 31 briefs unchanged, rc 0 | same, `--root` live repo | old and new copies run with `GIT_OPTIONAL_LOCKS=0 --root <repo>`, outputs diffed | both rc 0; OK-PINNED 17, OK-SAME-COMMIT 6, STALE-PIN 5, UNPINNED 3; per-desk lines identical | none | VERIFIED |
| 3 | Skip-removed mutant fails selftest | same | removed the `owner_re` skip in a scratch copy | 26/28, I and rc[I,J] FAIL (author reports 3 FAIL; their mutant probably differs, not material) | none | VERIFIED |
| 4 | Header: "a mode-only commit or one whose subject names **another desk** first is skipped … if no commit is attributable … plain last commit (fail closed)" | `brief_pin_check.py:31-33` vs code `:89-91` | counterexample X1/X2 below | the code skips **every** commit whose subject does not start with this desk's name, including unprefixed and mixed-case subjects. When an older owner-prefixed commit exists, it judges that older commit and a blocking verdict becomes advisory | Skip only a commit whose subject names a DIFFERENT desk first. Treat an unprefixed or unmatched subject as the owner's (judge it), or make the header state the broader rule and NEXUS accept the fail-open | VERIFIED |
| 5 | Owner-prefix share "1,915 of 1,917 since 9/01" | live `git log` per `AGENTS/*/NEXUS_BRIEF.md` | awk over `git log --since=2026-09-01 --format='%h\t%s'` | 1,943 commits now, 2 not owner-prefixed (BRENT 8a8baf3555, WAL 0cc6dc3a92, both PROME). The defect in row 4 has **zero live instances** today | none | VERIFIED |
| 6 | No path in test_fleet_view writes the live repo | `test_fleet_view.py` (all), `fleet_view.collect`/`write_output`, imported modules | traced every write (fixture `write`, `unlink`/`rmdir`, `git -C tmp`, `write_output(..., self.root)`); scratch copy of `AGENTS/DAEDALUS/scripts`, `PROME/tools`, `scripts` made `chmod a-w`, sha256 before/after, `TMPDIR` in scratch | 12 passed on a read-only copy; sha256 identical; `collect` never calls `desk_activity.observe` (the only lock-file writer); `write_output` is fenced to `<self.root>/PROME/state/FLEET*.md` | none | VERIFIED (normal environment) |
| 7 | Pre-repair test fails off-date; repaired test passes | `git show b8c52a245a^:…test_fleet_view.py` | run both in scratch | old: 1 failed (arrow rename), 11 passed; new: 12 passed | none | VERIFIED |
| 8 | Same-day date filter is guarded by the suite | `fleet_view.py:247` | mutant: drop `or …date() != today` | **12 passed, mutant survives**. No test pins the "not today ⇒ not flagged" side | one negative case (a prior-day rename is not flagged); my fixture for it passes on the real code | VERIFIED |
| 9 | Fixture git calls are isolated from the live repo in every environment | `test_fleet_view.py:40` (`run_git`, unchanged), `:47-48` (new, `env={**os.environ,…}`) | counterexample F1 below | with `GIT_DIR` exported, the test commits its fixtures into the repo `GIT_DIR` names and rewrites its `user.email`, and still passes. Pre-existing (`run_git`); the new line forwards the same environment. No repo hook runs tests (`scripts/githooks/*` grep), and git's pre-commit hook env carries only a relative `GIT_INDEX_FILE`, which resolves into the temp dir | strip `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` from the env passed to fixture git calls (only if the suite is ever wired to a hook, B5) | VERIFIED (scratch), reachability INFERRED low |

## Counterexamples

| ID | Input (scratch git fixture) | Expected | Observed old → new |
|---|---|---|---|
| X1 | SAM: pin right at `SAM: brief`; STATUS moves; owner rewrites the brief body with the already-stale pin under subject `closeout: brief + STATUS refresh (sam)` | STALE-AT-COMMIT, rc 1 (no other desk named, so the header's fail-closed promise applies) | STALE-AT-COMMIT → **STALE-PIN (rc 0)** |
| X2 | Same shape, subject `Otto: brief rewrite` (mixed case) | STALE-AT-COMMIT | STALE-AT-COMMIT → **STALE-PIN** |
| X3 | Foreign sweep deletes the pin line after STATUS moves | flagged | UNPINNED → UNPINNED (advisory rc 0 both, pre-existing by design, documented) |
| X4 | Foreign sweep rewrites a correct pin to an OLDER STATUS hash | arguable | STALE-AT-COMMIT → STALE-PIN (rc 0). Consistent with amendment 11 ("a pin that lags at it is pin lag"). The rule did not contemplate a foreign commit that MOVES the pin; that is a question for NEXUS, not a code defect |
| X5 | Subject `[SAM] WAL brief by another` on WAL's brief, stale | either | STALE-AT-COMMIT both (the `[tag]` form reads WAL as owner; harmless, blocks) |
| F1 | `GIT_DIR=<scratch fake repo>/.git` exported, run `test_wrong_owner_prefix_never_becomes_owned_work` from a read-only scratch copy | fixture stays in temp dir | fake repo gained 2 commits (`AAA: fixture`, `AAA: foreign only`, dated 2026-11-09) and `user.email=test@example.invalid`; test passed |
| F2 | Prior-day `AAA -> BBB` rename | not flagged | not flagged (real code correct; the suite has no such case, row 8) |

Neighbour categories. Ordinary: claims 1, 2, 7. Overlap: X4, X5 (foreign and owner edits on one brief). Wrong owner: X1, X2, X5 (the subject-prefix owner test). Missing information: X3, F2. Concurrent activity: F1 (an inherited git environment, which is the usual concurrency surface for a test); the pin check reads git only, and `GIT_OPTIONAL_LOCKS=0` kept my live run off the index.

## Completion states

**brief_pin_check.py (rows 12/13)**
- IMPLEMENTED: yes (b8c52a245a).
- TESTED: yes, by the author (28/28, mutant, live run), re-run here and confirmed.
- INDEPENDENTLY VERIFIED: **no**. The row 12/13 behaviour is correct for mode-only and other-desk commits. The fail-closed promise is false for owner commits whose subject lacks the exact upper-case prefix (X1, X2).
- STILL UNRESOLVED: claim 4 (latent, 0 live instances); X4 (rule question for NEXUS); UNPINNED stays advisory when a pin line is deleted (pre-existing, documented).

**test_fleet_view.py**
- IMPLEMENTED: yes (b8c52a245a).
- TESTED: yes, by the author (12/12) and here (12/12 on a read-only scratch copy; pre-repair fails off-date).
- INDEPENDENTLY VERIFIED: yes for the claimed date defect and for "no live write in a normal environment".
- STILL UNRESOLVED: the date filter has no negative test (mutant survives); the inherited `GIT_DIR` path (F1, pre-existing, low reachability).

## What in the brief or launch message was wrong

- Launch message: test_fleet_view was "repaired so the test no longer writes live files", citing WQ-717 finding 1. Wrong on both counts. Finding 1 is `requirements.txt` (cryptography `<47` → `<50`). The test_fleet_view item is disposition **row 2**, a date-dependence failure. The test never wrote live files before the repair either: all writes go to a `TemporaryDirectory`. The live-write finding (row 4) is HANS's `test_hans.py`.
- Launch message: "pin-check rows 12 and 13 (context: PROME/DOCKET.tsv line 1189)". L1189 is the WQ-712 proposal-loop row. It names the pin check only in passing; the rows 12/13 text is in NEXUS 376a66c550.
- Author's figure "1,915 of 1,917" is now 1,941 of 1,943 (time-moved, same 2 exceptions).
- Common brief asks for at most five lines of blocking findings; the launch message says six. I used five.
