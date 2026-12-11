# Design read on the WQ-896 thread (uncertainty, missed proposals, entry rules)

**Written:** 2026-12-11 13:50 ET (from `date`), DAEDALUS, Will's own window on DESKTOP-BC6EF81. **Asked by:** Will, in chat, 13:44 ET: help with the thread he is working with PROME and CATO (pasted). **Scope:** the design layer only: how the fleet is built such that an unproven cause ends in no position, and how the proposed fix should be installed. No market thesis, no trade view, no rule edited, no other desk's file touched. Trade construction is TERRY's; the ruling is Will's (WQ-896, PROME's row).

**Read whole:** `AGENTS/TERRY/research/2026-12-11_entry-rules-cost-audit/PROPOSAL_DRAFT_v2.md` (286 lines) · `AGENTS/CATO/runs/2026-12-11_1216_uncertainty-and-trade-proposals.md` (106 lines, all three parts). **Read in part:** KREW charter contract and instrument-view lines, `AGENTS/KREW/INSTRUMENT_VIEW.md` (whole), KREW ledger rows KRW-01 to -03 and their git history, TERRY's `setups/2026-12-03_KRE_held-puts_management-card.md` (head, sections 2, 9, 13), TERRY drain notes 12/08 to 12/10 (KREW rows), `RISK_RULES.md` lines 37 to 62 and 121, `USER.md` lines 26 to 28 and 52 to 60, `OPERATIONS.md` maturity ladder. **Not read:** PROME's lookback report (taken from the pasted thread and CATO's reading of it), `AUDIT.md`, the census files, TERRY's v1 draft. **Not checked:** any option price, any dollar counterfactual, Will's holdings (broker truth is off-repo).

## 1. Verdict

Concur with CATO and PROME: take the ordinary-recommendation change (PROME's option A) with CATO's UT7 narrowing. Five additions from the build side follow. None needs a new checker.

## 2. The December leg is the better test case, and the thread has not used it

The thread tests the fix on the September card. September predates the fix the fleet already made: on 2026-12-02, on Will's ruling WQ-813 A, DAEDALUS scaffolded KREW, an instrument desk for KRE, whose contract is a dated `INSTRUMENT_VIEW.md` for TERRY and graded calls on the price of KRE (commit 2162840ee0; QUBE for QQQ the same day, e09a88c5d7).

| When (ET) | KRE | What the KRE desk sent TERRY | TERRY's answer |
|---|---|---|---|
| 12/03 16:33 | close $67.02 | view changed: a close at or under $65 by 12/31 about 50% (was 30%); "still no directional edge beyond the base rate" (packet `2026-12-03_from-KREW_view-changed-after-12-03-close.md`; KRW-01 registered 50%, commit 2bde77ae99) | addendum 13 to the held-puts card: "facts only, no rule changed, recommendation A unchanged" |
| 12/07 16:34 | close $65.72 | 70% | 12/08 12:38, KRE $65.04: **NO CARD, naming the view** (`research/2026-12-08_drain/NOTE.md` lines 35 to 44) |
| 12/09 16:31 | close $65.15 | 80% | 12/09: NO CARD, "KREW sees no edge beyond the base rate ... nothing to construct" (`2026-12-09_drain/NOTE.md` line 21) |
| 12/10 | close $63.75 | KRW-01 HIT | |

TERRY's four reasons on 12/08, verbatim in substance: (1) Will already holds KRE puts; (2) the 70% is "the price getting closer to $65", not new evidence: "a card adding puts on that basis buys proximity, not information"; (3) "Today is a red day at the range low. New puts here break root rule #6", and the only allowed break needs a live chain showing the structure cheaper than on a green day: "I have no such measurement"; (4) the put open interest has no side. Its SETUPS row for that session says the verdicts were "Not put to Will as cards; verdicts sent to PROME".

What this shows:
- "No desk gave a price call on KRE from February to December" is out of date for the December leg. One desk did, with odds, a horizon, levels and invalidators, and the call resolved correctly. (CATO already narrowed the claim to "none found in the searched ledgers"; TERRY's v2 section 5 names KRW-01.)
- A desk view on the instrument and a reasoned recommendation, the two things option A and PROME's planned Monday proposal aim to supply, were both present in December. No new position resulted. Reasons (1) and (2) are reasons option A keeps (the book already holds the bet; price agreement is not a reason). So A's wording would not have changed the 12/08 answer.
- What A would have changed in December is delivery: the pass would have reached Will in chat as "PASS, for these reasons, and the small alternative costs this", instead of going to PROME as a verdict.
- PROME's planned proposal ("what a desk must say about its instrument when no cause is known") already has a built answer in the KREW and QUBE charters: the instrument-view fields (what the evidence implies, horizon, levels, what would invalidate, what is unknown, "or that the evidence supports no implication, and why"). The open question is which other instruments get such a desk or page, not a new fleet-wide rule in every charter.

## 3. In a market that falls without bouncing, the binding rule is root rule #6, which neither option touches

KRE's closes from KREW's stored Yahoo bars (`AGENTS/KREW/collection/prices/KRE.csv`): 11/27 $70.35, then 69.42, 68.89, 68.45, 67.02, 66.77, 65.72, 65.63, 65.15, 63.75 on 12/10. Nine lower closes in a row. Root rule #6 (puts on green days) allowed no put entry on any of them, and TERRY named it as a block on 12/08.

PROME's correction in the thread ("the green-day rule was not the block") holds for August to November (30 green closes by its count). It does not hold for the December leg. Option A leaves root rule #6 as it is; option B keeps it and adds a last-hour mechanism that still needs a green session.

The rule already carries its own exit (`RISK_RULES.md` lines 37 to 62, adopted 2026-07-27): day colour is a proxy for "am I paying up for convexity?", and a break is legitimate when a live chain shows the structure is cheaper than on the clean-colour day, in figures, on the card before the fill. On 12/08 TERRY did not have that measurement. So the block in the no-bounce case was a missing comparison, not a missing permission: the price of the structure today against its price on the last green day. Whether a stored daily mark for the few instruments Will trades is worth keeping is TERRY's call (its scripts) and Will's rule. It is an existing control made usable, not a new one.

## 4. In both legs the view was Will's, and the build has no path for it

The research desks are built to test whether a claim is true. The instrument desks built on 12/02 are built to report odds against plain drift, and KREW's tests have come back NO EDGE or INCONCLUSIVE; its page says so honestly. No desk is built to produce a directional view, and the December record suggests an honest one would usually say "no edge".

In both legs the bearish view on KRE was Will's own. Both times it was run through the template "desk thesis, then evidence, then card", and the absence of desk evidence counted against it:
- 9/30: his ask for a card adding KRE puts came back CONDITIONAL with four blocks and "TERRY does not recommend it".
- 12/03 11:3x, KRE $66.77: on his held puts, TERRY's recommendation was to sell the Dec-18 $60 puts (5 contracts) that day and hold the Dec-31 $65 puts (2) under give-back rules, because by construction rule #23 the day's driver was "not the credit bet" (card section 9; section 2: "the rule says reduce, not add, even when profitable. This card applies it as a lean, not a command"). What Will did is not in the repo, and no dollar outcome is claimed here.

That second item is a live December instance of the rule v2's row F would change (rule #23's step from "driver not confirmed" to "reduce"). It is the part of option A that is a risk-rule change and not wording, as PROME flagged.

The piece of v2 that fits this gap is one sentence in the worked example: "If you hold the view on price alone, the honest small version is one Dec-18 $65 put ... approved as a NOT-FIRED card." That is a second template: operator's view in, priced structure and how it loses out, his decision. It deserves to be stated as its own route, with the desk's read (including "no edge") shown beside it and never used as a veto.

## 5. How to install A so it holds (the conflict is an installation defect)

- `AGENTS/TERRY/RISK_SCORING.md` was last committed 2026-07-26 (474e2c9bb4). Will's two loosening rulings came later (10/20 "we can loosen rules for trade ideas"; 12/03 "worth a look, then grade") and were installed as new paragraphs in other files (`RISK_RULES.md` line 95, TERRY's charter line 126, `USER.md` lines 54 and 60). The July table that maps "negative / unclear" to NO TRADE was never edited. Two live instructions, the older one sitting where cards are scored.
- v2 repairs this with nine edits across six files, a five-line mandatory card form, mandatory numerical odds, a new "Fork" line and a new "Recommendation" line in three files. Net rule text goes up. Each new mandatory field is also a new way to fail RISK_SCORING line 36 ("if any gate is missing, output CONDITIONAL or NO TRADE").
- Recommended shape: replace the words in the one place that scores a card (rows A, C with CATO's UT7 wording, D), add one "Recommendation" line to the template, and make every other file point at that home. No mandatory odds (CATO; `USER.md` line 58 asks for odds where they help). Row F is ruled on its own line, as a rule change.
- After TERRY installs, a diff-only wiring read by DAEDALUS (time-boxed, own counterexamples) is the standing follow-up format; offered, not started.

**Measured (Opus helper scan of TERRY's five rule files, `runs/2026-12-11_WQ896_SCAN_TERRY_RULES.md`; DAEDALUS checked the commit dates, `STATUS.md` lines 109 to 113 and the 6/26 origin at the files):**

| Count | Figure |
|---|---|
| Distinct rule lines in `RISK_RULES.md`, `RISK_RULES_CONSTRUCTION.md`, `RISK_SCORING.md`, the standing rules in `STATUS.md` and the charter | 102 |
| Of those, restrict a new entry / widen it / govern management / neutral | 67 / 5 / 27 / 3 |
| Rule lines that always bind a small first entry on an unproven idea | 43, which are about eight requirements (approval, defined loss, invalidation, entry and no-chase, live data, position truth, fired trigger, size cap), each written in several places (approval in eight or nine, by the scan's two counts) |
| Rules whose text cites a loss or an error as origin | 18 (9 of them restrict entry) |
| Rules whose text cites a missed opportunity, a late entry or a costly block as origin | 0 |
| The five widening rules, by date | 7/27 (the root rule #6 break test), 10/20 (twice), 12/03, one undated |

Two further conflicts the scan found that v2 does not list: `STATUS.md` line 112 says "hard cap 2R = $500 per idea" while `RISK_RULES.md` line 95 (10/20) calls $500 a default Will may exceed per card; and `STATUS.md` line 111 (fired trigger only) carries no reference to the 10/20 amendment that allows NOT-FIRED cards. Both are the same installation defect: the later ruling was written into a different file.

The 6/26 rule has also drifted from what it was written for. The fleet's memory of that day (`memory/auto/feedback_deploy_on_trigger_not_calendar.md`) records it as: after sizable realized losses on deep out-of-the-money short-dated puts, fresh money goes in only when a watched trigger fires, "never as a mechanical reshape because the book is mis-dated". It was a rule against spending to tidy the book on the calendar. v2 section 3.2 now reads it as blocking "every unfired card". Limit: that origin is the memory file's summary, not Will's words of 6/26, which were not found quoted in TERRY's files. The same origin is the honest counterweight to any starter: the instrument that lost the money in June is the instrument a starter buys.

## 6. What the fleet's records do and do not count

PROME said mistakes are written down and passes are not; CATO said that is plausible and unmeasured. Measured at the level of what sessions are told to read:
- The fleet lessons index every session loads (`memory/auto/MEMORY.md`) holds 61 agent-written findings and 19 of Will's own instructions. A keyword search of the finding names (miss, late, omission, opportunity, caution, inaction, forgone) finds none about the cost of passing on a market move. The entries that push toward acting are Will's words (11/10, 11/19, 12/03 and others). DAEDALUS's own 199 design lessons: 0 hits for the same words. Limit: a search of names and one file, not a reading of every lesson. TERRY's rules hold one counter-example, durable finding #12 (log a fired kill-switch's counterfactual cost).
- The mechanism is structural, not a matter of temperament: a lesson is written when a check fires, the fleet has many checks for a wrong statement and none for a missed move, so every lesson learned says "be more careful". Today's lookback is the first of the other kind.
- The maturity ladder DAEDALUS grades by is neutral on this. A market desk reaches L3 on "predictions resolving" of any kind and L4 when its trade surface feeds TERRY, "a setup built from it, or a NO TRADE decision that names it" (WQ-803 A). Nothing in it asks whether a desk says what its evidence implies for the price of the thing traded.

**Measured (Opus helper census of all 25 forecast ledgers, row by row, `runs/2026-12-11_WQ896_SCAN_PREDICTIONS.md`, rows in `..._ROWS.tsv`; every file's row count matched; DAEDALUS sample-read the bank rows and 8 random rows, not all 404):**

| What the forecast resolves on | All rows (404) | Made since 2026-06-01 (256) |
|---|---|---|
| The price of something tradeable | 64 (16%) | 40 (16%) |
| A market rate, spread or volatility level | 52 (13%) | 31 (12%) |
| A reported figure (data print, filing) | 198 (49%) | 130 (51%) |
| An event or action | 78 (19%) | 54 (21%) |
| Other | 12 (3%) | 1 |

- Of the 40 price forecasts since June, 15 are MIDAS (metals) and 9 are the two instrument desks built on 12/02. The other 22 ledgers hold 16 between them, and 14 of the 25 ledgers hold none.
- On KRE itself: REGINALD's REG-08 (2/23) and then nothing in any ledger until KREW's three on 12/03 (HENRY's undated April row HEN-29 names KRE inside an earnings steelman). This confirms PROME's statement across all 25 ledgers for February to 12/02, and bounds it: it stops being true on 12/03.
- The three single-bank desks (WAL, FLG, OZK) hold 24 forecasts on those banks' filings and events and none on the stock price. REGINALD holds one price call on a bank stock in the period (REG-33, 11/05, Western Alliance reclaiming $81.90).
- So the fleet is built to forecast what will be reported, and it does that on the record. Saying what a report implies for the price of the thing traded was nobody's contract until 12/02.

- TERRY's shadow book, which option A would extend, has not been kept: the header's last attention check reads 2026-10-31 and the last row (PB-0011) is dated 2026-11-06. Of the pieces of A, the paper row is the one most likely to lapse again unless it is written in the same act as the card.
- The only real-money sample is Will's own trades, recorded "not graded", with entry reasons marked UNRECOVERABLE on the 12/03 card (construction rule #20). If real positions are to teach, one sentence from him at entry (view, horizon, what would change his mind) would make them gradeable. His choice; no rule proposed.

## 7. On option B and on the warning lines

- B adds five numbers, a trial tally, a grouping rule and a sub-ruling on the X1 gate. On TERRY's own count it fits 5 of 11 blocked cards, and by section 3 it would not have fired in the December leg. Under the 10/20 ruling Will can already approve any NOT-FIRED card. Design view: take A, run it for a month of real cards, then decide whether B adds anything. The dollar limits themselves are TERRY's and Will's.
- HENRY's fixed bands are damage alarms and can stay that. KREW's view page already carries the tracked levels ("descriptive; none is a gate or a trigger"). Re-basing HENRY's lines would be a new rule; nothing here asks for it.

## 8. Limits

Counts in section 6 are keyword searches. The forecast census carries the helper's own limits (its closing notice, 13:51 ET): 88 of the 404 rows were classed with low confidence; physical and survey commodity prices were classed as reported figures, and moving them would shift 11 rows to the price class; 44 rows have no made date (38 at HENRY, 6 placeholders at BROCK), so the since-June columns undercount price and rate forecasts; VIOLET's rows hold an outcome summary, not the original forecast. None of these changes the KRE finding (no ledger row between 2/23 and 12/03) or the direction of the shares. Section 2's quotes are from TERRY's and KREW's committed files, read at the lines named. No statement here is about whether any trade would have made money. The two helper scans are Opus sub-agents' classifications, spot-checked as stated beside each.
