# Catch-up session brief: desks dark two days or more (2026-11-29)

**Written:** 2026-11-29 01:12 ET (`date`), PROME context `892a1de5` (prome-e3, desktop).
**Authority:** Will in PROME's chat 2026-11-29 01:07 ET, verbatim: "I would like you to work on orchestrating all desks that have been dark for 3/4+ days and getting them caught up to live with new/recent data.  Can you do this autonomously?" Scope, answered by him at 01:11 ET: "All fifteen" (ZHAO, WATT, SAM, ISHM, MARCO, FERT, CRUISE, BOND, CREED, then SHADE, RED, HANS, LABOR, CARL, BROCK). Laptop, answered by him at 01:11 ET: "Laptop is clear, launch".

This file is the common part of every launch brief. The launch message adds your desk's own lines. Where the two differ, the launch message governs.

## The task: one bounded catch-up session

1. **Boot as your own charter says.** Read your instruction files with the bounded reader, as the desk definition requires.
2. **Drain your whole inbox, every sender and every lane,** logged as WALTER's `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires. Count it before and after with `python3 PROME/tools/inbox_census.py <NAME>` from the repository root, and give both counts in your memo.
3. **Bring your current-state surfaces up to date with what has been published since your last session.** Read the primary sources for your own instruments and releases; live prices come from `FORGE/tools/market-data/fetch.py`, never from a STATUS file. US markets last traded Friday 11/27 (half day) and are closed today, Sunday 11/29: date every figure, and say which session a price belongs to.
4. **Look ahead one week.** Check your own dated rows and predictions due through about 12/07 (your DOCKET rows are named in the launch message; read each row at its line in `PROME/DOCKET.tsv` before acting on it, never from the title). State what is armed and what each print would mean.
5. **Reconcile and close.** Your STATUS current-state section, your NEXUS brief and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene, current-state reconciliation). Then the delivery memo and closeout below.

## Limits

- **Grades:** grade a row only when its data has been published and your own written rule decides it. A row whose print is still ahead stays PENDING; say when it lands. Never pre-grade.
- **No change** to a threshold, gate letter, band, score rule, instrument or consequence. No trade proposal. No new study, recurring report or new direction. If the evidence forces one of these, stop short of it, say which item forced it, and return it to PROME in the memo.
- **Material findings go to TERRY for a tradeability read**, by packet into `AGENTS/TERRY/inbox/`, unasked. A finding sent for a trade assessment says, in the sender's own words, what the evidence implies, over what horizon, what would invalidate that reading, and what remains unknown; or that it supports no investment implication, and why.
- **Forward view on material findings only** (Will 2026-11-19): what you expect, why, the meaningful alternative, the horizon and what would change your mind. Odds where they help. No quota.
- **Small news is recorded** even when it moves nothing (Will 2026-11-05; `PROME/COMBINATION_WATCH.md`). Logging is not scoring.
- **Blocked sites:** a site that challenges or refuses automated access is unusable. Stop, use another source, name it in GAPS. Never change an identity string, rotate an address or use a proxy.
- **Quartr:** never call it; there is no subscription.
- **Do not wait for a scheduled print.** Close out and report the armed state.
- **One session, bounded.** If the backlog is too large to finish well, do the position-facing and dated items first and list what is left.

## Git, tonight

- Several desks are working in this one checkout at the same time. Commit only your own files, by exact path, as the desk definition says. Never stage a directory.
- **Do not pull and do not push.** PROME pushes once for everyone after the wave. A commit that exists locally is enough for your receipt; give its sha.
- Do not touch a file another desk is editing. A packet you author into another desk's inbox is yours to commit (carve-out ①), recipient named in the subject.

## Delivery and closeout

1. A dated memo at `PROME/inbox/2026-11-29_from-<NAME>_catch-up.md`, committed by you, ending with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (ten lines at most). It leads with what changed in your read since your last session and what it means, in plain words, with dates and sources; then the inbox counts, the grades made, the rows still armed with their dates, and anything in this brief or the launch message that turned out to be wrong.
2. A message to PROME holding only the COMPLETION block and your commit shas.
3. **Then close out as your own charter requires and say so in that same final message:** nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask; no second ask will come unless PROME has a question.
