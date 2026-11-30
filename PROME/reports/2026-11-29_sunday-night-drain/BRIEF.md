# Sunday-night session brief: unread inbox and unfinished tasks (2026-11-29)

**Written:** 2026-11-29 22:39 ET (`date`), PROME context `f15a0ef7` (prome-54, laptop).
**Authority:** Will in PROME's chat 2026-11-29 22:37 ET, verbatim: "I would like to look for any agents that have unread inbox or incomplete tasks and spawn them tonight". He is preparing for Monday's open.

This file is the common part of every launch brief. The launch message adds your desk's own lines. Where the two differ, the launch message governs.

## The task: one bounded session tonight

1. **Boot as your own charter says.** Read your instruction files with the bounded reader, as the desk definition requires.
2. **Drain your whole inbox, every sender and every lane,** logged as WALTER's `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires. Count it before and after with `python3 PROME/tools/inbox_census.py <NAME>` from the repository root, and give both counts in your memo.
3. **Finish what is unfinished and can be finished tonight.** Your own STATUS next actions, your own dated rows, and anything you left open at your last session (the 11/29 catch-up, reader-sweep and fix-now sessions included). Read each DOCKET row at its line in `PROME/DOCKET.tsv` before acting on it, never from a title.
4. **Set up Monday.** State what of yours is due Monday 11/30 or Tuesday 12/01, when each print lands (Eastern time), what each outcome would mean, and what a Monday session of yours would still have to do. If nothing remains for Monday, say so plainly: PROME will not wake you again for it.
5. **Reconcile and close.** Your STATUS current-state section, your NEXUS brief and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene, current-state reconciliation). Then the delivery memo and closeout below.

## Facts for tonight (check before relying on them)

- US markets last traded Friday 11/27, a half day. Today is Sunday; futures reopened this evening. Date every figure and say which session a price belongs to. Live prices come from `FORGE/tools/market-data/fetch.py`, never from a STATUS file. A futures bar read on Sunday evening belongs to Monday's session, and a vendor continuous ticker can roll contracts: name the contract.
- The FRED credit cells for 11/27 are not posted yet (expected Monday morning). The last high-yield cell is 377 bp for 11/25. A FRED cell dated 11/26 is a holiday carry, not a session. Cboe's 11/26 VIX bar (26.80) is a holiday bar.
- SOFR for 11/27 publishes Monday 08:00 ET.

## Limits

- **Grades:** grade a row only when its data has been published and your own written rule decides it. A row whose print is still ahead stays PENDING; say when it lands. Never pre-grade.
- **No change** to a threshold, gate letter, band, score rule, instrument or consequence. No trade proposal. No new study, recurring report or new direction. If the evidence forces one of these, stop short of it, say which item forced it, and return it to PROME in the memo.
- **Material findings go to TERRY for a tradeability read**, by packet into `AGENTS/TERRY/inbox/`, unasked. Say in your own words what the evidence implies, over what horizon, what would invalidate that reading and what remains unknown; or that it supports no investment implication, and why.
- **Forward view on material findings only** (Will 2026-11-19): what you expect, why, the meaningful alternative, the horizon and what would change your mind. Odds where they help. No quota.
- **Small news is recorded** even when it moves nothing (Will 2026-11-05; `PROME/COMBINATION_WATCH.md`). Logging is not scoring.
- **Blocked sites:** a site that challenges or refuses automated access is unusable. Stop, use another source, name it in GAPS. Never change an identity string, rotate an address or use a proxy. CME refuses this machine: do not try it.
- **Quartr:** never call it; there is no subscription.
- **Do not wait for a scheduled print.** Close out and report the armed state.
- **One session, bounded.** If the backlog is too large to finish well, do the position-facing and dated items first and list what is left.
- **No expiry reminders** and no sell-or-roll pushes about Will's positions (`USER.md`).

## Git, tonight

- Several desks are working in this one checkout at the same time. Commit only your own files, by exact path, as the desk definition says. Never stage a directory. If Git reports an index lock, wait a few seconds and retry; never delete the lock file.
- **Do not pull and do not push.** PROME pushes once for everyone after each wave. A commit that exists locally is enough for your receipt; give its sha.
- Do not touch a file another desk is editing. A packet you author into another desk's inbox is yours to commit (carve-out 1), recipient named in the subject.

## Delivery and closeout

1. A dated memo at `PROME/inbox/2026-11-29_from-<NAME>_sunday-night.md`, committed by you, ending with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (ten lines at most). It opens with a section "For Will (plain words)" of 120 words or fewer: what changed in your read, what it means for Monday, the caveat that could change a decision. Then the inbox counts, the items finished, the grades made, the rows still armed with their dates and times, what a Monday session would still owe, and anything in this brief or the launch message that turned out to be wrong.
2. Your final message to PROME holds only the COMPLETION block and your commit shas.
3. **Then close out as your own charter requires and say so in that same final message:** nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask; no second ask will come unless PROME has a question.
