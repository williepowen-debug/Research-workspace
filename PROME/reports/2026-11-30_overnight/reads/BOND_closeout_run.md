DEFECT FOUND — constructible fail-open, contrived input

# Independent read: AGENTS/BOND/monitors/closeout_run.py v4 (commit 8fb485afb7)

**Reader:** independent reader spawned by PROME (context cf672e9c), 2026-11-30 00:53 EST (`date`). Read-only on the repo. All code ran from scratch copies under `/tmp/claude-1000/-home-willi-Research-workspace-PROME/cf672e9c-6d29-4d00-8b50-2e3c2994b8f0/scratchpad/bondread.7qOq/`. The copy is sha256 `e1c8475e…`, identical to the working-tree file and to `8fb485afb7:` (verified). The one live-repo command was `scripts/consumer_check.py --self` without a write mode. It is a read-only scanner, and `git status --short AGENTS/BOND` was byte-identical before and after.

**Defect the repair claims to fix (my words):** (1) The `--self` consumer scan counted hits in the runner's own records (`registry/closeout_runs/*` transcripts, `CLOSEOUT_LOG.tsv`). Those records quote every `--superseded` argument by design. So one run that declared a superseded text made every later run that day block on its own log. (2) The freeze digest hashed HEAD. In the shared checkout, any other desk's commit moved HEAD, so `--verify` reported MOVED even though nothing BOND checked had changed. v4 exempts self hits in the runner records only when every hit parses (otherwise it fails closed). It also replaces HEAD with `git ls-files -s` over the in-scope paths.

**Severity of the finding:** the fail-open below is reachable through the real producer (`consumer_check.py`). It needs a runner-record line that contains a non-`\n` line-separator character followed by a hit-shaped fragment. No live runner record holds such a character today (0 in 22 files). I rate it **low likelihood, but it is a pass-when-it-should-block path that v4 introduced**; v3 blocked on every self hit. The fix is one token (below) and passes all 41 existing fixtures in a scratch copy.

## Claims

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | Selftest 41/41 | closeout_run.py `selftest()` L559 | `python3 monitors/closeout_run.py --selftest` (scratch copy) | 41 fixtures, ALL PASS | none | VERIFIED |
| 2 | Live: 12 of 12 transcript hits classify RAN | `self_hits_split` L141, `classify_self_consumer` L169 | live `consumer_check.py --agent BOND --strict --self` with the two 11/29 `--superseded` pairs (transcript L454), output fed to the copied classifier | "MIN at 2+…": rc 1 → RAN, 12 runner-record / 0 other / complete. "HY OAS >350…": rc 0 → RAN | none | VERIFIED |
| 3 | A text line quoting a hit line is never read as a hit (docstring L148–151) | `self_hits_split`, `lines = (out or "").splitlines()` L152 | `tests/ce_pure.py` CE1; `tests/ce_e2e.py` with `\x0c` | **False.** `str.splitlines()` also splits on `\x0b \x0c \x1c-\x1e \x85    `. consumer_check splits files only on `\n` (consumer_check.py L581), so those characters survive inside a printed text line. The parser then shifts by one position and reads a quoted fragment as a hit, while a real live hit falls into a "text" slot | `lines = (out or "").split("\n")` (in a scratch copy: CE1 → FINDINGS for all four separators; 41/41 fixtures still pass) | VERIFIED |
| 4 | Any other self hit stays FINDINGS | `classify_self_consumer` L176–181 | `ce_pure.py` OV (two 🔴 blocks, second live) | FINDINGS | none | VERIFIED |
| 5 | Incomplete parse fails closed | L177 | `ce_pure.py` MI (hit path containing a space); author fixtures (header 3 / parsed 2; no header) | FINDINGS in all three | none | VERIFIED |
| 6 | Runner-record test is exact | `RUNNER_RECORDS` L137, `startswith` L162 | `ce_pure.py` WO: hit at `AGENTS/BOND/registry/CLOSEOUT_LOG.tsv_notes.md` | **RAN (exempted).** `startswith("…/CLOSEOUT_LOG.tsv")` also matches any sibling whose name begins with that string. It is reachable only if such a file is created; `.md`, `.tsv`, `.csv` and `.txt` are scanned | match the TSV by equality (`p == ".../CLOSEOUT_LOG.tsv"`); keep the prefix match for the `closeout_runs/` directory | VERIFIED (behaviour); reachability INFERRED low |
| 7 | Another desk's commit outside scope leaves the digest unchanged | `tree_digest` L215–240 | `tests/ce_digest.py` ORD (WALTER STATUS commit) | unchanged | none | VERIFIED |
| 8 | An in-scope change, committed or not, still moves the digest | same | `ce_digest.py` FO-probe 1 (worktree restored to the run-time text after another session committed different content) and FO-probe 2 (a run-time dirty file committed as-is) | moved in both. The index entries plus the worktree diff fix what BOND will commit, so dropping HEAD opens no fail-open that I found | none | VERIFIED |
| 9 | "Other desks' commits leave the digest" holds for every path | `DIGEST_PATHS` L64 | `ce_digest.py` CONC-1, CONC-2 | **Not for shared in-scope paths.** A HANS-style commit of an `AGENTS/SIGNALS.md` row moves the digest, and so does WALTER committing a packet into `AGENTS/BOND/inbox/`. These are fail-closed false MOVED results of the same class as defect (2), only narrower. Uncommitted edits there moved it before v4 as well | none required (fail closed); name it as residue so a MOVED is not read as BOND's own drift | VERIFIED |
| 10 | The old code fails both new defect fixtures | parent `8fb485afb7^` L108 (self → FINDINGS unconditionally), L175 (`rev-parse HEAD` hashed) | `git show 8fb485afb7^:…` + grep | both behaviours are present in v3, so the fixtures would fail there | none | INFERRED (code read, not executed) |
| 11 | Wrong owner: a recipient moving BOND's packet still moves the digest | author fixture L482–486 | selftest | moves (fail closed) | none | VERIFIED |

## Counterexamples (mine)

| ID | Input | Expected | Observed |
|---|---|---|---|
| CE1 (pure) | consumer_check-shaped output: 🔴 header (2); hit 1 is a transcript; its text line is `quoted text` + ` ` / `\x0c` / `\x85` / `\x1c` + an 8-space runner-record hit line; hit 2 is `AGENTS/BOND/workbook/VX.tsv:13` | FINDINGS | **RAN**, "2 hit(s), all in the runner's own records… exempted", for all four separators |
| CE1-e2e | scratch workspace: a real `consumer_check.py` copy; transcript line `run note <OLD>\x0c        AGENTS/BOND/registry/closeout_runs/2026-11-29.transcript.md:1  [<OLD>]`; `workbook/VX.tsv` carries `<OLD>`; `--self --strict` | rc 1 → FINDINGS | rc 1, 2 stale. `classify_self_consumer` → **RAN**, and the live VX.tsv hit is dropped. With ` ` this box's locale mangled the character into `â¨`, so that variant failed closed end to end. `\x0c` is ASCII and is encoding-independent |
| CE1 control | separator with no hit-shaped fragment | FINDINGS | FINDINGS (incomplete parse) |
| WO | a hit on `registry/CLOSEOUT_LOG.tsv_notes.md` | FINDINGS | RAN |
| OV2 | the 🔴 header text quoted inside a 🟠 CANDIDATE text line | no fail-open | FINDINGS (a fail-closed false block; acceptable) |
| CONC-1/2 | another desk commits in-scope shared paths (SIGNALS.md, BOND inbox) | per claim 9 | the digest moves (fail closed) |

Neighbour categories: **ordinary** (claims 2, 7) · **overlap** (OV, OV2) · **wrong owner** (WO; claim 11; CONC-2) · **missing information** (MI; the author's no-header and short-count fixtures) · **concurrent activity** (CONC-1, CONC-2, FO-probes). None was N/A.

Scripts: `/tmp/claude-1000/-home-willi-Research-workspace-PROME/cf672e9c-6d29-4d00-8b50-2e3c2994b8f0/scratchpad/bondread.7qOq/tests/{ce_pure,ce_e2e,ce_digest,ce_live}.py`.

## Completion states for this repair

- **IMPLEMENTED:** yes. Both changes are in commit 8fb485afb7 as described in the memo.
- **TESTED:** yes, by the author (41/41) and re-run here; the live 12/12 classification was reproduced.
- **INDEPENDENTLY VERIFIED:** **partially.** The digest change (defect 2) is verified, with no fail-open found. The self-scan exemption (defect 1) is NOT verified: CE1 is a constructible pass-when-it-should-block path, and WO is a second, narrower one.
- **STILL UNRESOLVED:** (a) the CE1 parser fail-open (fix: split on `"\n"` only); (b) the WO prefix over-match on `CLOSEOUT_LOG.tsv` (fix: equality); (c) residue, fail closed: other desks' commits to `AGENTS/SIGNALS.md` and to BOND's own inbox still move the digest.

## What in the brief or launch message turned out to be wrong

- Nothing material. One note: the memo says "STILL UNRESOLVED: none known". That was true for the author, but CE1 and WO above are now known.
- DOCKET L1321's text says the repair happens "at its first session with no other desk committing". The memo already discloses that the launch overrode this; it is not an error in the brief.
