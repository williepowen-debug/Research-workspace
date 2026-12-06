# Catch-up session brief: the fleet as of Saturday night (2026-12-05)

**Written:** 2026-12-05 21:39 ET (`date`), PROME session `6b63fab7`, context `47292ba5` (peer name prome-ba, desktop).
**Authority:** Will in PROME's chat 2026-12-05 21:36 ET (prompt clock), verbatim: "Okay lets get the system caught up as of Saturday night". Scope, PROME's reading, told to Will in the same chat before the first launch: every roster desk with unread mail that is not already open in one of Will's own windows (WALTER, KREW, QUBE are his; BRENT is already running tonight), one bounded session each, Opus. Form and lessons carried from `PROME/reports/2026-11-29_dark-desk-catchup/`.

This file is the common part of every launch brief. The launch message adds your desk's own lines. Where the two differ, the launch message governs.

## The task: one bounded catch-up session

1. **Boot as your own charter says.** Read your instruction files with the bounded reader, as the desk definition requires.
2. **Drain your whole inbox, every sender and every lane,** logged as WALTER's `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` requires; integrate into your canonical state and commit before filing anything to `processed/`. Count it before and after with `python3 PROME/tools/inbox_census.py <NAME>` from the repository root and give both counts in your memo. The census counts files only and may include standing scaffold files (a README, a `.gitkeep`): say so if yours does.
3. **Bring your current-state surfaces up to date with what has been published since your last session.** Read the primary sources for your own instruments and releases; prices come from `FORGE/tools/market-data/fetch.py`, never from a STATUS file. US cash markets last traded Friday 2026-12-04 and are closed Saturday 12/05 and Sunday 12/06; futures reopen Sunday 18:00 ET. Date every figure and say which session a price belongs to. A vendor daily bar is not an exchange settle: say which you have.
4. **Look ahead one week.** Check your own dated rows and predictions due through about 12/14 (your DOCKET rows are named in the launch message by line number; read each row at its line with `sed -n '<line>p' PROME/DOCKET.tsv` before acting on it, never from a title). State what is armed and what each print would mean. A row on which you are only named, not the owner, is there for your awareness: do the part that is yours, if any.
5. **Reconcile and close.** Your STATUS current-state section, your NEXUS brief if you keep one, and your own ledgers agree with what you now believe (root `CLAUDE.md` § Data Hygiene, current-state reconciliation). Then the delivery memo and closeout below.

## Limits

- **Grades:** grade a row only when its data has been published and your own written rule decides it. A row whose print is still ahead stays PENDING; say when it lands. Never pre-grade. A row whose data IS already published (a window that ended Friday, a release already out) is graded now.
- **Rulings waiting for you:** a Will ruling relayed in your inbox is encoded only after you verify his words at the committed ruling record or WILL_QUEUE row the packet names. A relayed word alone clears nothing.
- **No change** to a threshold, gate letter, band, score rule, instrument or consequence beyond an already-ruled encode. No trade proposal. No new study, recurring report or new direction. If the evidence forces one of these, stop short of it, say which item forced it, and return it to PROME in the memo.
- **Material findings go to TERRY for a tradeability read**, by packet into `AGENTS/TERRY/inbox/`, unasked (TERRY runs last tonight and reads them). A finding sent for a trade assessment says, in your own words, what the evidence implies, over what horizon, what would invalidate that reading and what remains unknown; or that it supports no investment implication, and why. No sell, roll or expiry advice to anyone.
- **Forward view on material findings only** (Will 2026-11-19): what you expect, why, the meaningful alternative, the horizon and what would change your mind. Odds where they help. No quota. A prediction you register follows `PROME/reports/2026-11-05_prediction-registration-brief.md`.
- **Small news is recorded** even when it moves nothing (Will 2026-11-05; `PROME/COMBINATION_WATCH.md`). Logging is not scoring.
- **Blocked sites (root `CLAUDE.md` § Data Hygiene, WQ-847 B):** a site that shows a CAPTCHA, a bot challenge or a block page, or refuses the browser-style client name, is a stop: use another source and name the site in GAPS so PROME can tell Will. Known stops, do not contact: CME (never), opec.org, saudiexchange.sa, the Baker Hughes rig count site, ukmto.org, centcom.mil, futunn.com, freemalaysiatoday.com, and any site your own records list. Never change an identity string again, rotate an address or use a proxy. Will's name and email never go in a client string.
- **Quartr:** never call it; there is no subscription. No paid data of any kind.
- **Do not wait for a scheduled print.** Close out and report the armed state.
- **No sub-agents** (memory on this machine is limited tonight).
- **One session, bounded.** If the backlog is too large to finish well, do the position-facing and dated items first and list what is left.
- **Clocks:** never type a time from memory; take it from `date` in the same command as the stamp.

## Git, tonight

- Several desks are working in this one checkout at the same time, and three of Will's own windows are open. Commit only your own files, by exact path, as the desk definition says. Never stage a directory; never `git add -A`, reset, stash or amend. Read `git diff --cached --name-only` before each commit and `git show --stat HEAD` after it. Write commit messages through a quoted heredoc to a message file so dollar figures do not expand.
- **Do not pull and do not push.** PROME pushes once for everyone after each wave. A commit that exists locally is enough for your receipt; give its sha.
- `AGENTS/DAEDALUS/runs/GATE_LOG.tsv` is modified in the working tree and belongs to DAEDALUS: leave it alone.
- Do not touch a file another desk is editing. A packet you author into another desk's inbox is yours to commit (carve-out ①), recipient named in the subject.
- Commit subjects lead `<DESK> (orch): ...`, 100 characters or fewer.

## Delivery and closeout

1. A dated memo at `PROME/inbox/<date>_from-<NAME>_catch-up.md` (the date `date` prints when you write it; `PROME/inbox/` is at the repository root, never `AGENTS/PROME/`), committed by you, ending with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (ten lines at most). It leads with what changed in your read since your last session and what it means, in plain words, with dates and sources; then the inbox counts, the grades made, the rows still armed with their dates, anything Will must decide, and anything in this brief or the launch message that turned out to be wrong.
2. A message to PROME holding only the COMPLETION block and your commit shas.
3. **Then close out as your own charter requires and say so in that same final message:** nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask; no second ask will come unless PROME has a question. The one departure from your charter's closeout: skip its push step (PROME pushes).
