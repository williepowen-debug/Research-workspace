# Due-row session brief: Tuesday 2026-12-08

**Written:** 2026-12-08 09:19 ET (`date`), PROME context `ca0249d1` (peer name prome-92, desktop `DESKTOP-BC6EF81`).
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

- **Markets:** US cash markets are OPEN today, Tuesday 12/08. The vendor's daily bar does NOT fold in the overnight session (checked 12/07, DOCKET line 1419); a daily bar read before the 16:00 ET close is intraday, so date every figure and say which session it belongs to. This week: the 10-year auction today 13:00 ET, the FOMC Wed 12/09 14:00 ET, Nvidia's extended 10-Q deadline Wed 12/09 17:30 ET, CPI and claims Thu 12/10, the reported federal funding deadline after midnight Fri 12/11.
- **Memo name:** `PROME/inbox/<date>_from-<NAME>_due-row-12-08.md`, citing each row key you worked (for example `D:L1227`).
- **TERRY is open in Will's own window today.** A material finding still goes to `AGENTS/TERRY/inbox/` by packet, with the four-part line (what the evidence implies, the horizon, what would invalidate it, what remains unknown, or that it supports no investment implication and why). No sell, roll or expiry advice to anyone.
- **A prediction you register** follows `PROME/reports/2026-11-05_prediction-registration-brief.md`; small news is recorded under `PROME/COMBINATION_WATCH.md`.
- **Known stops, added since Saturday's list:** none. The list there stands (CME never).
- **No sub-agents** unless your launch message names one.
- **Do not pull and do not push;** PROME pushes for everyone. Will's own windows are open in this checkout today (WALTER, TERRY, RED, NEXUS, ORACLE, DEWEY, DAEDALUS, KREW, QUBE, and CATO on Codex): their files may show as modified or staged; leave them alone, commit only your own files by exact path, and read `git diff --cached --name-only` before each commit.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.
