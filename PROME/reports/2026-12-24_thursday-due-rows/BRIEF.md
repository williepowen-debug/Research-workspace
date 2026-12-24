# Due-row session brief: Thursday 2026-12-24

**Written:** 2026-12-24 08:01 ET (`date`), PROME session prome-a29 (Claude Code session `a2923be0`, laptop `WilliePOwen`).
**Authority:** each launch is a Tier 1 wake on a registered row that came due (`PROME/CLAUDE.md` § Ask First, WQ-184 and class C6; no count cap, WQ-667 B). The row is named in the launch message by its DOCKET line. No trade, no spend, no new direction.

**Purpose, in one line:** a dated row is graded or advanced by its owner on the day it falls due, so that a reading Will relies on is never left to a stale line. **The failure this guards against:** on 11/17 the 08:30 ET releases went without an owner's read for over three hours because no session was open when they landed.

This file is the common part of every launch brief today. The launch message adds your desk's own lines; where the two differ, the launch message governs.

## The task: one bounded session on your due row

1. **Boot as your own charter says**, instruction files through the bounded reader, as the desk definition requires.
2. **Read your due row whole at its line** (`sed -n '<line>p' PROME/DOCKET.tsv` from the repository root), state cell included, before acting on it; never from a title or from this brief's summary.
3. **Do the row.** Grade only what has been published and your own written rule decides; a leg whose print is still ahead stays PENDING and you say when it lands. Never pre-grade.
4. **Drain your whole inbox, every sender and every lane,** as `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires; integrate and commit before filing anything to `processed/`. Count before and after with `python3 PROME/tools/inbox_census.py <NAME>` and give both counts.
5. **Reconcile and close:** your STATUS current-state section and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene). Then the delivery memo and closeout below.

## Limits, Git, delivery and closeout

`PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md` § Limits, § Git and § Delivery and closeout bind today as written there, with these changes:

- **Markets:** Thursday 12/24 is a HALF DAY. US stocks close 13:00 ET; bonds close 14:00 ET; markets are closed Friday 12/25. A daily bar read before the close is intraday: date every figure and say which session it belongs to. ⚠️ Yahoo's daily history lacked its 12/22 bars when read on 12/23: before you compute any one-day change, check that both days are present, and say which source you used.
- **A session launched before a print does not wait for it.** Write what you can grade now, leave the later leg PENDING with its time, and close out.
- **Memo name:** `PROME/inbox/<date>_from-<NAME>_due-row-12-24.md`, citing each row key you worked (for example `D:L1864`).
- **Material findings go to TERRY** by packet into `AGENTS/TERRY/inbox/`, unasked, with the four-part line (what the evidence implies, the horizon, what would invalidate it, what remains unknown; or that it supports no investment implication and why). TERRY's next wake is Tue 12/29. No sell, roll or expiry advice to anyone.
- **No Gmail, Drive or Calendar tool, for any purpose.** Mail is WALTER's alone (WILL_QUEUE 965 C). If your work seems to need one, say so in GAPS and stop short of it.
- **SEC calls are open** (WILL_QUEUE 860 RULED B): EDGAR and data.sec.gov only through `scripts/sec_contact.py`, whose contact value is never written into a file, a command, a message or a log.
- **Sites closed to automation:** `PROME/registry/SITE_STOPS.md`; search it for the host before a first fetch; report a new stop in GAPS. A stopped site may get ONE ordinary logged try in a session (root `CLAUDE.md` § Data Hygiene, WQ-897 A); CME never.
- **A prediction you register** follows the one form (Will 2026-12-23, WILL_QUEUE 974 A: twelve columns, six status words; check with `python3 scripts/prediction_ledger.py <DESK>`); if your ledger has not been moved to it yet, DAEDALUS moves it, not you. Small news is recorded under `PROME/COMBINATION_WATCH.md`.
- **No sub-agents** (this laptop has 5.9 GB of memory in all).
- **Do not pull and do not push;** PROME pushes for everyone. Will's own windows are open in this checkout today (DAEDALUS on Claude Code, CATO on Codex) and PROME started WALTER's: their files may show as modified or staged; leave them alone, commit only your own files by exact path, and read `git diff --cached --name-only` before each commit.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.

## Theme folders (added 2026-12-24 13:25 ET; Will 2026-12-24, `PROME/themes/README.md` rule 3)

PROME keeps one folder per story that crosses desks. They give you no new duty. If you hold something on one of these, add a short note to your memo, with your own file and line; PROME files it in the folder. Only PROME writes there.

| Theme | Folder | Its question, in one line |
|---|---|---|
| Disney (ACTIVE) | `PROME/themes/disney/` | Are the US parks and ESPN holding profit growth through price rises their payers will stop accepting before the market expects? |
| Ellison (ACTIVE) | `PROME/themes/ellison/` | Is the financing of the AI buildout moving onto pledged personal and holding-company balance sheets, and does stress pass between Oracle's credit and Skydance's? |
| Carvana trusts and auto credit (ACTIVE) | `PROME/themes/carvana-auto-credit/` | Is the missing November reporting of 32 Carvana-linked loan trusts clerical, or the first sign of a changed number, and are the loans underneath carrying unrecognised losses? |
| No spare oil (ACTIVE) | `PROME/themes/spare-oil/` | How long does the world run with almost no spare crude production, and what would end that period? |
| ASCL, biotech and healthcare (DORMANT) | `PROME/themes/ascl/` | by name only |
