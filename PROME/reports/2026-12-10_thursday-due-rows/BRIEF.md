# Due-row session brief: Thursday 2026-12-10

**Written:** 2026-12-10 09:02 ET (`date`), PROME session prome-82 (Claude Code session `825fda31`, desktop `DESKTOP-BC6EF81`).
**Authority:** each launch is a Tier 1 wake on a registered row that came due (`PROME/CLAUDE.md` § Ask First, WQ-184 and class C6; no count cap, WQ-667 B). The row is named in the launch message by its DOCKET line or GATES key. No trade, no spend, no new direction.

This file is the common part of every launch brief today. The launch message adds your desk's own lines; where the two differ, the launch message governs.

## The task: one bounded session on your due row

1. **Boot as your own charter says**, instruction files through the bounded reader, as the desk definition requires.
2. **Read your due row whole at its line** (`sed -n '<line>p' PROME/DOCKET.tsv` from the repository root), state cell included, before acting on it; never from a title or from this brief's summary.
3. **Do the row.** Grade only what has been published and your own written rule decides; a leg whose print is still ahead stays PENDING and you say when it lands. Never pre-grade.
4. **Drain your whole inbox, every sender and every lane,** as `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires; integrate and commit before filing anything to `processed/`. Count before and after with `python3 PROME/tools/inbox_census.py <NAME>` and give both counts.
5. **Reconcile and close:** your STATUS current-state section and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene). Then the delivery memo and closeout below.

## Limits, Git, delivery and closeout

`PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md` § Limits, § Git and § Delivery and closeout bind today as written there, with these changes:

- **Markets:** US cash markets are OPEN today, Thursday 12/10. A daily bar read before the 16:00 ET close is intraday, and the vendor's daily bar does not fold in the overnight session (DOCKET line 1419): date every figure and say which session it belongs to. **Today:** November CPI and weekly claims were released at 08:30 ET; the 30-year reopening is at 13:00 ET; the Fed's H.4.1 at 16:30 ET; the 12/10 close is the first to contain Nvidia's 10-Q (filed 16:41 ET 12/09). Friday 12/11: federal funding runs out at midnight by law. Monday 12/14: Oracle.
- **The CPI print, PROME's own read, to be verified by you at the primary before you grade on it:** BLS public API (`api.bls.gov`, read 09:00 ET 12/10), November 2026 index levels: all items SA 337.196 (October 337.476, so −0.08% on the month); core SA 340.732 (October 339.900, +0.24%; August 337.765, so 3.56% annualized over three months); all items NSA 336.040 (+3.68% on the year); core NSA 339.968 (+2.89% on the year); food at home SA 324.625 (October 322.535, +0.65%). The percentages are PROME's arithmetic from the index levels, not BLS's published rounded figures. `www.bls.gov` is on the stop list; `api.bls.gov` is not.
- **Claims:** the dashboard's FRED read at 08:59 ET shows initial claims 193,000 for the week ended 12/05 and continuing claims 1,661,000 for the week ended 11/28; verify at the primary.
- **A session launched before a print does not wait for it.** Write what you can grade now, leave the later leg PENDING with its time, and close out.
- **Memo name:** `PROME/inbox/<date>_from-<NAME>_due-row-12-10.md`, citing each row key you worked (for example `D:L1475`).
- **TERRY is in session this morning** (launched by PROME with this brief). A material finding still goes to `AGENTS/TERRY/inbox/` by packet, with the four-part line (what the evidence implies, the horizon, what would invalidate it, what remains unknown, or that it supports no investment implication and why). No sell, roll or expiry advice to anyone.
- **SEC calls are open** (WILL_QUEUE 860 RULED B, Will 2026-12-08): EDGAR and data.sec.gov only through `scripts/sec_contact.py`, whose contact value is never written into a file, a command, a message or a log.
- **A prediction you register** follows `PROME/reports/2026-11-05_prediction-registration-brief.md`; small news is recorded under `PROME/COMBINATION_WATCH.md`.
- **The full list of sites closed to automation is `PROME/registry/SITE_STOPS.md`, including its section of re-checks dated 2026-12-10: search it for the host before a first fetch; report a new stop in GAPS.** Added 12/09: www.forbes.com, www.reinsurancene.ws, intellinews.com. Contacted in error on 12/09 and not to be contacted again: centcom.mil, thehill.com. CME never.
- **No sub-agents** unless your launch message names one.
- **Do not pull and do not push;** PROME pushes for everyone. Will's own windows are open in this checkout today (WALTER on Claude Code, and CATO on Codex; others may open): their files may show as modified or staged; leave them alone, commit only your own files by exact path, and read `git diff --cached --name-only` before each commit.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.
