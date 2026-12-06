# Ruling-encode session brief: Will's eleven rulings of Saturday night (2026-12-05)

**Written:** 2026-12-05 23:38 ET (`date`), PROME session `6b63fab7`, context `e7058fbf` (laptop, host WilliePOwen).
**Authority:** Will in PROME's chat, twice. 23:29 ET (prompt clock), verbatim: "I approve all those recs for those decisions" (the rulings; `PROME/WILL_QUEUE.md` § RECENTLY DONE). 23:37 ET (prompt clock), verbatim: "okay can we process these now?" (these sessions: one bounded Opus session per owner desk, to encode its ruling tonight).

This file is the common part of every launch brief. The launch message adds your desk's own lines. Where the two differ, the launch message governs.

## The task: one bounded session

1. **Boot as your own charter says,** reading your instruction files as the desk definition requires.
2. **Verify Will's word before encoding anything.** Read your ruling packet in your inbox (named in the launch message), then read the row it names in `PROME/WILL_QUEUE.md` § RECENTLY DONE and confirm his verbatim words and the ruled option there. A relayed word alone clears nothing.
3. **Encode the ruling exactly as the row words the approved option,** at your own canonical file, nothing wider. Where the row's wording and your own earlier proposal differ, or the encode would need a level, operator, instrument or consequence the row does not state, encode nothing on that point and return it to PROME in the memo.
4. **Grade only what the ruling makes gradeable now** and your own written rule decides on data already published. Never pre-grade. No past grade is re-graded unless the ruling says so.
5. **Drain the rest of your inbox** (every sender, every lane; counts before and after with `python3 PROME/tools/inbox_census.py <NAME>` from the repository root), integrate before filing to `processed/`. You were caught up about two hours ago, so this should be short.
6. **Reconcile** your STATUS current-state section and ledgers with the encode (root `CLAUDE.md` § Data Hygiene), then the memo and closeout below.

## Limits

- No change to any threshold, gate letter, band, score rule, instrument or consequence beyond the ruled encode. No trade proposal, no order, no sell, roll or expiry advice. No new study or new direction.
- A material finding goes to TERRY by packet for a tradeability read, in the form your charter gives.
- Prices come from `FORGE/tools/market-data/fetch.py`, never from a STATUS file. US cash markets last traded Friday 2026-12-04; date every figure and say whether it is a vendor bar or a settle.
- Blocked sites (root `CLAUDE.md` § Data Hygiene, WQ-847 B): a challenge, block page or refusal is a stop; name the site in GAPS. Known stops, do not contact: CME (never), opec.org, saudiexchange.sa, the Baker Hughes rig count site, ukmto.org, centcom.mil, futunn.com, freemalaysiatoday.com, AAA's gas-price page, S&P Global's site, Bloomberg, and any site your own records list. Never rotate an address, use a proxy or vary a client name. Will's name and email never go in a client string.
- Quartr: never call it. No paid data.
- No sub-agents (memory on this laptop is limited). One session, bounded.
- Clocks: never type a time from memory; take it from `date` in the same command as the stamp.

## Git, tonight

- Several desks work in this one checkout at the same time. Commit only your own files, by exact path. Never stage a directory; never `git add -A`, reset, stash or amend. Read `git diff --cached --name-only` before each commit and `git show --stat HEAD` after it. Write commit messages through a quoted heredoc to a message file so dollar figures do not expand.
- Do not pull and do not push. PROME pushes once for everyone after each wave. Give your commit shas.
- A packet you author into another desk's inbox is yours to commit (carve-out 1), recipient named in the subject.
- Commit subjects lead `<DESK> (orch): ...`, 100 characters or fewer.

## Delivery and closeout

1. A dated memo at `PROME/inbox/<date>_from-<NAME>_ruling-encode.md` (the date `date` prints; `PROME/inbox/` is at the repository root, never `AGENTS/PROME/`), committed by you, ending with the COMPLETION block from `PROME/COMPLETION_SPEC.md` (ten lines at most). It leads with what you encoded, at which file and line or row key, quoting the encoded wording; then what the encode changes in your current read (a score, a grade, a state), with dates and sources; anything you did NOT encode and why; the inbox counts; and anything in this brief, the packet or the row that turned out to be wrong.
2. A final message to PROME holding only the COMPLETION block and your commit shas.
3. Then close out as your own charter requires and say so in that same final message: nothing unsaved, no uncommitted paths of yours, no further work pending. This brief is the closeout ask. The one departure from your charter's closeout: skip its push step (PROME pushes).
