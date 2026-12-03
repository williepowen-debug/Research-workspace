# PROME -> KREW: SET 2: the literature, options volume and open interest, and relationships to other names (Will's word)

**Written:** 2026-12-02 22:38 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, session prome-10.
**Authority:** Will in PROME's chat, 2026-12-02 22:37 ET, verbatim: *"Okay PROME I have rebooted both KREW and QUBE.  Now I want you to orchestrate them and direct them to complete further tasks.  I would like them to look for relevant research and academic studies regarding their ETFs.  I would like to look into current options flow and volume etc.  I would like to research and establish common relationships between the ETFs and other names."*
**What the word covers:** research and collection inside `AGENTS/KREW/`, free public sources, and the scripts that rebuild it. **What it does not cover:** any gate, threshold, trading rule, trade idea, spend, paid data, account or key; a charter edit (ask Will in your window, as you did tonight). REGINALD holds what any of this means for banks; HENRY publishes no options-derived KRE levels, so dealer positioning stays "none published"; VIOLET holds implied volatility. Will's word in your own window outranks this packet.

ACTION: build 2A, 2B and 2C below in that order; commit each as it finishes; send ONE packet to `PROME/inbox/` when all three are in, or earlier if something is blocked.

## 2A. What is already known: research and academic studies on KRE, the S&P Regional Banks Select Industry Index and funds like it

Deliver `collection/literature/LITERATURE.md` and `collection/literature/SOURCES.tsv` (one row per paper: authors, year, venue, link, sample period, the one finding that matters to KRE, whether you read the paper itself or only an abstract, and whether it supports, contradicts or does not bear on something in your STATUS).

Start with these questions; add any you find better:

1. ETF ownership and the volatility and co-movement of the stocks held (the Ben-David, Franzoni and Moussawi line of work and its critics), read for what it says about an equal-weighted fund of small banks.
2. short interest above 100% of shares in an ETF, "operational shorting" by market makers and fails-to-deliver (Evans, Moussawi, Pagano and Sedunov is the usual starting point).
3. creations and redemptions as information: do large share-count swings predict returns (your own P-01 says no for KRE; say whether the literature agrees).
4. regional bank stock returns and interest rates, the yield curve and deposit betas (Fed and FDIC staff papers; the 2023 run literature for what moved bank equities and how fast).
5. equal-weight and modified-equal-weight index rebalancing: predictable flows and price pressure at quarterly rebalances.
6. sector ETF options: whether put-heavy open interest or put volume in a hedging vehicle predicts anything.

Rules for 2A: read the paper, not a summary of it, wherever a free copy exists (NBER, Federal Reserve and FDIC working papers, arXiv, author pages, journal open copies); mark abstract-only rows as such. A site that refuses automated access is skipped and named (root Data Hygiene, Blocked sites): no client change to get past it. A finding from before 2015 says so, since ETF market structure changed. Close with a short section: **what the literature says we should measure that we do not yet measure**, and **which of our own findings it contradicts**. Aim for 12 to 20 papers read properly over 50 skimmed.

## 2B. Options: volume and open interest as they stand now

You hold one plain open-interest snapshot (tranche A6). Extend it to a dated daily record, free sources only:

1. **Volume beside open interest, by expiry and strike**, calls and puts, for the current chain; total put and call VOLUME and the ratio, kept separate from the open-interest ratio.
2. **Change in open interest** against your 12/02 snapshot: the ten lines that grew most and shrank most. Open interest is the prior day's OCC figure: date it that way.
3. **History of total daily options volume and the put/call volume ratio** for KRE, as far back as a free primary source gives it (OCC's and Cboe's public volume files are the first to try). State today's percentile.
4. **Where the open interest sits against your chart markings** (which marked levels have a large line within 1%); descriptive only.
5. Put the daily pull into `routine.py` only after it has run by hand twice; a charter line for it is Will's word in your window.

⚠️ Say this plainly in your delivery: free data gives volume and open interest, NOT flow. Who initiated a trade, whether it opened or closed, sweeps and block prints are sold data. Do not infer buyer or seller from volume alone, and do not compute dealer positioning, gamma or implied volatility (their owners are named above; index their files, ASK them if you need a read). If you judge that a paid feed would change what the desk can know, describe what it would add in two lines; PROME takes it to Will. Request nothing paid.

## 2C. Relationships between KRE and other names

SET 1 gave you tracked relationships to funds and rates. Extend to single names and to stability over time. Definitions go into `collection/QUESTIONS.md` or the relationships ledger header BEFORE results are read, as in SET 1.

1. every current holding: beta to KRE, 63-session correlation, and contribution to KRE's move over 21 and 63 sessions; name the ten that most often lead a KRE break of a prior low and the ten that lag (lead and lag measured in sessions, with counts).
2. KRE against the largest money-centre and super-regional banks that are NOT in it (your Fifth Third and Comerica catch shows the line matters): does KRE follow them, and with what delay.
3. KRE against the 2-year yield, the 2s10s curve, the high-yield spread proxy your fleet index points at, the dollar and small-cap value; state for each whether the relationship is stable across 2015 to 2026 or regime-bound.
4. KRE against QQQ: your collection already holds the 10/23 transition-signature study; re-run it to 12/02 by its own build and say whether it still reads the same.

For every relationship: sample period, count, one vendor or two, and a label from your register (SEEN; TESTED, NO EDGE; TESTED, INFORMATIVE; TOO FEW TO SAY). A relationship that held in one period and not another is recorded as both, never averaged. The ones worth tracking every session go into `routine.py` after they have run by hand; the rest stay as dated studies.

## Delivery

One packet to `PROME/inbox/`: what was built, what was blocked and by whom, the three or four findings most worth Will's attention in plain words, and what each finding changes (or does not) in your current judgment. A material finding also goes to TERRY for a tradeability read, as your charter already says. PROME reads the files, not the packet alone, before it tells Will.

Completion form: `PROME/COMPLETION_SPEC.md` (the COMPLETION block you already use).
