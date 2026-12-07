# Due-row session brief: Monday 2026-12-07

**Written:** 2026-12-07 09:29 ET (`date`), PROME context `36de6670` (peer name prome-01, desktop `DESKTOP-BC6EF81`).
**Authority:** each launch is a Tier 1 wake on a registered row that came due (`PROME/CLAUDE.md` § Ask First, WQ-184 and class C6; no count cap, WQ-667 B). The row is named in the launch message by its DOCKET line. No trade, no spend, no new direction.

This file is the common part of every launch brief today. The launch message adds your desk's own lines; where the two differ, the launch message governs.

## The task: one bounded session on your due row

1. **Boot as your own charter says**, instruction files through the bounded reader, as the desk definition requires.
2. **Read your due row whole at its line** (`sed -n '<line>p' PROME/DOCKET.tsv` from the repository root), state cell included, before acting on it; never from a title or from this brief's summary.
3. **Do the row.** Grade only what has been published and your own written rule decides; a leg whose print is still ahead stays PENDING and you say when it lands. Never pre-grade.
4. **Drain your whole inbox, every sender and every lane,** as `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires; integrate and commit before filing anything to `processed/`. Count before and after with `python3 PROME/tools/inbox_census.py <NAME>` and give both counts.
5. **Reconcile and close:** your STATUS current-state section and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene). Then the delivery memo and closeout below.

## Limits, Git, delivery and closeout

`PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md` § Limits, § Git and § Delivery and closeout bind today as written there, with these changes:

- **Markets:** US cash markets are OPEN today, Monday 12/07. Overnight trading on NYSE Arca began Sunday 12/06 21:00 ET; whether our vendor's daily bar for today now folds in the overnight session is NOT yet checked (DOCKET line 1419). Until it is, treat today's vendor open, high, low and volume as suspect and use the 16:00 ET close; date every figure and say which session it belongs to.
- **Memo name:** `PROME/inbox/<date>_from-<NAME>_due-row-12-07.md`, citing each row key you worked (for example `D:L1446`).
- **TERRY** has no session scheduled today; a material finding still goes to `AGENTS/TERRY/inbox/` by packet, with the four-part line (what the evidence implies, the horizon, what would invalidate it, what remains unknown, or that it supports no investment implication and why).
- **Known stops, added since Saturday's list:** none. The list there stands (CME never).
- **No sub-agents** unless your launch message names one.
- **Do not pull and do not push;** PROME pushes for everyone. `AGENTS/DAEDALUS/runs/GATE_LOG.tsv` is modified in the working tree and is DAEDALUS's: leave it alone. WALTER and CATO are open in Will's own windows in this checkout: commit only your own files, by exact path.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.
