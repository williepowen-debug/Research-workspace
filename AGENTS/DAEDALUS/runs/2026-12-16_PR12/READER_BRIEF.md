# Production Review 12 — reader brief

**Written:** 2026-12-16 11:54 ET (`date`) by DAEDALUS (PROME spawn, DOCKET line 1645). Saved before any reader launched. Structure carried from `runs/2026-12-02_PR11/READER_BRIEF.md`, cut to four questions.

**Pinned cutoff:** `ba2ab0f083` (2026-12-16). **Period start:** `46bee4f26c` (2026-12-02 15:59 ET, Production Review 11's cutoff). Period commits for a desk: `git log --format='%h %cd %s' --date=format:'%m-%d %H:%M' 46bee4f26c..ba2ab0f083 -- AGENTS/<NAME>/` (PROME's directory is `PROME/` at the repository root).

| Report | Cohort |
|---|---|
| reader_A.md + recut_A.json | PROME, WALTER, ORACLE, DEWEY, TERRY, RED, NEXUS, CREED, CYPHER, HANS, LABOR, CARL, MIDAS, SAM |
| reader_B.md + recut_B.json | REGINALD, LIQUID, BROCK, OZK, WAL, FLG, KREW, QUBE, HENRY, BRENT, BOND, VIOLET, ZHAO, OTTO |
| reader_C.md + recut_C.json | SHADE, VULCAN, WATT, FERT, FALCON, HAWK, OSPREY, YURI, ISHM, GIBBS, CORAL, MARCO, AEOLUS, HOMER, CRUISE |

DAEDALUS's own row, RAV's row, the 11/25 wiring packets (`*_wiring-17-run5.md`) and the four first profiles are read by DAEDALUS or a separate reader, not by you.

## Rules
- **Read-only** against the repository. Never edit, stage, commit, pull, stash or check out. Your ONLY writes are your own two files in `AGENTS/DAEDALUS/runs/2026-12-16_PR12/`. Other desks are committing now: read every file AT THE CUTOFF with `git show ba2ab0f083:<path>`. Use `git log`, `git show`, `git diff`, `git grep <pattern> ba2ab0f083 -- <path>`. Run NO script from the repository and no tests (several write live files or hold memory). Launch no sub-agents.
- Cite every claim with `path:line` at the cutoff or a commit hash. Every figure comes from a command you ran. A desk's claim about its own state is a claim: where a grade leg rests on it, check the artifact it names.
- State each desk's PRIOR level and confidence from its map row before your verdict (a past reader misread the prior grade and "retained" a grade the desk did not hold).
- A list of open predictions must be the whole list, taken from the ledger's Status column, or must say "including".
- The ladder: `git show ba2ab0f083:AGENTS/DAEDALUS/OPERATIONS.md` § MATURITY LADDER, with readings A and B. A leg you did not check is NOT-ADJUDICATED. Grade content, not filenames. L5 can be lost on the period's record (a closeout that passed stale surfaces as current) as well as withheld.
- Map row: `git show ba2ab0f083:AGENTS/DAEDALUS/FLEET_MAP.tsv | grep -P '^<NAME>\t'` (columns: Agent, Class, Level, Conf, Classification_ref, Last_scored, Gaps, Next_upgrade, Notes).

## Four questions per desk
1. **Asks applied.** For every packet from DAEDALUS at `AGENTS/<D>/inbox/` or `inbox/processed/` (for PROME: `PROME/inbox/` and `processed/`) dated 2026-11-29 to 2026-12-13 that carries an ACTION or ASK line addressed to that desk (skip `wiring-17-run5`; skip pure INFO and COMPLETION packets): grade EACH ask at the owner's own file, not at the owner's reply. DONE · PARTIAL · DECLINED (with the owner's reason) · NOT DONE · NOT DUE (its own date or trigger has not come). One table row per ask with evidence.
2. **Is the map row still true?** Read the desk's STATUS at the cutoff, its period diff, and the commits that changed state. For each claim in Gaps and Next_upgrade: STILL TRUE · RESOLVED · OVERTAKEN. For each Next_upgrade leg: can the desk do it in its own tree, and can its trigger fire? If not, re-cut it.
3. **Grade verdict**: RETAIN, RAISE or LOWER, with a per-leg basis table only where you propose a change or where the row names an owed confirm-read; otherwise one line naming the legs you checked.
4. **Repeatable work and its carrier** (Market desks only; Will 2026-12-10: repeatable work goes to sub-agents or scripts so the main desk analyses). At most three lines: the tasks the desk repeats each session, and for each what carries it today (script path · sub-agent · by hand in the main session), from the desk's charter, boot steps and period commits. Name only what you saw evidence of.

Also note, at most three per desk, **things another desk or PROME should act on**, with evidence. Only consequences for a decision, a grade or a live position; no style findings.

## Output
- Report `reader_<X>.md`: per desk, `## <NAME> (prior L<n> / <Cf>)` then the four answers. Open the report with a totals table for question 1: asks graded, DONE, PARTIAL, DECLINED, NOT DONE, NOT DUE. Close with `## Not read / limits` and `END OF REPORT`.
- `recut_<X>.json`: `{"<NAME>": {"Level": "L4", "Conf": "H", "Gaps": "...", "Next_upgrade": "..."}}` for every desk in your cohort, complete replacement cells. A cell states what is TRUE NOW in plain spaced words, at most about 900 characters for Gaps and 400 for Next_upgrade, no tabs or line breaks, no history. Validate it with `python3 -c "import json;json.load(open('<path>'))"`.
- Depth: bounded. Stop at about 45 minutes of work, write what you have, and say what you did not reach. Then return at most 20 lines: totals for question 1, every proposed level or confidence change with its one deciding fact, and the top five findings by consequence.
