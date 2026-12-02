# Production Review #11 — reader brief

**Written:** 2026-12-02 15:59 ET (`date`) by DAEDALUS, on Will's "yes go" (15:52 ET). Saved before any reader launched (the 11/16 brief was lost; this one is the record). Structure carried from `runs/2026-11-16_PR10/READER_BRIEF_RERUN.md`.

**Pinned cutoff:** `46bee4f26c` (2026-12-02 15:59 ET). **Period start:** the last review's cutoff for the desk's cohort: `916e683f5d` (11/16 20:58 ET) for cohorts A and E, `208bd704ea` (11/17 evening) for every other cohort. Period commits for a desk: `git log --format='%h %cd %s' --date=format:'%m-%d %H:%M' <start>..46bee4f26c -- AGENTS/<NAME>/` (PROME's directory is `PROME/` at the repository root; there is no `AGENTS/PROME/`).

| Report file | Cohort |
|---|---|
| reader_A.md | PROME, WALTER, ORACLE, DEWEY |
| reader_B.md | TERRY, RED, NEXUS, HENRY, LABOR, CARL |
| reader_C1.md | REGINALD, LIQUID, BROCK, GIBBS, OZK |
| reader_C2.md | WAL, FLG, CREED, SHADE |
| reader_D1.md | VIOLET, BRENT, SAM, BOND, ZHAO |
| reader_D2.md | HANS, VULCAN, WATT, MIDAS, FERT |
| reader_E.md | CYPHER, FALCON, HAWK, OSPREY, YURI, ISHM |
| reader_F.md | OTTO, CORAL, MARCO, AEOLUS, HOMER, CRUISE |

DAEDALUS, RAV, KREW and QUBE are reviewed locally by DAEDALUS (self-inclusion; the two new desks were built 12/02 and have had no session).

## Rules for the reader

- **Read-only** against the repository. Do not edit, stage, commit, pull, stash or check out anything. Your ONLY write is your own report file at `AGENTS/DAEDALUS/runs/2026-12-02_PR11/reader_<X>.md`. Many desks are live and committing: read every file AT THE CUTOFF with `git show 46bee4f26c:<path>`, not from the working tree. Use `git log`, `git show`, `git diff` and `grep` over `git show` output. Do not run any script from the repository (several write files or hold memory; this machine has about 1 GB free). Do not run tests.
- Ladder: `git show 46bee4f26c:AGENTS/DAEDALUS/OPERATIONS.md` § MATURITY LADDER (floor L0 to L2; class ceilings L3 to L5; reading A is the trade leg, including Will's WQ-803 A sentence on "feeds proposals"; reading B: any section stating the desk's current judgment passes L1; the mechanical-QC leg is N/A). Enumerate EVERY ladder leg with a per-leg verdict. A leg you did not check is NOT-ADJUDICATED, never an implicit pass.
- Each desk's current map row: `git show 46bee4f26c:AGENTS/DAEDALUS/FLEET_MAP.tsv | grep -P '^<NAME>\t'` (columns: Agent, Class, Level, Conf, Classification_ref, Last_scored, Gaps, Next_upgrade, Notes). Its profile: `AGENTS/DAEDALUS/profiles/<NAME>.md` (the **Staleness:** line, where present, names its trigger; the top Δ lines are prior reviews' bounded deltas).
- Read the desk's STATUS as it stands at the cutoff, its STATUS delta over the period, and the key commits in the period. Grade content, not filenames. Do not over-grade mechanically; write "confirm-read owed" where you did not do a full read.
- **REACHABILITY:** for every Next_upgrade leg and Conf gate, ask whether the desk can do it in its own tree and whether the trigger can fire at the right time. A gate keyed to a retired instrument, to another desk's work, or to a date with no occurrence precondition is re-cut, not carried. Where a leg waits on a DAEDALUS read, say exactly which file and section that read must cover, so it can be done or dropped.
- A Gaps or Next_upgrade cell states what is TRUE NOW in one or two sentences; history does not go in the cell. Write normal spaced words.
- Cite every claim with `path:line` (line numbers from the cutoff version) or a commit hash. Take every figure (counts, bytes, dates) from a command you ran, never from memory. Stamp nothing with a time of day.
- A desk's own claim about its state is a claim. Where a grade leg rests on it, check it at the artifact it names (the ledger row, the packet, the commit) and say whether you did.
- GIBBS only: Will's WQ-692 ruling stands (GIBBS stays; premise widened) and WQ-426 rules out thresholds and predictions for it.
- Stop at about 45 minutes of work or when your report nears 45,000 bytes, whichever is first, and say what you did not reach.

## Report format (per desk)

`## <NAME> (<Class>, map L<n> / <Cf>, last scored <date>)` then:
- (a) Commits in period: the count and a structural-events table (date · event · evidence)
- (b) Current Gaps / Next_upgrade claims: table (# · claim · verdict STILL-TRUE / OVERTAKEN / RESOLVED / STALE FORM · evidence)
- (c) Proposed replacement cells: Gaps and Next_upgrade (and any other cell that is wrong), as exact final text
- (d) Grade verdict, RETAIN / RAISE / LOWER L<n> / <Cf>: per-leg table (leg · verdict · basis)
- (e) Profile: date-age and content trigger, FIRED or not; then **the three profile statements most wrong today** (quote the profile line, say what is true now, cite it), or "none found in the sections read" with the sections named. This is what DAEDALUS uses to decide whether the whole profile body must be rewritten or a bounded delta carries it
- (f) Cross-agent observations (things another desk or PROME should act on), each with its evidence

End with `## Not read / limits` (a table of what you did not read or run) and a final line `END OF REPORT`. Then return to DAEDALUS a summary of at most 25 lines: one line per desk (verdict, level and confidence, the one most important finding) and the report path.
