# HEARTBEAT fifty-fifth base, amendment 2 — PLAN (proposed text and invariants, written before any edit)

**Written:** 2026-12-21 12:37 ET (`date`), PROME session prome-4f8 (context 4f85684d, desktop). **Row:** DOCKET line 1760. **State:** see § Reads and state.

## What this amendment is

Midday on Mon 2026-12-21. It folds in what DOCKET line 1760 lists as owed, and nothing else:

1. The official figures dated 12/18 (HENRY's first-leg memo and MIDAS's memo, both 12/21).
2. The logged wording corrections: Ghawar, the LILAC, Huntington, United Fidelity, CF Bankshares, Will's row 950 meaning of "bank-wide", rows 942 and 945, the open-decisions list, HENRY's January-hike view (0.42 re-marked to 0.75 on 12/19), a refusal written with its date.
3. The 12/21 desk returns, only where one supersedes a line on the page or a desk's "last read" stamp.
4. A rotation: the page measured 26,283 B (over its 75% line); Will's completion condition is under 22,785 B. Text leaves the page only by a verbatim move to `PROME/HEARTBEAT_COLD.md` (new sections §55.A2 and §KOS.21-A2).

**Not in it:** any 12/21 close (the page says so in its header), KRE's ex-dividend close, QUBE's and KREW's close routines, LIQUID's grade of the 12/18 cell. Those arrive after 16:00 ET and are a later refresh. The owner check of the 12/18 plan's four declared residue items (the H.8 re-base, the ECB effective date, the default gauge's secondary source, Carnival's constant-currency basis) is NOT done here either: none of those four owners was asked today.

## Review class

Two reads (PROME/CLAUDE.md § Review budget): the Kill-on-sight cell is a binding list, and this amendment retires four spent clauses (two alone, two inside rewordings), rewords eight entries, adds one clause and demotes seventeen entries to the cold file. Read 1 is on this plan. Read 2 is on the installed result.

## Sources (each read by PROME on 12/21 unless marked)

- `PROME/inbox/processed/2026-12-21_from-HENRY_leg1-official-12-18-cells.md` (read whole); `AGENTS/HENRY/STATUS.md` line 5.
- `PROME/inbox/processed/2026-12-21_from-MIDAS_midas22-miss-gld-issuer-confirms.md` (lines 1 to 32 and its RESULT line).
- The RESULT line of each other 12/21 memo in `PROME/inbox/processed/` (AEOLUS, BRENT ×2, BROCK, CREED, CRUISE, FLG, HANS, HAWK, MARCO, OZK, REGINALD, VULCAN), plus MARCO's Census table (memo lines 26 to 36), BRENT's weekend table (pin-readable memo lines 33 to 37; the other BRENT memo line 8) and CREED's bottom line (memo line 5). PROME read each memo when it was filed earlier today; the re-read for this plan was of the lines named.
- `PROME/proposals/2026-12-20_wq950-RULED.md` (Will's words, points 1 to 6); `PROME/WILL_QUEUE.md` § OPEN and its Last-reconciled line; rows 942 and 945 in § RECENTLY DONE.
- `PROME/GATES.tsv`, row GATE-LIQ-076, state cell.
- `AGENTS/REGINALD/STATUS.md` lines 16 and 17 (United Fidelity, CF Bankshares).
- `PROME/inbox/processed/2026-12-20_from-FALCON_lilac-not-sunk-regrade.md` (its table and RESULT line).
- RED's Monarch record: RED commit d9b78f393d (read this morning, not re-read for this plan).
- TERRY's 12/21 dispositions: three memos in `PROME/inbox/processed/` and TERRY commit f6bac0ba3d (read this morning, not re-read for this plan).

## Invariants a reader can test

1. No score, gate state, grade, threshold, card state or odds figure on the page changes unless the cited owner source states the new value.
2. Every sentence that leaves the page and is not replaced by a superseding owner fact is present, word for word, in the cold append (§55.A2).
3. Every Kill-on-sight entry of the current page is, in the candidate, exactly one of: unchanged; demoted word for word to §KOS.21-A2 (still binding); or named in §KOS.21-A2 with its old text, new text and reason. No guard is silently retired.
4. No 12/21 intraday figure reads as a close, a settlement or a grade.
5. These lines are unchanged in meaning: X1 CLOSED / DON'T-SIZE; energy STAND DOWN; NO CARD IS LIVE; no order on our records; $0 deployed by PROME; KREW's odds OFF until the 12/21 settled close.
6. The candidate measures under 22,785 B by `PROME/tools/measure.py`.
7. PROME grades nothing that belongs to a desk (QUBE's repair test and LIQUID's junk test in particular).

## Files for the reader

- Current page: `HEARTBEAT.md` (repo root).
- Candidate page: `/tmp/claude-1000/s/336548464583/scratchpad/hb_a2/out/HEARTBEAT.candidate.md` (the install stamp reads STAMP-AT-INSTALL until install).
- Text to be appended to `PROME/HEARTBEAT_COLD.md`: `/tmp/claude-1000/s/336548464583/scratchpad/hb_a2/out/COLD.append.md`.
- The build script (every replacement, exact): `/tmp/claude-1000/s/336548464583/scratchpad/hb_a2/build.py`. Each old string must occur exactly once or the build stops.

## Script audit (final build, as installed)

```
edits 92: FIG 6, SUP 16, WORD 5, ROT 38, KOS 10, DEM 17
kill-on-sight cell: 4767 B before, 3184 B after
candidate 22740 B against the 70% line 22,785 B (budget 32,550 B); source 26283 B
audit failures: none
```

## Reads and state (updated 2026-12-21 12:42 ET, `date`)

**reads: 2 of 3 used** (the plan read and the result read). **State (2026-12-21 12:46 ET, `date`): IMPLEMENTED and installed 12:42 ET; INDEPENDENTLY READ twice; the two blocking findings of the result read were fixed at 12:45 ET AFTER that read, so those five replaced strings are UNREVIEWED. No third read is taken: neither fix changes a rule's meaning (PROME/CLAUDE.md § Review budget). The page measures under 22,785 B by `PROME/tools/measure.py`.**

**Result read** (reader hb-a2-result-reader, blind, fresh context, worked from its own diff of the two page versions and did not open this plan; ledger `PROME/plans/2026-12-21_heartbeat-55th-amendment-2-RESULT-READ-LEDGER.md`). Question 1, every changed statement supported by its owner: NOT CONFIRMED, on two findings. Question 2, nothing binding or material lost: CONFIRMED (every old Kill-on-sight entry is unchanged, moved word for word, or reworded with old text, new text and reason; every removed sentence is in cold §55.A2 or replaced by newer owner text).

**Fixed after the result read, the one further edit (unreviewed):** F1, the weekend hits said "ships unnamed" though one is named (the tanker SHT2) and "five" may double-count SHT2 with the Al Faw report: the count is dropped and SHT2 is named. F2, the United Fidelity sentence now says REGINALD's search for contrary evidence was limited, as Will's row 950 ruling (point 5) requires. To pay for those words, three pointers were shortened ("detail in cold §55.A2" to "cold §55.A2", twice; the row 943 homes pointer). The build script beside this plan therefore reproduces the page as installed at 12:42 ET, not these five later replacements; `git diff` on `HEARTBEAT.md` is the record.

**DECLARED RESIDUE from the result read, not fixed:**
- F3: `PROME/tools/fleet_dashboard.py` line 322 looks for a Brent line under the "Stress dashboard" heading and now finds none, so that tool's ticker would be empty. The tool is the retired Helm dashboard's (WQ-461; last changed 10/16; no boot or closeout step runs it). Not repaired.
- F4: seventeen guards now bind from the cold file and a desk that reads only the page does not see them; the copper level $5.288 is off the page entirely.
- F5: "the first outside the Strait in this run" sits beside Iraq-approach and Jazan hits that are also outside the Strait; BRENT's own words, kept.
- F6: the assessor's record names an entity that OZK's desk INFERS to be the bank's; the page says CONFIRMED without that word.
- F7: CREED's 81.2% is of 240 loans in 37 registered trusts, not of all 2026 conduit loans.
- F8: the page does not say what MAR-31 or VULCAN-195 forecast.
- F9: the WAL $65 puts (now DOCKET line 1797, for the next broker reconcile).


**Plan read** (reader hb-a2-plan-reader, blind, fresh context; ledger `PROME/plans/2026-12-21_heartbeat-55th-amendment-2-PLAN-READ-LEDGER.md`): 9 wrong, 11 weaker; invariant 2 FAILED (a review note and a pending-report fact left the page without a cold copy), the other six held. The candidate it read measured 22,725 B.

**Fixed in the draft before install (the result read covers these; they are unreviewed until it returns):** all nine wrong rows (1 open-decisions sentence; 2 Carnival, now not rotated at all; 3 CREED's coverage is underwritten at origination; 4 "in this run"; 5 ships unnamed, attribution not established; 6 VULCAN's unscored 0.28 beside the registered 0.35; 7 a partial steel-frame collapse at a building site, not the project; 8 the Cook sentence names who and keeps the pending report; 9 OZK took the property 9/29, already reported in October). Also fixed, because each was a wrong or lost statement and cost a few words: row 10 (row 942: both twice-weekly reports are graded, the cover test against seven days earlier), 11 (banner names §KOS.21-A2), 12 (the 12/20 17:18 ET review note is now in cold §55.A2, verbatim), 13 (17:20 ET in the chain), 15 (QUBE's leg completes at 364 or lower), 17 (the cold heading no longer says nothing there is current), 18, 20. Row 16: the HANS line was withdrawn from the amendment, since it replaced no line on the page.

**DECLARED RESIDUE, not fixed:**
1. Row 14, in part: the page now says REGINALD's official-report and documented-stress routes to "bank-wide" stand. It still does not say that when REGINALD cannot support treating overlapping events as separate, the restart of KREW's odds goes to Will with the odds off (Will's row 950 ruling, point 2). The rule is in the owners' files; the page is silent on it.
2. Row 19: Will's four WAL $65 puts dated 12/18. TERRY reports they expired in the money and their disposition is unknown. Not put on the page (`USER.md`: no expiry prompts; the Book-state section says dispositions are not inferred from the calendar). It is a position-truth question for the next broker reconcile.
3. HANS's 12/21 re-marks (two storage forecasts to 40%) and the other 12/21 returns that replaced no line (REGINALD's comment-file read, FLG, CRUISE's and MARCO's Disney reads, HAWK's Article 4 grade) are not on the page. They are in each desk's memo in `PROME/inbox/processed/`.
4. To fit under the size line after the fixes, three more moves went to cold verbatim (the Tankers row of Missing links, the Lennar sentence, VULCAN-189) on top of those the reader saw. The reader did not see these three.
5. The reader's own limits: it fetched no primary site; it read BROCK's, CREED's and MARCO's memos in part and RED's record as a commit diff; it did not trace TERRY's 12/21 answers beyond one commit title.
6. Still not done from the 12/18 plan: the owner check of its four declared residue items.

## Known limits of this plan

- The page loses hot detail to stay under its size line: seventeen Kill-on-sight entries now bind from the cold file, not the hot cell, and the 12/18 dashboard table is replaced by two lines. Each is a judgment call on what is least needed hot this week.
- The 12/21 returns are folded thinly. A full re-base after a settled close is the place for them.
- The declared-residue owner check from the 12/18 plan is still not done.

## Every edit (final build, as installed)

| ID | Class | Where | Why |
|---|---|---|---|
| H1 | FIG | Base line | HENRY read the 12/18 cells at 12:19 ET 12/21 (its leg-1 memo). |
| H2 | ROT | Base line, amendment chain | DOCKET 1760 item (c): the chain names every dated in-place edit since amendment 1. Amendment 1's own list moves to cold verbatim. |
| C1 | FIG | Central judgment | FRED SP500 for 2026-12-18 is 7,301.33, equal to the vendor (HENRY 12/21). |
| C2 | FIG | Central judgment | FRED BAMLH0A0HYM2 for 2026-12-18 is 365 bp (HENRY 12/21). LIQUID's change of view is dated so it is not read as a grade of the 365 cell. |
| C3 | ROT | Central judgment, 'Since the close' | DOCKET 1760 completion condition (2): the Ghawar conclusion agrees with the episode ENDED on night 22. The 12/21 returns are named once, with their owners. |
| C4 | ROT | Central judgment, bold line | A correction of the fifty-fourth base's page; the Kill-on-sight entry on the card still stands hot. Moved verbatim. |
| E1 | SUP | 1. Energy | BRENT's 12/21 memo RESULT line. |
| E2 | ROT | 1. Energy, the LILAC and the weekend | DOCKET 1760 sixth item: the two unreviewed in-place passes of 12/20 are condensed (checked against FALCON's memo: losses 8 to 7, trigger WITHDRAWN, override STANDS, no mark moves) and BRENT's 12/21 weekend table is added. The old passage moves to cold verbatim. |
| E3 | ROT | 1. Energy, Ghawar | The per-night megawatt detail moves to cold verbatim; the conclusion stays. |
| E4 | SUP | 1. Energy, HAWK | HAWK's 12/21 memo RESULT line. |
| F1 | SUP | 2. Rates | HENRY's leg-1 memo, midday tape: the 10-year over 5.0 intraday only. |
| F2 | SUP | 2. Rates, January hike | DOCKET 1760 note of 12/21 09:33 ET: the page's 42% was superseded by HENRY's re-mark (AGENTS/HENRY/STATUS.md line 5). RED's lean and the Cook card are from HENRY's leg-1 memo. |
| F3 | ROT | 2. Rates, LABOR's correction | A correction carried one base; no grade changed. Moved verbatim. |
| G1 | FIG | 3. Credit | HENRY's leg-1 memo table. LIQUID's grade is left where LIQUID put it. |
| G2 | ROT | 3. Credit, correction | A correction of the fifty-fourth base's page. Moved verbatim. |
| G3 | SUP | 3. Credit, BROCK | BROCK's 12/21 memo RESULT line. |
| J1 | FIG | 5. Equity-vol | As C1. |
| J2 | SUP | 5. Equity-vol, QUBE's repair test | The cell is in; PROME does not grade QUBE's test. |
| K1 | SUP | 6. AI capex | VULCAN's 12/21 memo RESULT line and RED's S85-b record (RED d9b78f393d), read by PROME this morning. |
| L1 | SUP | 7. Banks | HENRY's leg-1 memo. |
| L2 | WORD | 7. Banks, United Fidelity, CF Bankshares, row 950 | DOCKET 1760 residue items (1), (3), (5), (6), (7): Will's row 950 ruling points 1, 2, 3 and 5 (PROME/proposals/2026-12-20_wq950-RULED.md) and REGINALD's STATUS lines 16 and 17. |
| L3 | ROT | 7. Banks, KREW's odds and the order sentence | Residue item (2) and Will's row 950 point 4. The update stamp moves into the amendment chain. |
| L4 | SUP | 7. Florida, OZK, desk stamps | MARCO's, OZK's and AEOLUS's 12/21 memos. |
| M1 | SUP | 8. Metals | MIDAS's 12/21 memo. |
| M2 | ROT | 8. Metals, correction | A correction of the fifty-fourth base's page. Moved verbatim. |
| M3 | SUP | 8. CREED | CREED's 12/21 memo. |
| O1 | SUP | Missing links | As J2. |
| T1 | ROT | Thresholds, Credit, GATE-LIQ-076 | DOCKET 1760 completion condition (3): row 942 reads as RULED A and encoded (PROME/GATES.tsv, GATE-LIQ-076 state cell, 12/19 17:47 ET). |
| T2 | SUP | Thresholds, Cards | TERRY's three 12/21 memos and its Gulf-attacks disposition (TERRY f6bac0ba3d). |
| T3 | SUP | Thresholds, clocks | BROCK returned 12/21. |
| T4 | SUP | Thresholds, clocks | MIDAS graded it 12/21. |
| T5 | ROT | Thresholds, Open decisions | DOCKET 1760 completion condition (4) and item (8): the list re-read against PROME/WILL_QUEUE.md § OPEN and its Last-reconciled line at 12/21 11:55 ET. The old line moves to cold verbatim. |
| T6 | SUP | Thresholds, calendar | The 12/18 cell is in. |
| T7 | WORD | Thresholds, calendar | DOCKET 1760 completion condition (3): row 936 was a direction carried to 945; 945 is RULED B with bounded edits. |
| T8 | WORD | Thresholds, calendar | As T1. |
| U1 | FIG | Book state | Pasted from `python3 PROME/tools/will_brief.py --book-line` at 12/21. |
| KA | KOS | Kill-on-sight, Ghawar | REWORDED. The clause 'before nights 21 AND 22 both read low' is spent: both read NOT ELEVATED and BRENT ended the episode 12/19 (DOCKET line 1446 RESOLVED). The other three clauses keep their force. |
| KB | KOS | Kill-on-sight, January hike | REWORDED, wider. This page printed 42% for two days after HENRY re-marked it. |
| KC | KOS | Kill-on-sight, Huntington | REWORDED, wider. The old text presumed an event (DOCKET 1760, the 12/20 17:20 ET note). |
| KE | KOS | Kill-on-sight, the LILAC | REWORDED, wider. The old text presumed a sinking (DOCKET 1760 sixth item (a)). |
| KF | KOS | Kill-on-sight, S&P official | RETIRED BY EVENT: FRED posted 7,301.33 for 12/18 (HENRY's read 12:19 ET 12/21). The first clause of the entry (the rally as an all-clear) stays hot. |
| KG | KOS | Kill-on-sight, bank-wide | REWORDED, wider: Will's row 950 ruling, points 1, 2 and 3 (DOCKET 1760 item (6)). |
| KH | KOS | Kill-on-sight, high yield | REWORDED (figure) with one NEW clause: the cell printed exactly at QUBE's line. |
| KI | KOS | Kill-on-sight, United Fidelity | REWORDED: residue item (1): only the date is REGINALD's inference; payment to brokered holders is not established at all. |
| KJ | KOS | Kill-on-sight, the 12/18 strikes | REWORDED. The clause on a hot night 21 is spent (night 21 read NOT ELEVATED). The Jazan note keeps this entry from contradicting channel 1. |
| KK | KOS | Kill-on-sight, VIX official | RETIRED BY EVENT: Cboe's history file carries 17.39 for 12/18 (VIOLET 12/19; FRED VIXCLS the same, HENRY 12/21). |
| P1 | WORD | Pointers | Pointer to the new cold section. |
| S1 | ROT | Skip | Residue item (7): a refusal is written with its date. The pending list and the desk lists are brought to midday 12/21. The old paragraph moves to cold verbatim. |
| R1 | ROT | 3. Credit, insurers | Unchanged since amendment 1; the conclusion stays, the detail moves verbatim. |
| R2 | ROT | 7. Banks, KREW's old view | Unchanged since the base; the Kill-on-sight clause on KREW's old view stays hot. |
| R3 | ROT | 7. Banks, where the bank-event rule lives | A list of file homes; moved verbatim. |
| R4 | ROT | 1. Energy, older detail | Unchanged since the base; moved verbatim. |
| R5 | ROT | 6. AI capex, older detail | Unchanged since the base; moved verbatim. |
| R6 | ROT | 5. Equity-vol, older detail | A 12/18 event; moved verbatim. |
| D1 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D2 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D3 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D4 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D5 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D6 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D7 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D8 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| D9 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. |
| R7 | ROT | Stress dashboard, the 12/18 pull's table | A three-day-old orientation table whose other cells repeat the channels. Moved verbatim. |
| R8 | ROT | 1. Energy, older detail | Unchanged since the base; the conclusion stays, the detail moves verbatim. |
| R9 | ROT | 1. Energy, older detail | Unchanged since 12/19; restated in the Missing-links row. |
| R10 | ROT | 1. Energy, older detail | The Kill-on-sight entry on the 12/18 claims stays hot. |
| R11 | ROT | 3. Credit, older detail | The gate's state is in Thresholds. |
| R12 | ROT | 6. AI capex, older detail | A 12/18 price; moved verbatim. |
| R14 | ROT | 8. Metals, older detail | A 12/18 vendor level; moved verbatim. |
| R15 | ROT | 2. Rates, CARL | Unchanged since the base; the score stays. |
| R16 | ROT | Missing links, one row | Channel 3's January trap carries it; the row's test date is two weeks out. Moved verbatim. |
| R17 | ROT | Book state, reconcile detail | Root CLAUDE.md: the reconcile vintage lives in FORGE/STATUS.md's own header. The caveat that Robinhood is outside the total stays. |
| D10 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2. The Central judgment still says no cause is established. |
| R18 | ROT | 7. Banks, older detail | A 12/18 price fact; moved verbatim. |
| R19 | ROT | 6. AI capex, older detail | The Entity List count moves verbatim; the open rules and VULCAN's odds stay. |
| R20 | ROT | 8. Housing, older detail | Unchanged since the base; moved verbatim. |
| R21 | ROT | Thresholds, MIDAS-23 | A standing note on a row MIDAS left as is; moved verbatim. |
| D11 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| D12 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| D13 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| D14 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| D15 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| D16 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the channel text above still states it. |
| R22 | ROT | Central judgment, older detail | Channel 4 carries the decision; moved verbatim. |
| R23 | ROT | 1. Energy, older detail | Unchanged since the base; OSPREY's clocks stay in Thresholds. Moved verbatim. |
| R24 | ROT | Thresholds, calendar tail | Channel 3's January trap carries both dates; the calendar pointer follows. Moved verbatim. |
| D17 | DEM | Kill-on-sight, demoted verbatim (STILL BINDS) | Demoted for space; unchanged; binding from cold §KOS.21-A2; the calendar line still dates the first ceasefire window 12/24. |
| B1 | WORD | Banner | Plan-read row 11: the banner names the section where the demoted guards now bind. |
| R25 | ROT | Missing links, one row | Channel 1 and the Central judgment's 'What would change the read' carry it. Moved verbatim. |
| R26 | ROT | 8. Housing, Lennar | Unchanged since the base; moved verbatim. |
| R27 | ROT | 6. AI capex, older detail | A grade recorded at the base; moved verbatim. |

### H1 (FIG) — Base line

**Old:** FRED cells with observation dates (through 12/17; the 12/18 cells post Mon 12/21)

**New:** FRED cells with observation dates (through 12/18, read Mon 12/21)

### H2 (ROT) — Base line, amendment chain

**Old:** **Amendment chain: 1, folded into the text (2026-12-19 10:38 ET, `date`, PROME session prome-a33, context a33b25e4, desktop; markets closed, every level is still Friday's):** Cboe's official 12/18 VIX (VIOLET), Ghawar night 21 (BRENT), AM Best's cut of the Group 1001 insurers (SHADE), row 944 (BOND), FRED's chart page, and two sourced clauses restored (DOCKET line 1760). The Kill-on-sight cell is untouched.

**New:** **Amendment chain:** 1 (12/19 10:38 ET, prome-a33; its list: cold §55.A2); in-place edits of 12/19 21:34 ET and 12/20 16:46, 16:57, 17:18 and 17:20 ET, all folded at 2. **2 (2026-12-21 12:42 ET, `date`, PROME prome-4f8, context 4f85684d, desktop; MIDDAY Mon 12/21: no 12/21 close is here, every 12/21 price is intraday and labelled):** the official 12/18 cells; HENRY's January-hike re-mark; the 12/21 desk returns where they supersede a line; rows 942, 945, 950; open decisions; Kill-on-sight changes (cold §KOS.21-A2); a rotation (cold §55.A2); DOCKET line 1760.

### C1 (FIG) — Central judgment

**Old:** (vendor, PROVISIONAL until FRED Mon). KRE fell

**New:** (FRED, official, read 12/21). KRE fell

### C2 (FIG) — Central judgment

**Old:** High yield is 371 bp [12/17, FRED], from 391 [12/15], and LIQUID dropped its view that junk was starting to break by itself.

**New:** High yield is 365 bp [12/18, FRED], from 391 [12/15]; LIQUID dropped its view that junk was starting to break by itself [12/18].

### C3 (ROT) — Central judgment, 'Since the close'

**Old:** **Since the close [12/19]:** Ghawar's heat fell (night 21 low, the first after 18 elevated in 20 observed) and AM Best took the Group 1001 insurers below A-; neither moves a score, a gate or a card.

**New:** **Since the close:** Ghawar's episode ENDED on night 22 [12/19, BRENT]: no barrel measured lost, repair or shut-in not established. **Mon 12/21 (midday; no 12/21 close here):** Friday's official cells equal the vendor reads (HENRY); the day's desk returns are folded below where they change a line. None moves a score, a gate or a card.

### C4 (ROT) — Central judgment, bold line

**Old:** Correction: the last page showed the QQQ bounce-put card as live; it is VOID before a fill and DEAD from the 12/18 close.

**New:** (removed; the old text is in cold §55.A2)

### E1 (SUP) — 1. Energy

**Old:** up over 6% on the week (Reuters, by WALTER's relay); cause

**New:** up over 6% on the week (Reuters, by WALTER's relay); about $90.75 intraday [09:53 ET 12/21, BRENT; not a settlement]; cause

### E2 (ROT) — 1. Energy, the LILAC and the weekend

**Old:** The LILAC is still unclaimed; BG-02 NOT MET. **Correction [12/20]:** the LILAC has NOT sunk: UKMTO's update of 12/17 says it "has not sunk", is on fire, 4 crew missing (WALTER's card 20261220-019, from the email read whole; JMIC 12/20 the same). The attack stands. FALCON re-graded it 12/20: confirmed total losses 8 to 7; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack, not the sinking); no mark moves. New [12/20, UKMTO 255-26, third-party report]: a tanker reports a projectile strike 22.5 NM south of Al Faw, Iraq, no casualties; ship, hour and attribution unknown (card 018); about 11 to 18 NM from the Basra Oil Terminal by FALCON's arithmetic, not at a terminal; no rung moves [added and updated 2026-12-20 16:57 ET, PROME prome-6ab, from FALCON's 12/20 memo; unreviewed until amendment 2].

**New:** The LILAC is unclaimed and has NOT sunk [UKMTO's update of 12/17, by WALTER's relay: on fire, 4 crew missing]; the attack stands. FALCON's re-grade [12/20]: confirmed total losses 7, not 8; its exit-rewrite trigger WITHDRAWN; the GATE-FALCON-001 review override STANDS (keyed on the attack); no mark moves. BG-02 NOT MET. **Weekend [BRENT 12/21]:** five more ship hits (Iraq's approaches, Hormuz, one off Sohar, the first outside the Strait in this run), ships unnamed, attribution not established, and a Saudi-confirmed hit on a Jazan berth (one worker killed, "without affecting operations"): no sinking, no measured export loss. A pumping pause at Basra rests on ONE unnamed source, no official statement found. No registered line moves (BRENT); FALCON grades its gate 12/22.

### E3 (ROT) — 1. Energy, Ghawar

**Old:** Ghawar night 21 [UTC 12/18, counted late 12/19]: NOT ELEVATED in both boxes (whole field 83.5 MW, 1.4x normal; Uthmaniyah 30.8 MW, 2.1x; clear sky); night 20 was NO READING. Night 22 [UTC 12/19, counted 21:30 ET 12/19]: NOT ELEVATED in both boxes (whole field 50.0 MW, 0.8x normal; Uthmaniyah 17.7 MW, 1.2x; clear sky). The episode has ENDED by BRENT's rule: 11/28 to 12/16, 18 elevated nights in 21 read, last elevated 12/16 [updated 2026-12-19 21:34 ET, PROME prome-4c9, from BRENT's night-22 memo].

**New:** Ghawar: the episode ENDED by BRENT's rule on night 22 [12/19]: 11/28 to 12/16, 18 elevated nights in 21 read, last elevated 12/16; nights 21 and 22 NOT ELEVATED, night 20 NO READING.

### E4 (SUP) — 1. Energy, HAWK

**Old:** HAWK: last read 12/19 (Gulf financial infrastructure, FININFRA-01, moved YELLOW to ORANGE on Will's ruling of row 930: physical exposure, no operational interruption established).

**New:** HAWK: last read 12/21 (no mark moved; Gulf financial infrastructure, FININFRA-01, ORANGE since Will's ruling of row 930: physical exposure, no operational interruption established).

### F1 (SUP) — 2. Rates

**Old:** NOT FIRED, 3 bp away; cause

**New:** NOT FIRED, 3 bp away; 5.02 intraday at 12:18 ET 12/21 (vendor, not a close; HENRY grades tonight's par); cause

### F2 (SUP) — 2. Rates, January hike

**Old:** HENRY's own view 42%, held 12/18 with a White House report on removing Governor Cook pending (no decision, no date).

**New:** HENRY's own view 0.75, discretionary [re-marked from 0.42 at 17:58 ET 12/19; HEN-66 scored at 0.40, unchanged]; Trump says he would like to remove Governor Cook; a White House report is still to come, no decision or date [WALTER's card 20261220-001].

### F3 (ROT) — 2. Rates, LABOR's correction

**Old:** **LABOR's correction:** the Texas outage reached continuing claims a week earlier than it wrote; no grade changes.

**New:** (removed; the old text is in cold §55.A2)

### G1 (FIG) — 3. Credit

**Old:** HY 371 bp, BB 222, CCC 1,354 [12/17, FRED], all narrower on an up day: LIQUID's junk test NOT MET.

**New:** HY 365 bp, BB 217, B 409, CCC 1,349 [12/18, FRED, HENRY's read 12/21], narrower again (371 on 12/17); LIQUID's junk test NOT MET on the 12/17 cell, and LIQUID has not yet graded the 12/18 cell.

### G2 (ROT) — 3. Credit, correction

**Old:** **Correction:** this replaces the last page's CCC drop of 5 to 9 (or 12 to 21) bp, which LIQUID withdrew.

**New:** (removed; the old text is in cold §55.A2)

### G3 (SUP) — 3. Credit, BROCK

**Old:** BROCK: last read 12/16 (default gauge ORANGE, 6.2%; Cable One due Mon 12/21).

**New:** BROCK: last read 12/21 (default gauge ORANGE held; Fitch's rate 5.8% for November, secondary; Cable One: no filing since 12/11, noteholders' receipt unconfirmed).

### J1 (FIG) — 5. Equity-vol

**Old:** S&P 500 7,301.33 [12/18, vendor, PROVISIONAL until FRED Mon], +1.46%

**New:** S&P 500 7,301.33 [12/18, FRED, official], +1.46%

### J2 (SUP) — 5. Equity-vol, QUBE's repair test

**Old:** Its repair test is 2 of 3: high yield under 365 bp is missing, close to even for Monday's cell (unscored).

**New:** Its repair test is 2 of 3 by its last grade: QUBE's third leg is complete at high yield of 364 bp or lower, and the 12/18 cell printed 365 [HENRY's read]; the grade is QUBE's, at its 12/21 close routine.

### K1 (SUP) — 6. AI capex

**Old:** RED: last read 12/16.

**New:** A partial steel-frame collapse at Nscale's Monarch data-center site is reported by the FT only. Nscale's filing keys no termination right to financing, but a financing delay that delays delivery reaches Anthropic's late-delivery termination right; the financing window is undisclosed (VULCAN, RED 12/21). VULCAN-195 registered 0.35 (frozen); VULCAN's unscored view about 0.28. RED: last read 12/21.

### L1 (SUP) — 7. Banks

**Old:** KRE $61.19 [12/18, vendor and Nasdaq]; REG-T-01

**New:** KRE $61.19 [12/18, vendor and Nasdaq historical]; $60.71 at 12:18 ET 12/21, ex-dividend, intraday, not a close (HENRY); REG-T-01

### L2 (WORD) — 7. Banks, United Fidelity, CF Bankshares, row 950

**Old:** REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an archived copy; that is not proof that brokered holders have cash. Huntington is a candidate with a caution; CF Bankshares is a lesser event at one bank.

**New:** REGINALD ended United Fidelity's event on 12/20 on the FDIC's statement that no one lost money on deposits, read in an Internet Archive copy of 12/09 (the FDIC's site refused its one request at 17:07 ET 12/20; last read there 12/18): an assurance to all depositors, not proof that brokered holders have cash; 12/02 as the payment date is REGINALD's inference. CF Bankshares is a linked lesser creditor or investment loss, currently insufficient to establish a second serious bank event or bank-wide stress. Bank-wide is read under row 950 [RULED 12/20]; its limits are in Kill-on-sight below.

### L3 (ROT) — 7. Banks, KREW's odds and the order sentence

**Old:** KREW's odds are OFF until the Mon 12/21 settled close and return then only if KREW's checks at REGINALD's and LIQUID's files hold that day. No order exists and the KRE card stays DEAD [updated 2026-12-20 17:18 ET, PROME prome-6ab; one independent read: 1 blocking fixed 17:20 ET, unreviewed since; 4 minor declared on DOCKET line 1760].

**New:** KREW's odds are OFF until the Mon 12/21 settled close and return then only if KREW's checks at REGINALD's and LIQUID's files hold that day, on a LIQUID assessment dated 12/21 (row 950). No order is on our records, nothing here cancels anything at the broker, and the KRE card stays DEAD.

### L4 (SUP) — 7. Florida, OZK, desk stamps

**Old:** Florida condo supply 8.2 months [November, MARCO]. CYPHER 27/40 and AEOLUS 13/30 [12/17]; GIBBS: last read 12/14.

**New:** Florida condo supply 8.2 months [November, MARCO]. Census Vintage 2026 [MARCO 12/21]: Florida's net domestic migration +63,565 (from +29,444), net international +19,914 (from +179,586); MAR-31 MISS. OZK took 808 Windsor on 9/29 (the Q3 foreclosure it reported in October): CONFIRMED 12/21 at the assessor's record (deed unread; an assessed value is not a market value); the separate Aperture claim UNVERIFIED. CYPHER 27/40 [12/17]; AEOLUS 13/30 [12/21]; GIBBS: last read 12/14.

### M1 (SUP) — 8. Metals

**Old:** Gold's three-week test NOT MET, by $0.41 on its fund leg (PROVISIONAL to Mon); gold stays 2, metals 13/20.

**New:** Gold's three-week test NOT MET, by $0.41 on its fund leg (the issuer's closes confirm it, MIDAS 12/21); gold stays 2, metals 13/20. The gold trust took in 14.24 t on 12/18, one day, no score moves. MIDAS-22 MISS: LME copper stocks 345,150 t [12/18, a mirror] against 350,000.

### M2 (ROT) — 8. Metals, correction

**Old:** **Correction:** on 12/16 copper fell 0.4% to $5.293 and gold fell 2.7% to $3,638.80; the last page had +0.4% at $5.34 and −1.60% at $3,678.40 (vendor bars since replaced).

**New:** (removed; the old text is in cold §55.A2)

### M3 (SUP) — 8. CREED

**Old:** FERT: last read 12/16; CREED: 12/13.

**New:** CREED [12/21, SEC loan tapes]: 81.2% of 2026 apartment conduit loans written at negative leverage; underwritten coverage at origination median 1.30x, none under 1.00x; CREED puts the risk in value and refinancing; 30/45. FERT: last read 12/16.

### O1 (SUP) — Missing links

**Old:** | Equity rally → credit | HY 371 [12/17], narrower with stocks | The 12/18 cell (Mon 12/21): under 365 completes QUBE's repair test |

**New:** | Equity rally → credit | HY 365 [12/18], narrower with stocks | QUBE's grade of the 12/18 cell at its 12/21 close routine (complete at 364 or lower); then the 12/21 cell (Tue 12/22) |

### T1 (ROT) — Thresholds, Credit, GATE-LIQ-076

**Old:** **GATE-LIQ-076 INDETERMINATE on its letter. Correction: the last page, and LIQUID's first memo of 12/18, said NOT MET, 1 of 3;** the CFTC now reports twice a week and the letter names a Tuesday report (row 942).

**New:** GATE-LIQ-076 INDETERMINATE, 1 leg met, no write-up owed [LIQUID 12/19; row 942 RULED A: both twice-weekly CFTC reports are graded, the cover test against the report seven days earlier].

### T2 (SUP) — Thresholds, Cards

**Old:** TERRY answered twelve desk packets on 12/18, NO CARD on all; Oracle stays WAIT.

**New:** TERRY: no card from the twelve packets of 12/18 or from its 12/21 answers; Oracle stays WAIT.

### T3 (SUP) — Thresholds, clocks

**Old:** PJM auction 12/22 (WATT-14, -15); Cable One and Car-Mart 12/21; GATE-FERT-G5

**New:** PJM auction 12/22 (WATT-14, -15); Car-Mart bids 12/29 and hearing 1/7 (BROCK, secondary); GATE-FERT-G5

### T4 (SUP) — Thresholds, clocks

**Old:** MIDAS-22 (LME copper stocks) 12/21; gold's next test

**New:** gold's next test

### T5 (ROT) — Thresholds, Open decisions

**Old:** - **Open decisions (brought current 12/20 00:13 ET 2026, after the day's rulings; the live list is `PROME/WILL_QUEUE.md` § OPEN):** OPEN with Will, decisions: 943 (adopt the bank-event wording; what proves a failed bank's depositors were paid, A or B), 940 (who owns uranium), 938, 935, 946 (start the overdue spine audit), 947 (follow-up to his 12/16 TERRY question), 948 (the 12/11 backup branch); hands: 941 (PJM key), 907, 858, 728, 929. Ruled since the last base: 934 A with four refinements (12/16), 939 A with two clarifications (12/17), and on Sat 12/19: 936 (a direction, carried to 945, not a completed ruling), 945 B with bounded edits, 944, 930 with two clarifications, 931 and 942 (recorded), 928 A with amendments (ESPN watch to Disney's fiscal 2027 full-year release), 937 A with clarifications (HANS's ECB line closes below 2.75%), 933 custom (VULCAN's memory score: escalation unchanged, a durable 3 to 2 recovery rule; no score moved).

**New:** - **Open decisions (midday 12/21; live list: `PROME/WILL_QUEUE.md` § OPEN):** one decision OPEN with Will: 951 (RED's calm-market VIX trigger RED-FT-06: retire or replace, by 12/31); hands: 941 (PJM key), 728, 858. Every decision row the 12/20 list showed open is ruled, row 950 too; hands 907 and 929 are closed (the old list: cold §55.A2).

### T6 (SUP) — Thresholds, calendar

**Old:** Mon 12/21: KRE ex-dividend (QQQ's estimated); the 12/18 high-yield cell; the Nasdaq-100 changes take effect.

**New:** Mon 12/21: KRE ex-dividend (QQQ's estimated); the Nasdaq-100 changes take effect.

### T7 (WORD) — Thresholds, calendar

**Old:** Thu 12/24: claims and row 936;

**New:** Thu 12/24: claims, with LABOR's Kill B rule as ruled in row 945 (B, bounded edits; DOCKET line 1723);

### T8 (WORD) — Thresholds, calendar

**Old:** Tue 12/29: LIQUID's gates and row 942.

**New:** Tue 12/29: LIQUID's gates (GATE-LIQ-076 under row 942 A).

### U1 (FIG) — Book state

**Old:** 17d since receipt

**New:** 19d since receipt

### KA (KOS) — Kill-on-sight, Ghawar

**Old:** the Ghawar heat as lost crude, "the Ghawar episode ended" before nights 21 AND 22 both read low, night 20 as a low night (NO READING, cloud), or an end as a repair (BRENT 12/18)

**New:** the Ghawar heat as lost crude, night 20 as a low night (NO READING, cloud), or the episode's end on night 22 as a repair (repair or shut-in not established, BRENT 12/19)

### KB (KOS) — Kill-on-sight, January hike

**Old:** January hike odds without naming the venue and read time (Kalshi 79, Polymarket 77.5, 10:15 ET 12/16, ORACLE)

**New:** January hike odds without naming the venue and read time (Kalshi 79, Polymarket 77.5, 10:15 ET 12/16, ORACLE), or HENRY's 42% as its current view (0.75, discretionary, since 12/19)

### KC (KOS) — Kill-on-sight, Huntington

**Old:** or the Huntington-only event as proof that data was taken or funding failed (REGINALD calls its evidence weak)

**New:** or Huntington as an event (a candidate with a caution, REGINALD 12/20), or as proof that data was taken or funding failed (REGINALD calls its evidence weak)

### KE (KOS) — Kill-on-sight, the LILAC

**Old:** the LILAC sinking as a Houthi attack, or GATE-FALCON-001 as fired (only its review override is TRIGGERED, FALCON 12/16)

**New:** the LILAC as sunk (UKMTO's update of 12/17: not sunk, on fire; FALCON 12/20), the attack on it as claimed or as a Houthi attack (unclaimed), or GATE-FALCON-001 as fired (only its review override is TRIGGERED, FALCON 12/16)

### KF (KOS) — Kill-on-sight, S&P official

**Old:** , or the S&P's 7,301.33 as official before FRED Mon 12/21;

**New:** ;

### KG (KOS) — Kill-on-sight, bank-wide

**Old:** or the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20)

**New:** the same lesser trouble at two or more banks as bank-wide (row 943 RULED 12/20; REGINALD, KREW, TERRY 12/20), two serious events as bank-wide merely because their dates or labels match (a shared cause or channel needs documented evidence; REGINALD's official-report and documented-stress routes stand), "no documented connection yet" as "confirmed unrelated", or KREW's odds as back while any serious event stays open (row 950 RULED 12/20)

### KH (KOS) — Kill-on-sight, high yield

**Old:** high yield's fall to 371 bp as credit leading or confirming a recovery by itself (it moved with stocks; HENRY, LIQUID 12/18)

**New:** high yield's fall to 365 bp [12/18] as credit leading or confirming a recovery by itself (it moved with stocks; HENRY, LIQUID 12/18), or QUBE's repair test as completed by the 365 print (QUBE: complete at 364 or lower)

### KI (KOS) — Kill-on-sight, United Fidelity

**Old:** (REGINALD ended the event 12/20 on the FDIC's no-loss statement; payment, and 12/02 as its date, stay REGINALD's inference)

**New:** (REGINALD ended the event 12/20 on the FDIC's no-loss statement, read in an archive copy; payment to brokered holders is not established, and 12/02 as its date is REGINALD's inference)

### KJ (KOS) — Kill-on-sight, the 12/18 strikes

**Old:** the Houthis' 12/18 strikes on Riyadh, Jizan or a gas plant as confirmed, or a hot Ghawar night 21 as proof of one (BRENT, FALCON)

**New:** the Houthis' claimed 12/18 strikes on Riyadh, Jizan or a gas plant as confirmed (BRENT, FALCON; the Jazan berth hit of 12/20 or 12/21 is a separate, ministry-confirmed event)

### KK (KOS) — Kill-on-sight, VIX official

**Old:** ; VIX 17.39 as official before Cboe posts it (VIOLET 12/18). Retirements and rewordings at this cut are named in cold §KOS.21-H.

**New:** . Retirements and rewordings at this cut are named in cold §KOS.21-H; amendment 2's changes, and seventeen entries it demoted verbatim that STILL BIND, in cold §KOS.21-A2.

### P1 (WORD) — Pointers

**Old:** §KOS through §KOS.21 binding except named retirements; §B.1/§D.2/§K/§K.1/§R/§R.2/§C/§S standing rules; §19.2R vendor defects. The prior base

**New:** §KOS through §KOS.21 and §KOS.21-A2 binding except named retirements; §B.1/§D.2/§K/§K.1/§R/§R.2/§C/§S standing rules; §19.2R vendor defects; §55.A2 holds the text rotated out at amendment 2. The prior base

### S1 (ROT) — Skip

**Old:** Unposted or pending at this cut: the 12/18 FRED cells (Mon 12/21; FRED's chart-download page refused this box at 10:20 ET 12/19, cause not established, and its keyed service answers), the 12/18 DTCC file, KRE's dividend amount, Japan's finance-ministry remarks of 12/18, India's urea result (not re-read since 12/16). PROVISIONAL, relayed or single-sourced: every 12/18 close from a vendor, the CoreWeave and Oracle 5-years, Brent's settlement and proxy, the Basra loading statement, the Hormuz insurance quote, the LILAC, the index-exit sizes (a model), Micron's call (transcripts), MOVE. Desks with no return since 12/16 or earlier: ZHAO, NEXUS, BROCK, YURI, FERT (12/16; HAWK and ORACLE returned 12/19); GIBBS (12/14); CREED (12/13).

**New:** Unposted or pending at amendment 2 (midday Mon 12/21): every 12/21 close and grade; FRED's 10-year for 12/18 (Treasury's par 4.98 stands); LIQUID's read of the 12/18 high-yield cell and DTCC file; KRE's dividend amount; Japan's finance-ministry remarks of 12/18; India's urea result (not re-read since 12/16). FRED's chart-download page refused this box at 10:20 ET 12/19 (cause not established; not contacted 12/21); its keyed service answered at 12:19 ET 12/21. PROVISIONAL, relayed or single-sourced: every 12/21 intraday figure, QQQ's 12/18 close, the two 5-year swaps, Brent's settlement and proxy, the Basra statement and pause, the insurance quote, the LILAC, the index-exit sizes (a model), Micron's call, MOVE, the Monarch report, Fitch's rate, Car-Mart's dates. No return since 12/16 or earlier: ZHAO, NEXUS, YURI, FERT (12/16); GIBBS (12/14).

### R1 (ROT) — 3. Credit, insurers

**Old:** **Insurers [12/19, SHADE]:** AM Best cut the Group 1001 insurers (Delaware Life, Clear Spring, Gainbridge) to B++ from A- on 12/18, under review negative, the third agency this month. Ladder rung (2) was already met; no score moves (20/30). An A- floor for annuity sales is NOT established (EquiTrust sells at B++); B+ is the next line. Fitch cut EquiTrust too (an excerpt only): one borrower network, two insurer groups, no loss shown at either. SHADE expects a slow squeeze to mid-2027, not a run (unscored); SHD-07, a cut below B++ by 6/30/2027, 25%.

**New:** **Insurers [12/19, SHADE]:** AM Best cut the Group 1001 insurers to B++ from A- on 12/18, the third agency this month; no score moves (20/30); SHADE expects a slow squeeze to mid-2027, not a run (unscored); detail in cold §55.A2.

### R2 (ROT) — 7. Banks, KREW's old view

**Old:** **KREW's old view ENDED as written; the new one has no direction. Its own error:** the ending test would have been met in 97% of past periods, so it says nothing about KRE.

**New:** KREW's old view ENDED; the new one has no direction (detail in cold §55.A2).

### R3 (ROT) — 7. Banks, where the bank-event rule lives

**Old:** [12/20: Will ruled row 943, A with amendments; the rule lives in REGINALD's `registry/BANK_EVENTS.md`, LIQUID's charter, TERRY's card template and KREW's `THESIS.md` § 3a]

**New:** [row 943, RULED 12/20; the rule's four homes are listed in cold §55.A2]

### R4 (ROT) — 1. Energy, older detail

**Old:** Hawiyah: no unusual heat at four clear passes, which does not settle the claim.

**New:** (removed; the old text is in cold §55.A2)

### R5 (ROT) — 6. AI capex, older detail

**Old:** Strain sits with small GPU clouds: Ornn's H100 rent index fell 14% in a week to $2.52 (noisy).

**New:** (removed; the old text is in cold §55.A2)

### R6 (ROT) — 5. Equity-vol, older detail

**Old:** The quarterly expiry passed without a shock.

**New:** (removed; the old text is in cold §55.A2)

### D1 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** any earlier print as the latest CoreWeave 5-year (latest 1,104 to 1,135 clean [12/17], DTCC, PROVISIONAL, LIQUID 12/18), or any other swap level as a 5-year;

**New:** (removed; the old text is in cold §55.A2)

### D2 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** the QQQ bounce-put card as live, ordered or filled, or its approval as covering a later idea (VOID and DEAD 12/18, TERRY), or the Fed card as approved or live (VOID, row 885);

**New:** (removed; the old text is in cold §55.A2)

### D3 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** any KRE order as placed, filled or live, or the KRE card as reinstated (void from 16:15 ET 12/15; both orders dropped, row 921 B), or the CoreWeave card as approved (PASS, row 901 C);

**New:** (removed; the old text is in cold §55.A2)

### D4 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** GATE-LIQ-069 leg 1 as a credit or funding event, or as caused by AI borrowers (LIQUID 12/15), or QUBE's stack as fired;

**New:** (removed; the old text is in cold §55.A2)

### D5 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** the 181,000 claims print as clean (Texas filings ran short, not attributed, LABOR), or Santander's "turn" as fired (missed by 0.02 point, OTTO);

**New:** (removed; the old text is in cold §55.A2)

### D6 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** QUBE's lower lean as standing (WITHDRAWN 12/17), or its 25% and 80% as evidence apart from price (QUBE 12/18);

**New:** (removed; the old text is in cold §55.A2)

### D7 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** Micron's report as naming a data-center order cut (none is named; some neocloud demand was "impacted", VULCAN 12/18);

**New:** (removed; the old text is in cold §55.A2)

### D8 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** a lower high-yield or CCC spread from the 1/04 cell as healing (CSC Holdings' index exit, LIQUID's model), or its range as a measurement;

**New:** (removed; the old text is in cold §55.A2)

### D9 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** copper's red as new selling or as a fresh alarm (the comparison line moves each day; a close at or under $5.288 would be new selling, MIDAS 12/18);

**New:** (removed; the old text is in cold §55.A2)

### R7 (ROT) — Stress dashboard, the 12/18 pull's table

**Old:** Source: PROME's one dashboard pull, 16:43 ET 12/18 (`PROME/plans/2026-12-18_heartbeat-55th-dashboard-pull.txt`), beside the owner reads; a settled or graded owner figure governs. Orientation only; never cited forward.

| Measure | Latest observation | Basis / limit |
|---|---|---|
| HY / CCC OAS | 371 / 1,354 bp [Dec 17] | FRED (LIQUID, HENRY) |
| Brent | Feb BZG27 90.0094 [Dec 18] | Settle-window proxy, vendor, not a settlement (BRENT); reported settlement $90.01 or $90.02 (relays); the pull's $90.40 is a vendor last |
| 2Y / 10Y / 30Y | 4.81 / 4.98 / 5.37 [Dec 18] | Treasury par, official (HENRY) |
| SOFR / SOFR−IORB | 4.17 / +2 bp [Dec 17] | FRED (REGINALD; the pull) |
| VIX / MOVE | 17.39 / 87.04 [Dec 18] | VIX: Cboe official (VIOLET 12/19). MOVE: one vendor, uncorroborated |
| KRE | $61.19 [Dec 18] | Vendor bar and Nasdaq (REGINALD, KREW) |
| QQQ / S&P 500 | $677.90 / 7,301.33 [Dec 18] | One vendor (QUBE); vendor, PROVISIONAL until FRED Mon (HENRY) |
| USD/JPY | 161.496 [Dec 17] | SAM, completed close; the pull's 161.80 [Dec 18] is not graded |
| Initial claims | 181,000 [w/e Dec 12] | DOL (LABOR) |

**New:** The 12/18 pull's table: cold §55.A2 (orientation only; its high-yield and S&P cells are superseded in channels 3 and 5). In no channel: SOFR 4.17, SOFR−IORB +2 bp [12/17, FRED]; MOVE 87.04 [12/18, one vendor, uncorroborated].

### R8 (ROT) — 1. Energy, older detail

**Old:** At least eight tankers were hit in a day around 12/16 (Reuters, unnamed sources). The cost shows in insurance: about 7% of hull value to cross Hormuz, from 5% (one broker, FALCON).

**New:** The cost shows in insurance (about 7% of hull value to cross Hormuz, one broker, FALCON).

### R9 (ROT) — 1. Energy, older detail

**Old:** Low heat fits a repair and also a shut-in, and no barrel was ever measured lost; OPEC's report about 1/14 is the first test of output.

**New:** Repair or shut-in is not established; OPEC's report about 1/14 is the first test of output.

### R10 (ROT) — 1. Energy, older detail

**Old:** The Houthis' 12/18 claims on Saudi refineries and a gas site are unconfirmed.

**New:** (removed; the old text is in cold §55.A2)

### R11 (ROT) — 3. Credit, older detail

**Old:** GATE-LIQ-069 leg 1 fired on the 12/16 cell and not on 12/17.

**New:** (removed; the old text is in cold §55.A2)

### R12 (ROT) — 6. AI capex, older detail

**Old:** The stock fell 6.2% on 12/18 [vendor] against ±6.9% priced.

**New:** (removed; the old text is in cold §55.A2)

### R14 (ROT) — 8. Metals, older detail

**Old:** Dollar index 106.44 [vendor].

**New:** (removed; the old text is in cold §55.A2)

### R15 (ROT) — 2. Rates, CARL

**Old:** The poorest 40% hold $22,732 a household in deposits [Q3, the Fed's model], less than CARL carried; score 52/70.

**New:** CARL 52/70 (its deposit figure: cold §55.A2).

### R16 (ROT) — Missing links, one row

**Old:** | Lower spreads → healing | CSC Holdings' index exit, sized by a model (LIQUID) | The 1/04 cell, read by LIQUID on 1/05 |

**New:** (removed; the old text is in cold §55.A2)

### R17 (ROT) — Book state, reconcile detail

**Old:** (the Fidelity rows are ANVIL's reconcile of Will's 12/02 intraday captures, commit 0772611286; the Robinhood section was reconciled to his 12/10 card, commit c3cf663f88, and is not in the book total; no newer Fidelity export)

**New:** (the Robinhood section is not in the book total; reconcile detail lives in that file's header)

### D10 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** any cause of the 12/16 to 12/18 rises in Brent or in stocks, of KRE's lag, or of the 12/17 fall in bonds, as established;

**New:** (removed; the old text is in cold §55.A2)

### R18 (ROT) — 7. Banks, older detail

**Old:** Large banks rose 0.98%: a regional gap, cause not established.

**New:** (removed; the old text is in cold §55.A2)

### R19 (ROT) — 6. AI capex, older detail

**Old:** The US put 47 firms on the Entity List, 43 chip-related; the promised data-center and chip-location rules are not out (VULCAN by 1/15: 55% and 40%, unscored).

**New:** The promised data-center and chip-location rules are not out (VULCAN by 1/15: 55% and 40%, unscored).

### R20 (ROT) — 8. Housing, older detail

**Old:** Mortgages 7.15% [12/17]; pending home sales −18.8% on the year [November].

**New:** (removed; the old text is in cold §55.A2)

### R21 (ROT) — Thresholds, MIDAS-23

**Old:** ; MIDAS-23 names a report date the new CFTC schedule does not produce (MIDAS: leave it)

**New:** (removed; the old text is in cold §55.A2)

### D11 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** small-bank deposits as steady through the whole December fall, or the H.8 as an all-clear (it ends 12/09 and misses 12/10 to 12/15; one bank would not show in it, REGINALD 12/18);

**New:** (removed; the old text is in cold §55.A2)

### D12 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** "Tokyo intervened" or "a rate check happened", the yen's jump of 12/17 included (cause not established, SAM 12/18);

**New:** (removed; the old text is in cold §55.A2)

### D13 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** any of BRENT's settle-window figures (latest 90.0094) as an exchange settlement, or the $85 lapse as "the thesis is broken" or as undone by a price back above it (no registered revert);

**New:** (removed; the old text is in cold §55.A2)

### D14 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** Cable One as in default, or its noteholders' receipt as confirmed (BROCK 12/16);

**New:** (removed; the old text is in cold §55.A2)

### D15 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** GATE-LIQ-076 as met or as NOT MET (INDETERMINATE, LIQUID 12/18);

**New:** (removed; the old text is in cold §55.A2)

### D16 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** ; PJM's lower load figures as falling demand, or its missing prices as a quiet grid (WATT 12/18)

**New:** (removed; the old text is in cold §55.A2)

### R22 (ROT) — Central judgment, older detail

**Old:** The Bank of Japan raised to 1.5% without a shock.

**New:** (removed; the old text is in cold §55.A2)

### R23 (ROT) — 1. Energy, older detail

**Old:** Russia's seaborne crude exports held up (OSP-11 FAILED, OSPREY).

**New:** (removed; the old text is in cold §55.A2)

### R24 (ROT) — Thresholds, calendar tail

**Old:** Thu 12/31: index rebalance; year-end grades. Mon 1/04: the first cell on the new index.

**New:** (removed; the old text is in cold §55.A2)

### D17 (DEM) — Kill-on-sight, demoted verbatim (STILL BINDS)

**Old:** the holiday ceasefires as in force before 12/24, or as naming energy sites, ports or ships (Russia's order covers all strikes on Ukraine but names none, YURI 12/16);

**New:** (removed; the old text is in cold §55.A2)

### B1 (WORD) — Banner

**Old:** (§KOS through §KOS.21 except named retirements)

**New:** (§KOS through §KOS.21-A2 except named retirements)

### R25 (ROT) — Missing links, one row

**Old:** | Tankers → oil supply | Insurance cost up; no barrel shown lost | An anchorage closed, a laden tanker lost, a stated halt (FALCON) |

**New:** (removed; the old text is in cold §55.A2)

### R26 (ROT) — 8. Housing, Lennar

**Old:** Lennar's fall in orders is mostly the market, its thin margin mainly its own (HOMER 12/17); KB Home on 12/22 is the next test.

**New:** HOMER: last read 12/17 (Lennar: cold §55.A2); KB Home 12/22 is the next test.

### R27 (ROT) — 6. AI capex, older detail

**Old:** VULCAN-189 TRUE.

**New:** (removed; the old text is in cold §55.A2)
