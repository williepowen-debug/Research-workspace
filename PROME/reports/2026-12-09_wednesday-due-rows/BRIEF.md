# Due-row session brief: Wednesday 2026-12-09

**Written:** 2026-12-09 09:49 ET (`date`), PROME session prome-e4 (Claude Code session `ce2b7eb0`, desktop `DESKTOP-BC6EF81`).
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

- **Markets:** US cash markets are OPEN today, Wednesday 12/09. A daily bar read before the 16:00 ET close is intraday, and the vendor's daily bar does not fold in the overnight session (DOCKET line 1419): date every figure and say which session it belongs to. **Today:** the Fed's decision at 14:00 ET and the press conference at 14:30 ET; Nvidia's extended 10-Q deadline at 17:30 ET (NOT filed at PROME's read of the SEC filing index at 09:48 ET 12/09: the newest entries are a Form 144 of 12/07 and the late-filing notice of 12/04); Broadcom's results after the close. Thursday 12/10: CPI and claims 08:30 ET, the 30-year auction 13:00 ET. Friday 12/11: the federal funding deadline by law.
- **A session launched before 14:00 ET does not wait for the Fed.** Write what you can grade now, leave the decision-dependent leg PENDING with its time, and close out.
- **Memo name:** `PROME/inbox/<date>_from-<NAME>_due-row-12-09.md`, citing each row key you worked (for example `D:L1474`).
- **TERRY's window is not open this morning.** A material finding still goes to `AGENTS/TERRY/inbox/` by packet, with the four-part line (what the evidence implies, the horizon, what would invalidate it, what remains unknown, or that it supports no investment implication and why). No sell, roll or expiry advice to anyone.
- **SEC calls are open** (WILL_QUEUE 860 RULED B, Will 2026-12-08): EDGAR and data.sec.gov only through `scripts/sec_contact.py`, whose contact value is never written into a file, a command, a message or a log.
- **A prediction you register** follows `PROME/reports/2026-11-05_prediction-registration-brief.md`; small news is recorded under `PROME/COMBINATION_WATCH.md`.
- **The full list of sites closed to automation is `PROME/registry/SITE_STOPS.md` (from 2026-12-09 12:05 ET): search it for the host before a first fetch; report a new stop in GAPS.** Known stops, added since Saturday's list (do not contact): theedgesingapore.com, dfs.ny.gov, tass.com, newsminimalist.com, direxion.com, investor.oracle.com, investors.zillowgroup.com. Not yet tried under a recorded client name, so your one logged try is still open if you need them: media.defense.gov, cbc.ca, wtnh.com. CME never.
- **No sub-agents** unless your launch message names one.
- **Do not pull and do not push;** PROME pushes for everyone. Will's own windows are open in this checkout today (WALTER, and CATO on Codex; others may open): their files may show as modified or staged; leave them alone, commit only your own files by exact path, and read `git diff --cached --name-only` before each commit.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.
