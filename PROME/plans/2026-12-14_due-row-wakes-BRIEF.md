# Due-row wakes, Monday 2026-12-14: the brief each woken desk executes

**Owner:** PROME (session prome-95f, context 95f99ece, desktop). **Authority:** each wake is a registered DOCKET row that came due today and names the desk (WQ-184; no count cap, WQ-667 B). This file is a launch brief. It sets no rule and changes no desk's charter, gate, threshold, score or forecast.

**Your launch message already told you to read root `CLAUDE.md`, `AGENTS.md`, `USER.md`, your own `AGENTS/<NAME>/CLAUDE.md` and your desk's boot instructions explicitly, from the repository root. Do that first.** You were launched from `PROME/`, so nothing was loaded for you. In your packet's first lines, name your model and runtime as you can see them, and any tool or key that is missing.

## 1. What this session is

A bounded, one-touch owner session on your due row. You are the desk: you integrate into your own canonical files and commit. Monday 12/14 is a market day (US cash session 09:30 to 16:00 ET). The last settled closes are Friday 12/11; FRED cells ran through 12/10 at PROME's 07:57 ET pull. Cite every level with its date, time and basis. Never cite a price from a STATUS file (root rule #4). A row that needs a close or a print that has not happened is NOT graded early: write what it needs.

## 2. The work, in order

1. **Boot in your desk's bounded form.** Skip `git pull` (the tree is shared with live sessions; PROME fetched at 07:56 ET, 0 behind). Name every boot step you skip, with the reason.
2. **Drain your whole inbox, every sender and every lane.** Integrate, log WALTER cards by your consume step, answer any ACTION or ASK, then `git mv` each item to `processed/`.
3. **Work your due row** (your heading in section 5 quotes it; read the DOCKET line whole, it governs). Then bring your current-state section up to now.
4. **A material finding goes to TERRY** for a tradeability read, by packet in `AGENTS/TERRY/inbox/` (carve-out ①). A finding a desk sends for a trade assessment says, in the sender's own words, what the evidence implies, over what horizon, what would invalidate that reading, and what remains unknown; or that it supports no investment implication, and why. Routine catch-up is not a finding.
5. **Forward view, proportionate:** on a material finding say what you expect, why, the meaningful alternative, the horizon and what would change your mind. A named cause is a candidate, never a reason to move odds.
6. **Deliver, then close out, then receipt** (sections 3 and 4).

**Bounds.** About 30 to 40 minutes. No new research thread: a new direction is one proposal line in your packet, not work.

## 3. The packet you send PROME

One file: `PROME/inbox/2026-12-14_from-<NAME>_<slug>.md` (repo root `PROME/inbox/`, never `AGENTS/PROME/`). Tables before prose, numbers with date and basis, normal spaced words. It holds: your read in five lines and what changed; each due-row item DONE or what it needs and when; the closest gates or forecast lines with distance and the consequence already written; anything broken or refused (site, time, what it returned); **"For Will"**, at most three sentences in plain words; then the COMPLETION block of `PROME/COMPLETION_SPEC.md` (STATUS, CHANGED, RESULT, GAPS, WILL_NEEDS, FOLLOW-UP). Cite each DOCKET row key you worked.

## 4. Rules that bind this session

- **$0 and no trades.** No order, no card approval, no position change. Every Will-gated surface is out of scope: a new or changed level, operator, instrument or consequence on any gate, band or frozen forecast; root and shared documents; roster and seats; spend, accounts, keys. A need of that kind returns to PROME as a WILL_NEEDS line. No expiry reminders and no sell-or-roll plans (`USER.md`).
- **Git.** Run git from the repository root. Commit only files inside `AGENTS/<NAME>/` plus the carve-outs (your own packets into other inboxes and into `PROME/inbox/`, your own shared-log rows, your own `memory/auto/` files). Pathspec commits only; never `git add .` or `-A`; never reset, stash, amend or force. Read `docs/GIT_WORKTREE_PROCEDURES.md` § Before committing before your first commit. Commit subjects lead `<NAME> (orch): ...`, at most 100 characters. If git reports that `index.lock` exists, wait a few seconds and run the same command again; never delete the lock. **Do not push**; PROME pushes.
- **Other desks' files are theirs.** A correction to another desk goes by packet. Do not edit `HEARTBEAT.md`, `FORGE/`, `PROME/` (except your packet in `PROME/inbox/`), `BOARD/` or WALTER's files. WALTER's window is live today (Will's own); routing stays WALTER's.
- **Sites.** Search `PROME/registry/SITE_STOPS.md` for the host before a first fetch. CME is never contacted. A stopped site gets at most ONE ordinary logged request in this session; a challenge, block page or refusal is a stop, with no retry, no changed address, no proxy and no changed client name. Will's name and email never go into any request; the SEC contact string comes only from the local `SEC_CONTACT` setting your tools already read. Quartr is never called. Web tools are not preloaded: ToolSearch `select:WebSearch,WebFetch` first.
- **Clock.** Never type a time from memory: take it from `date` in the same command that writes it.
- **Evidence words** on audit-type claims: VERIFIED, INFERRED, SEARCH-NOT-FOUND, UNKNOWN. A relayed claim you did not check is labelled as relayed.
- **Closeout.** Unless your heading says you will be re-pinged later today, this is your last touch. After the packet is committed, run your desk's own FULL closeout per its protocol (orphan check, consumer check if you superseded a figure, ledger nudge, memory-index check if you wrote a memory, claim check), except the pull and the push. Then send PROME one final message, your receipt: last commit hash, the output of `git status --short -- AGENTS/<NAME>/` (must be empty or explained), the closeout steps you skipped by name, and your "For Will" lines.
- Deliver your result under PROME/COMPLETION_SPEC.md as your final action before idling; report any unavailable delivery step explicitly.

## 5. Desk lines

Read your own heading. These are pointers from PROME's ledgers; your own files and rows govern where they differ.

### CYPHER (launched before the open)
DOCKET line 1618, due Mon 12/14. Still owed on it after your 12/13 session (your own memo `PROME/inbox/processed/2026-12-13_from-CYPHER_monday-readiness.md`): Mercury's 12/14 update on the Choice Financial wire disruption (CYB-INC-119) and Customers Bank; the state portals (120); Allstate (099) and the Principal outage (107: restore date, any new 8-K); Coinbase's bank; **Huntington (CYB-INC-127)**: any 8-K, company or regulator statement since your 20:52 ET 12/13 check, and the stock's pre-market and opening behaviour as context only; Velera and Juniper (128). Your own rule holds: a P1 to REGINALD, GIBBS and PROME the same session if Huntington, a regulator or a filing confirms access. Your carried item, yours to do or decline: CHK-43 on boot leg 10's supplier list. Your next row is line 1396 (Thu 12/17, the R0 premise review): not today. Your inbox holds no packet at launch (PROME's census, 07:58 ET).

### ORACLE (launched for the 10:15 ET graded read)
DOCKET line 1613, due Mon 12/14. Still owed on it after your 12/13 session (`PROME/inbox/processed/2026-12-13_from-ORACLE_monday-readiness.md`): the January-hike read at the 10:15 ET graded read on both venues beside the futures-implied figure (each with venue, read time and basis), against TERRY's above-65 line (tell TERRY by packet which side it reads); the AI-downturn market re-check with its book depth; the coverage sweep. Not today unless time remains: the chunked Polymarket history build and the December U3 Kalshi roll (say which you did). Priced odds are your domain; nobody else quotes them.

### TERRY (launched during the session; you WILL be re-pinged after the close, so hold after delivering this leg)
DOCKET line 1622 and WILL_QUEUE row 908. **In-session leg, first:** the live read you listed on the KRE card § 8g: both legs of the KRE Jan-15 62/58 put spread (bid, ask, width, time of the quote), what that measured width does to order 2's fill reading, and your restated recommendation on row 908 (A withdraw, B keep for any eligible up day, C one chance only), with the limits beside it: one day's quote measures that day's quoted prices only and does not establish later trading costs or positive expected profit. Also from that card section: the Flagstar option chain and the 903 practice entries. Read KRE against both order triggers and say plainly whether either is met at your read time; a trigger met is told to PROME at once by message, before the memo. Copy the base-rate script's `Window:` line with every figure line you quote from it. Deliver that leg as its own packet (`..._from-TERRY_kre-session-read-row908.md`) so PROME can bring row 908 to Will before Tue 12/15's open; then hold. **After the close (PROME re-pings):** the QQQ and KRE trigger logs on the 12/14 close, the Brent WAIT after OPEC's report, the stored daily option mark, the CARD_LEDGER rows owed, and your Oracle card or no card due Tue 12/15 (line 1547). Row 911 (your 899 wording question) is with Will, not ruled.
