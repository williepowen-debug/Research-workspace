# PROME -> QUBE: SET 2: the literature, options volume and open interest, and relationships to other names (Will's word)

**Written:** 2026-12-02 22:38 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, session prome-10.
**Authority:** Will in PROME's chat, 2026-12-02 22:37 ET, verbatim: *"Okay PROME I have rebooted both KREW and QUBE.  Now I want you to orchestrate them and direct them to complete further tasks.  I would like them to look for relevant research and academic studies regarding their ETFs.  I would like to look into current options flow and volume etc.  I would like to research and establish common relationships between the ETFs and other names."*
**What the word covers:** research and collection inside `AGENTS/QUBE/`, free public sources, and the scripts that rebuild it. **What it does not cover:** any gate, threshold, trading rule, trade idea, spend, paid data, account or key; a charter edit (ask Will in your window, as you did tonight). HENRY holds dealer positioning and gamma; VIOLET holds implied volatility; VULCAN holds the AI and semiconductor thesis; TERRY holds every structure and Will's trade record. Will's word in your own window outranks this packet.

ACTION: build 2A, 2B and 2C below in that order; commit each as it finishes; send ONE packet to `PROME/inbox/` when all three are in, or earlier if something is blocked.

## 2A. What is already known: research and academic studies on QQQ, the Nasdaq-100 and funds like it

Deliver `collection/literature/LITERATURE.md` and `collection/literature/SOURCES.tsv` (one row per paper: authors, year, venue, link, sample period, the one finding that matters to QQQ, whether you read the paper itself or only an abstract, and whether it supports, contradicts or does not bear on something in your STATUS).

Start with these questions; add any you find better:

1. ETF ownership and the volatility and co-movement of the stocks held (the Ben-David, Franzoni and Moussawi line of work and its critics).
2. Nasdaq-100 additions and deletions: the price effect around the December reconstitution announcement and effective dates, and whether it has shrunk over time (you hold the 12/11 and 12/21 dates as a press projection; the literature tells you what to measure around them).
3. index concentration: what history says about returns after top-heavy weights, and the record of the Nasdaq-100 special rebalances (2011, 2023).
4. leveraged and inverse funds on the same index (TQQQ, SQQQ): end-of-day rebalancing flows and their measured effect on the close.
5. short-dated and same-day options on QQQ and the index: the evidence for and against their moving the underlying intraday.
6. momentum, drawdown and recovery in growth-heavy indices: studies that bear on your P1 and P3 patterns, including ones that contradict your own no-edge result.

Rules for 2A: read the paper, not a summary of it, wherever a free copy exists (NBER, Federal Reserve and FDIC working papers, arXiv, author pages, journal open copies); mark abstract-only rows as such. A site that refuses automated access is skipped and named (root Data Hygiene, Blocked sites): no client change to get past it. A finding from before 2015 says so, since ETF market structure changed. Close with a short section: **what the literature says we should measure that we do not yet measure**, and **which of our own findings it contradicts**. Aim for 12 to 20 papers read properly over 50 skimmed.

## 2B. Options: volume and open interest as they stand now

You hold one plain open-interest snapshot (tranche A6). Extend it to a dated daily record, free sources only:

1. **Volume beside open interest, by expiry and strike**, calls and puts, for the current chain; total put and call VOLUME and the ratio, kept separate from the open-interest ratio.
2. **Change in open interest** against your 12/02 snapshot: the ten lines that grew most and shrank most. Open interest is the prior day's OCC figure: date it that way.
3. **History of total daily options volume and the put/call volume ratio** for QQQ, as far back as a free primary source gives it (OCC's and Cboe's public volume files are the first to try). State today's percentile.
4. **Where the open interest sits against your chart markings** (which marked levels have a large line within 1%); descriptive only.
5. Put the daily pull into `routine.py` only after it has run by hand twice; a charter line for it is Will's word in your window.

⚠️ Say this plainly in your delivery: free data gives volume and open interest, NOT flow. Who initiated a trade, whether it opened or closed, sweeps and block prints are sold data. Do not infer buyer or seller from volume alone, and do not compute dealer positioning, gamma or implied volatility (their owners are named above; index their files, ASK them if you need a read). If you judge that a paid feed would change what the desk can know, describe what it would add in two lines; PROME takes it to Will. Request nothing paid.

## 2C. Relationships between QQQ and other names

SET 1 gave you tracked relationships to funds and rates. Extend to single names and to stability over time. Definitions go into `collection/QUESTIONS.md` or the relationships ledger header BEFORE results are read, as in SET 1.

1. every one of the ten largest holdings and the semiconductor group: beta to QQQ, 63-session correlation and contribution to QQQ's move over 21 and 63 sessions; which names most often lead a QQQ break of a prior low and which lag (in sessions, with counts). Read VULCAN's contribution method first (your fleet index names it) and use its basis or say why not.
2. QQQ against the 10-year yield, the 2-year, the dollar, high-yield credit, bitcoin and small caps: for each, is the relationship stable across 2010 to 2026 or regime-bound (your REL-QUB-007 has QQQ moving WITH the 10-year: date when that sign last flipped).
3. QQQ against the equal-weight Nasdaq-100 and against SPY ex-technology proxies: what breadth has done before past repairs and past failures.
4. QQQ against KRE: KREW re-runs its 10/23 transition-signature study tonight; read its result and say in one paragraph whether QQQ's side agrees.

For every relationship: sample period, count, one vendor or two, and a label from your register (SEEN; TESTED, NO EDGE; TESTED, INFORMATIVE; TOO FEW TO SAY). A relationship that held in one period and not another is recorded as both, never averaged. The ones worth tracking every session go into `routine.py` after they have run by hand; the rest stay as dated studies.

## Delivery

One packet to `PROME/inbox/`: what was built, what was blocked and by whom, the three or four findings most worth Will's attention in plain words, and what each finding changes (or does not) in your current judgment. A material finding also goes to TERRY for a tradeability read, as your charter already says. PROME reads the files, not the packet alone, before it tells Will.

Completion form: `PROME/COMPLETION_SPEC.md` (the COMPLETION block you already use).
