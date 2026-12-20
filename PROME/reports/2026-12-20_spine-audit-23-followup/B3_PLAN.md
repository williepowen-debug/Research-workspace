# Plan read: one new closeout step (DOCKET line 1778; WILL_QUEUE 949 A1)

**Status when written (2026-12-20, PROME prome-d78):** PROPOSED, not yet in any manual. This is the plan a blind reader checks before the edit (`PROME/CLAUDE.md` § Review budget: an edit that adds a rule gets one read on the plan and one on the result).

## Why

Of the 16 blocking defects in spine audits 21 to 23, 9 were a page that still showed work or state an event had already closed, and 5 were a copy of a rule that did not follow when the rule changed (`GROUP_C.md` in this folder). The closeout already says "update the state pages"; it does not say how to find the lines that went stale. This adds the search, inside the existing step. No new checker, gate, report or approval.

## Proposed text

**Into `PROME/CLOSEOUT.md` § The routine, step 3 (the state pages), appended to the step:**

> **Close-through (2026-12-20, WILL_QUEUE 949 A1).** List what this session closed from the record, never from memory: `cd "$(git rev-parse --show-toplevel)" && git diff <the session's first commit>^ HEAD -- PROME/DOCKET.tsv PROME/WILL_QUEUE.md | grep -E '^\+.*(RESOLVED|RULED|CLOSED|Done )'`. For each row closed, search the four state pages for its key (the DOCKET line as `L<n>`, the queue number, the gate or prediction id): `grep -n '<key>' PROME/SCRATCH.md PROME/ACTIVE_DECISIONS.md PROME/MACHINE_LOCAL.md HEARTBEAT.md`, and bring current any line that still shows the old state. `HEARTBEAT.md` lines are corrected under its own amendment rule; if that cannot be done in this closeout, the stale line gets a DOCKET row. When a rule home changed this session (root `CLAUDE.md`, `USER.md`, `PROME/CLAUDE.md`, `PROME/ROSTER.md`, or another canonical row of `PROME/SYSTEM.md` § Canonical -> Mirrors map), check each mirror that map lists for it in the same sitting. A search that finds nothing is a result, not a skipped step.

**Into both copies of `.claude/skills/closeout/SKILL.md`, item 2, after "(HANDOFF is a retired stub)":**

> , **with the close-through search for every row closed and every rule home changed this session (CLOSEOUT.md step 3)**

## Invariants (must stay true after the edit)

1. No existing closeout step, order, gate, review or delivery rule changes.
2. No authority moves: the step grants no edit PROME could not already make (HEARTBEAT keeps its own amendment rule; root and charter stay Will-gated).
3. The runner and the manual agree: the step is in the manual and named in the runner.
4. The step is a search with a stated source for its inputs; it adds no file, tool, gate or report.
5. It applies at every closeout tier where step 3 applies, and a clean result needs no write.

## Questions for the reader

- Does the proposed text add any rule beyond the search itself, or conflict with a rule in `PROME/CLOSEOUT.md`, `PROME/CLAUDE.md` or root `CLAUDE.md`?
- Is the command runnable as written, and would it miss an obvious class of closed row (try it against today's history)?
- Is any invariant not actually guaranteed by the text?

## After the read (2026-12-20, PROME prome-d78)

reads: 1 (one Opus reader: a result read of the wording batch, this plan read, and counterexamples on the run-number seed). A second read, of the applied closeout step, follows.

**Fixed (the three items marked wrong):** `PROME/BOOT_MODULES.md` said nine readers of two files each (now 17 files, one reader with one); the proposed command compared two commits and so missed closures not yet committed (now compares with the working tree); the residue list accepted a runner gap on a false reason (the ORCH_LOG writer does not refuse a row without its `closeout_v1` block; the runner now names the block).

**The step as applied differs from the proposal above** on the reader's flags: it adds `PROME/GATES.tsv` and the other closing words to the listing, adds `PROME/STATUS.md` to the search, searches each form of a key with whole-word matching, drops the sentence that would have created a new DOCKET obligation for HEARTBEAT (each page keeps its own edit rules), and drops the mirror-map sentence because `PROME/CLOSEOUT_PROCEDURES.md` already carries that trigger.

**Declared residue (flags not fixed):**
- `PROME/BOOT.md` step 0 keeps "Subdirectory hooks need local wiring" beside the corrected banner sentence.
- The memory-hook note says "use git commit time"; root prefers a date from the file's own content, with commit time as the fallback.
- `PROME/SYSTEM.md` calls the amend and reset bans "recipes" and does not say `PROME/GIT_COORDINATION.md` § Hard Rules restates them.
- The `PROME/AUTONOMY.md` Tier 2 sentence summarizes C8 and C9 as well as pointing to them; accurate, not only a pointer.
- "an OPEN row edited" (closeout) against "a row edit" (`PROME/BOOT.md` step 3b).
- `PROME/CLOSEOUT.md`'s table row for STATUS still lists "PROME's selected queue".
- The listing command prints no line numbers and returns some noise lines (5 of 12 on 2026-12-20's history).
- The audit workflow checks a sample's date and run label, not its positions: a relabeled sample, or a run number used twice, is not caught.
- A two-file reader that returns one file twice counts as complete; the test harness does not exercise `readers_without_result`.

## Result read of the applied closeout step (2026-12-20)

reads: 2. One Sonnet reader on the applied passage: nothing marked wrong, five flags. It conflicts with no existing step, grants no new edit permission, both commands run as written, manual and runner agree, runner copies identical. **Declared residue:** the listing returns noise lines the session must skip; it prints no DOCKET line number, so the key is worked out by hand; "the session's first commit" is loose for a long session and the working-tree comparison shows other desks' uncommitted rows too; the generated queue block on the NOW page is fixed at its source row, not by hand (the passage does not say so); which closeout tiers run step 3 is inherited from the manual's tier table.

**States:** IMPLEMENTED · author-TESTED (the sampler suite, 20 tests) · INDEPENDENTLY VERIFIED by two readers as above, on the text before the fixes each read prompted, which are UNREVIEWED · STILL UNRESOLVED: the workflow in the real runtime (DOCKET line 1781), and whether the closeout step lowers stale-page findings (the pass test on that row).
