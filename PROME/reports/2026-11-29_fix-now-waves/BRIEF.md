# Fix-now session brief (2026-11-29): work your reader-sweep list

**Written:** 2026-11-29 13:30 ET, PROME prome-9b (context 3f5af51d, desktop).
**Authority:** Will in PROME's chat 2026-11-29: 12:32 ET, verbatim "okay I would like you to spawn readers to go through agents looking for unfinished tasks or old data that should be addressed"; 13:20 ET, verbatim "Lets come up with a plan to fix now.  We will spawn agentys in waves to address"; 13:29 ET, to the plan PROME showed him, verbatim "go". Plan: `PROME/plans/2026-11-29_fix-now-waves-PLAN.md`.

This file is the common part of every launch brief. The launch message adds your desk's own lines. Where the two differ, the launch message governs.

## The task: one bounded session

1. **Boot as your own charter says.** Read your instruction files with the bounded reader, as the desk definition requires.
2. **Drain your whole inbox, every sender and every lane,** logged as WALTER's `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires. Count it before and after with `python3 PROME/tools/inbox_census.py <NAME>` from the repository root, and give both counts in your memo.
3. **Work your list.** It is the packet `AGENTS/<NAME>/inbox/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`: rows a read-only reader found in your files today, ranked A, B, C. Take A first, then B, then any C that costs a few minutes. The reader can be wrong: check each row at your own file before acting. For each row decide one of:
   - **FIXED**: say what you changed and where.
   - **NOT A DEFECT**: one line why (for example, no newer release exists, or the item is done and recorded elsewhere; say where).
   - **CANNOT FIX TODAY**: why, and the date it can be fixed.
   - **NEEDS WILL**: the fix would change a level, operator, instrument or consequence. Do not make it; write the proposed text as a draft in your memo.
4. **Reconcile and close.** Your STATUS current-state section, your NEXUS brief and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene, current-state reconciliation). Then the delivery memo and closeout below.

## How to fix each kind of row

- **An old reading under a trigger, band or score.** Refresh it from the primary source for that instrument, or from `FORGE/tools/market-data/fetch.py` for a market price, never from another STATUS file. Write the observation date beside it. US markets last traded Friday 11/27 (a half day) and are closed today, Sunday 11/29: say which session a price belongs to. Then apply your own written rule to the dated reading and record the state. If the refreshed reading changes a trigger, gate or score state under your written rule, record it, put it at the top of your memo, and send TERRY the packet described under Limits.
- **A grade that is owed.** Grade only when the data has been published and your own written rule decides it. If the print is still ahead, the row stays PENDING with its date; that is NOT A DEFECT.
- **Two of your files disagree.** Correct the wrong one; the fresher primary-sourced line wins. Replace the obsolete sentence; do not leave both.
- **A position table in your files** (TRADE, POSITIONS or similar). Do not re-copy positions. Put this banner at the top of the table: `FROZEN 2026-11-29 — not maintained; the position record is FORGE/STATUS.md (position truth is Will's broker). Do not cite these rows as current.` Leave the rows as history. Never infer what happened to an expired or missing line, and write no expiry reminder or sell-or-roll note (`USER.md`). A gate or exit rule attached to a row keeps its text and its state exactly as your own gate record has it.
- **A ruling by Will recorded as not yet encoded.** Encode it exactly as the ruling packet in your inbox says, nothing more, and record his ruling with its date on the row.

## Limits

- **No change** to a threshold, gate letter, band, score rule, instrument or consequence beyond encoding a ruling Will has already given. No trade proposal. No new study, recurring report, checker or new direction.
- **Material findings go to TERRY for a tradeability read**, by packet into `AGENTS/TERRY/inbox/`, unasked. A finding sent for a trade assessment says, in the sender's own words, what the evidence implies, over what horizon, what would invalidate that reading, and what remains unknown; or that it supports no investment implication, and why.
- **Blocked sites:** a site that challenges or refuses automated access is unusable. Stop, use another source, name it in GAPS. Never change an identity string, rotate an address or use a proxy. cmegroup.com refuses this machine.
- **Quartr:** never call it; there is no subscription.
- **Do not wait for a scheduled print.** Close out and report the armed state.
- **One session, bounded.** If the list is too long to finish well, do the A rows and the position-facing rows first and name what is left.

## Git, today

- Several desks are working in this one checkout at the same time. Commit only your own files, by exact path, as the desk definition says. Never stage a directory.
- **Do not pull and do not push.** PROME pushes once for everyone after the wave. A commit that exists locally is enough for your receipt; give its sha.
- Do not touch a file another desk is editing. A packet you author into another desk's inbox is yours to commit (carve-out ①), recipient named in the subject.

## Delivery and closeout

1. A dated memo at `PROME/inbox/2026-11-29_from-<NAME>_fix-now.md`, committed by you. It leads with anything that changed a trigger, gate, score or grade and what that means, in plain words with dates and sources. Then one table: every row of your list with its rank, your decision (FIXED / NOT A DEFECT / CANNOT FIX TODAY / NEEDS WILL) and one line. Then the inbox counts, and anything in this brief, the launch message or the reader's list that turned out to be wrong. It ends with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (ten lines at most).
2. A message to PROME holding only the COMPLETION block and your commit shas.
3. **Then close out as your own charter requires and say so in that same final message:** nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask; no second ask will come unless PROME has a question.
