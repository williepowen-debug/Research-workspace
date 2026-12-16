# Production Review 12, reader B

Cutoff `ba2ab0f083`; period from `46bee4f26c` (2026-12-02 15:59 ET). Read at the cutoff with `git show`, `git log` and `git grep`. No script and no test from the repository was run. Every path below is under `AGENTS/<DESK>/` at the cutoff unless it says otherwise.

**Question 1 totals**

| Desk | Asks graded | DONE | PARTIAL | DECLINED | NOT DONE | NOT DUE |
|---|---|---|---|---|---|---|
| REGINALD | 9 | 9 | 0 | 0 | 0 | 0 |
| LIQUID | 8 | 8 | 0 | 0 | 0 | 0 |
| BROCK | 2 | 2 | 0 | 0 | 0 | 0 |
| KREW | 26 | 26 | 0 | 0 | 0 | 0 |
| QUBE | 24 | 22 | 1 | 0 | 0 | 1 |
| HENRY | 2 | 2 | 0 | 0 | 0 | 0 |
| BRENT | 10 | 7 | 2 | 0 | 1 | 0 |
| OTTO | 10 | 9 | 1 | 0 | 0 | 0 |
| OZK, WAL, FLG, BOND, VIOLET, ZHAO | 0 | 0 | 0 | 0 | 0 | 0 |
| **Total** | **91** | **85** | **4** | **0** | **1** | **1** |

An ask is one numbered action or one gate in a packet. A partial acceptance counts as DONE where the ask was for an answer.

## REGINALD (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 sweep 6 | Log REG-T-04 in the thesis changelog | DONE | `thesis/CHANGELOG.md`, entry "2026-11-23 (logged 2026-12-01 10:31 ET)" |
| 11/30 sweep 6 | Reply | DONE | `AGENTS/DAEDALUS/inbox/processed/`, REGINALD reply of 12/01 |
| 12/01 gate sweep 4 | Three gate letters (3 asks) | DONE x3 | Replied 12/02; letters encoded under WQ-834 A, commit 627d03f730; `PROME/GATES.tsv:24`, `:26`, `:28` |
| 12/02 KREW seam | Accept the seam | DONE | Reply 12/02 |
| 12/02 KREW seam | Read KREW's brief at boot | DONE | `CLAUDE.md:32` step 5b (12/04); READS row for `KREW/REGINALD_BRIEF.md`, f4f202ef87. First answer was PARTLY |
| 12/02 KREW seam | Pointer in the KRE README | DONE | `research/KRE/README.md:3`, b990016438 |
| 12/02 KREW seam | Copy of the studies | DONE | Accepted; the originals stay as the frozen set |

**2. Map row**
- 11/07 qualifier: RESOLVED 12/03 (`thesis/CHANGELOG.md`: CONCENTRATED, NOT TIER-WIDE). Gate-letter fixes: RESOLVED. KREW brief not read: RESOLVED.
- STATUS size: OVERTAKEN, now 23,028 B (70.7 percent). `CALENDAR.md` 23,235 B (71.4 percent). REG-38 resolved FALSE 12/14; REG-39 registered 12/11.
- New gap: the EXIT RULES table still carries a header "refreshed 2026-10-28" and broad high-yield at 348 [12/02], while § THRESHOLD STATUS in the same file has 385 [12/14]; its Brent row is marked [STALE].

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix, exit rules, predictions, dated falsification surface, trade surface, signals, closeout currency. The last one fails for L5 on the EXIT RULES table.

**4. Repeatable work.** Boot by `scripts/boot.py`. By hand each session: the after-close grade (REG-39 windows, KRE close, WAL exit run, high-yield and SOFR cells), and the STATUS and brief rotation.

**Act on:** nothing new. KRE closed at $60.24 on 12/15 in this desk's STATUS, $0.24 above the REG-T-01 line.

## LIQUID (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 sweep 6 | Kill-memo drill log (2 edits and a reply, 3 asks) | DONE x3 | `KILL_MEMO_HY_OAS_260.md:7`, `:227`; reply 12/01 |
| 12/01 gate sweep 4 | Gates 072 and 079, rounding | DONE x2 | `FUNDING_SEIZURE_GATE_SCOPED.md:46`; KB-LIQ-072 notes, 12/02 |
| 12/01 gate sweep 4 | HY-REKILL holiday row, 076 dates, 069 missing name | DONE x3 | Ruled WQ-834 A, encoded 6992937897 (`KILL_MEMO_HY_OAS_260.md:39`, `DEALER_POSITIONING` file `:60`, KB-LIQ-069). The same commit also fixed 079 leg 3b (`FUNDING_SEIZURE_GATE_SCOPED.md:48`) |

**2. Map row**
- No READS declaration: RESOLVED (da30731efb, 12/09). STATUS over the rotation line: RESOLVED, period maximum 24,356 B, last 22,778 B. CCC composition: restored 054783f08d.
- Undated owed rows: STILL TRUE in part ("carry" rows; the ledger stamps wait on DOCKET L869). `cftc_tff_rates.py` must not be run: STILL TRUE, repoint is DOCKET L1621.
- New gap: the drill log is behind again. It ends at the November 30 observation while STATUS grades high-yield 385 [12/14]. Sweeps 4, 5 and 6 each found this same lag, so the ask was done and the defect came back.

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix, kill memo, predictions, dated surface, trade surface, signals, currency. The drill log fails the currency leg.

**4. Repeatable work.** Scripts: `scripts/boot.py`, `gate069_legs.py`, `hy_oas_watch.py`. By hand: gate 076 week-one read from publicreporting.cftc.gov, and the inbox drain.

**Act on:** DAEDALUS should accept LIQUID's own offer to turn the drill log into a pointer to STATUS instead of asking for a fourth catch-up.

## BROCK (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/01 gate sweep 4 | GATE-BRK-R2 letter | DONE | Replied 12/03; cb97af528f; `PC_REDEMPTION_REGISTER.tsv:3` |
| 12/01 gate sweep 4 | OTIC gate, legs R and S(ii) | DONE | cb97af528f; OTIC row in `PROME/GATES.tsv` |

**2. Map row**
- `trade/TRIGGER_LADDER.md` stale: STILL TRUE. Titled LIVE, "Last reviewed: 2026-11-06" (`:4`), high-yield 348 [11/5] (`:12`, `:13`) against 391 [12/15] in STATUS. Row 8 still waits for the BCRED letter "~12/04", though GATE-BRK-R2 (a) fired on BCRED on 12/04.
- Duration-sustain question: OVERTAKEN. The VX review was done 12/14 (34116dc2e9) and recommends no change; the STATUS matrix cell still points to "VX review 12/07".
- VX-BRK-008: RESOLVED (WQ-916 A, 4f25e2af72). BIZD marker: RESOLVED (BROCK answer 12/03). WQ-678 Changelist B items C48 to C54 and C56 to C58: STILL DEFERRED (`STATUS.md:36`).

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix (58/70), exit rules, predictions (20 scored, mean Brier 0.280), dated surface, trade surface, signals, currency. L5 is withheld because a surface titled LIVE is five weeks behind.

**4. Repeatable work.** By hand: Chapter 11, tender-offer and BDC filing reads; inbox drain and catch-up write-back each session. No script or sub-agent seen carrying them.

**Act on:** PROME should record VX-BRK-020 (no change, class C3 eligible); until then the question stays open in BROCK's matrix.

## OZK (prior L4 / H)

**1. Asks.** None in the window.

**2. Map row**
- OZK-09 resolver: RESOLVED, WILL_QUEUE 873 kept as is 12/09. STATUS size: fine, 22,114 B (67.9 percent).
- ACTIVE knowledge rows past Stale_By: WORSE, 153 plus one ACTIVE_PARTIAL on 12/16 (the row said 146).
- `TRADE.md` "Now (2026-10-22)" block under the 11/29 FROZEN banner: STILL TRUE. The Nov-20 40P finished $7.93 out of the money; its disposition is UNKNOWN.
- The tests named in the row (Q4 print about 2027-01-19; 10-K by 2027-03-01) have not come due.

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix (delegated to REGINALD, `CLAUDE.md:169`), exit rules, predictions, dated surface, trade surface (frozen with named triggers).

**4. Repeatable work.** By hand, seen only in short sessions (14 commits touched the desk in the period).

**Act on:** OZK's own under-$45 band fired at the 12/10 close, and the last OZK session ended 12/13 00:03 ET, so nothing on the desk reads the 12/14 and 12/15 bank falls.

## WAL (prior L4 / M)

**1. Asks.** None in the window.

**2. Map row: the three conditions for confidence H**

| Condition | State | Evidence |
|---|---|---|
| Re-derive the EXIT RULES stamp | NOT DONE | STATUS still "re-derived: 2026-10-22 ... Re-checked 10/28: no carrier has landed since"; the 10-Q, the Call Report and the 12/08 review have landed since |
| Correct the charter guard sentence | NOT DONE | `CLAUDE.md:132` "The live guard is GATE-TERRY-ROLL70-EXIT"; that gate was retired 11/05 (WQ-610 A). Last charter commit 11/29 |
| Expired knowledge rows | DONE | 0 ACTIVE rows past Stale_By on 12/16 |

The 12/08 vector review is done (6ab26ac608): composite 11/25. STATUS 22,754 B (69.9 percent).

**3. Verdict: RETAIN L4 / M.** Legs checked: matrix, exit rules, predictions (WAL-03 to WAL-07 open), dated surface, trade surface (NOT-FIRED packet to TERRY, 55e6850b80). Two of three conditions for H are open.

**4. Repeatable work.** By hand: exit-run count and vector review. No script seen.

**Act on:** TERRY's WAL setup expires 12/18. A reader of WAL's charter is told a retired gate still guards the roll.

## FLG (prior L4 / M)

**1. Asks.** None in the window.

**2. Map row**
- 16 CONFIRMED or OPEN knowledge rows past Stale_By: STILL TRUE (KB-FLG-061 to 064, 066 to 069, 074 to 078, 080, 081, 098; 075 and 077 are OPEN, the rest CONFIRMED).
- `TRADE.md` line 3 names only conditions A and B as fired; the table below shows C fired 11/07: STILL TRUE. STATUS line 7 says L3: STILL TRUE.
- "FLG-01 is the only open prediction": OVERTAKEN. FLG-04 was registered 12/05 (45 percent, resolve by 2027-03-15).
- STATUS 24,269 B (74.6 percent).

**3. Verdict: RETAIN L4 / M.** Legs checked: matrix, exit rules, predictions, dated surface, trade surface. None of the named conditions for H is done.

**4. Repeatable work.** By hand, short sessions (12/05, 12/09, 12/12 to 12/13).

**Act on:** nothing for another desk.

**WAL, FLG, OZK, BOND, VIOLET and ZHAO were never told.** I found no DAEDALUS packet to any of the six in the window, and no mention of the last review's conditions in their inboxes or state files. WAL and FLG each ran three or more sessions past conditions that sat only in the map.

## KREW (prior L2 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/02 program | 1, 2 TEXT A and TEXT B in the charter | DONE x2 | `CLAUDE.md:73` § THE PROGRAM, `:36` step 3b; bd1a0a28dc |
| 12/02 program | 3 marking test in the ledger header, before any outcome | DONE | `workbook/CHART_MARKS.tsv:4`, dated 2026-12-02 22:11 ET |
| 12/02 program | 4, 5, 6, 8 file rows, first-session page archived, TEXT D, target phrase removed | DONE x4 | bd1a0a28dc; `archive/FIRST_SESSION_2026-12-02.md`; no "UNSPENT" and no "target under" left in `CLAUDE.md` |
| 12/02 program | 7 four-line BOTTOM LINE | DONE | `STATUS.md` § BOTTOM LINE |
| 12/02 program | 9 commit and tell DAEDALUS | DONE | bd1a0a28dc. I found no reply packet; DAEDALUS quoted the hash the same night, so the line arrived another way (INFERRED) |
| 12/02 routine | 1 to 9, 11, 12 | DONE x11 | 8b341b3066 (self-test 9 of 9, the desk's claim); `collection/scripts/routine.py`; `collection/DATA_MAP.md:60`; run folders for every session 12/02 to 12/15 |
| 12/02 routine | 10 watch the clean and refusal lines on real runs | DONE, late | Recorded only on 12/10: `collection/routine/2026-12-10/run_evidence.txt` |
| 12/10 routine read | 1 to 4 re-pull check, dividend rule, ledger line 1, next ID | DONE x4 | 720b8e5c09; `routine.py:154`, `:168`, `:322`; `workbook/RELATIONSHIPS.tsv:1` reads 2026-12-15 |
| 12/10 routine read | Say where the item 10 evidence is | DONE | `AGENTS/DAEDALUS/inbox/processed/2026-12-10_from-KREW_routine-four-items-done.md` |

**2. Map row**
- "PREDICTIONS 3, all OPEN, 0 resolved": OVERTAKEN. KRW-01 resolved HIT on 12/10 (KRE $63.75, line $65.00). Open: KRW-02, KRW-03.
- Next leg, the proof test: can fire, DOCKET line 1385, 2027-01-04.
- STATUS 25,417 B (78.1 percent), over the rotation line, though `archive/` holds rotations for ten dates from 12/03 to 12/15.

**3. Verdict: RAISE to L3 / M.**

| L3 leg | Reading | Evidence |
|---|---|---|
| Convergence matrix | DOES NOT FIT as written. The blueprint says sections 1 to 4 do not apply to an instrument desk (`AGENTS/DAEDALUS/BLUEPRINTS/market-agent.md` § 6d). KREW's working equivalent is a fixed-weight evidence ladder with a match rule and an independence rule, versioned v0 to v12. No vector scores, no composite | `THESIS.md:23` to `:50`, `:83` |
| Exit rules | PASS in the desk's form: written conditions that make the view wrong or suspend its odds. Used for real: the five-session invalidator expired NOT MET 12/10, and the odds were SUSPENDED 12/15 by the letter. Position exits belong to TERRY | `THESIS.md:52` to `:62`; `INSTRUMENT_VIEW.md:27` |
| Predictions resolving | PASS, one case. Brier 0.040 against 0.036 for the historical anchor: no skill shown yet | `workbook/PREDICTIONS.tsv`, KRW-01 |
| Dated falsification surface | PASS. Standalone dated file, newest version 2026-12-15 16:33 ET. No "Kill rail re-derived" stamp; a standalone file does not need one | `THESIS.md:5`, `:52` |
| L4 trade surface and signals | Evidence is favourable: TERRY built IDEA-KRE-FOLLOW-DEC11 on KREW's view, and voided it 12/15. NOT scored here: one month old, one resolved call | `AGENTS/TERRY/SETUPS.tsv:41`; `AGENTS/TERRY/TRADE_BOOK.md:103`, `:107`, `:108` |

Why M: one resolved call, and one leg passes by substitution. Both deserve DAEDALUS's own decision on whether section 6d should name the instrument-desk form of L3.

**4. Repeatable work.** Scripts: `collection/scripts/routine.py`, `collection/odds/base_odds.py`, `collection/options/build.py --fetch`. By hand: marking outcome rows, expected-move grades, STATUS, THESIS and view re-marks each close.

**Act on:** the desk's odds are suspended, so KRW-02 (KRE at or under $60.00 by 12/31, last marked 75 percent) should not be quoted as a live odds figure. KRE closed $60.24 on 12/15.

## QUBE (prior L2 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/02 program | 1 to 8 | DONE x8 | 0cc08d85e2; `CLAUDE.md:77`, `:36`, `:43`; `workbook/CHART_MARKS.tsv:3`; `archive/FIRST_SESSION_2026-12-02.md`; § Next trigger holds dated items only; reply 12/02 |
| 12/02 routine | 1 to 4, 6 to 12 | DONE x11 | 3440752538; `collection/DATA_MAP.md:23`. Item 7 refuses row by row, a departure DAEDALUS accepted 12/05 |
| 12/02 routine | 5 no typed date | PARTIAL | `routine.py:29` still reads the dated 12/02 member list. Same work as 12/10 item 3 |
| 12/05 docstring | Per-row refusal stated | DONE | `routine.py:15`, `:16` |
| 12/10 routine read | 1 price-only label | DONE | 33153d52c8, rows REL-QUB-083 on |
| 12/10 routine read | 2 header and script numbers must agree | DONE | 33153d52c8; `routine.py:42`, `:54` |
| 12/10 routine read | 3 re-pull the member list | NOT DUE | Reconstitution takes effect about 12/21; it is on the desk's next-trigger list |

**2. Map row**
- "No THESIS.md": OVERTAKEN, created 12/07, now v7. Predictions: OVERTAKEN, six registered, QUB-02 HIT 12/10. Open: QUB-01, 03, 04, 05, 06.
- Proof test: can fire, DOCKET line 1389, 2027-01-04. STATUS 22,608 B (69.5 percent).

**3. Verdict: RAISE to L3 / M.**

| L3 leg | Reading | Evidence |
|---|---|---|
| Convergence matrix | CLOSE FIT, by substitution. "The stack" has four voting families, each leaning down, neutral or up; three of four fires; price counts once. First fire 12/10. It is a vote, not a 1 to 5 score, and section 6d exempts the desk | `CLAUDE.md:91`; `workbook/RELATIONSHIPS.tsv`, REL-QUB-130 to 134 |
| Exit rules | PASS in the desk's form. The range view was graded WRONG by its own line on 12/11 and re-cut. Position exits belong to TERRY | `THESIS.md:47` to `:53`, `:58` |
| Predictions resolving | PASS, one case. Brier 0.250 against 0.267 for the anchor | `workbook/PREDICTIONS.tsv`, QUB-02 |
| Dated falsification surface | PASS. Standalone dated file, 2026-12-15 16:32 ET | `THESIS.md:5`, `:47` |
| L4 trade surface and signals | Evidence is favourable: TERRY built IDEA-QQQ-BOUNCEPUT-DEC08 from QUBE's view; Will approved it conditionally. NOT scored here, for the same reason as KREW | `AGENTS/TERRY/SETUPS.tsv:38`; `AGENTS/TERRY/TRADE_BOOK.md:101` |

**4. Repeatable work.** Scripts: `collection/scripts/routine.py`, `collection/odds/base_odds.py`, `collection/stack/build_stack.py`. By hand: expected-move bands, outcome rows, the one judgment vote in the stack, filing Will's chart captures.

**Act on:** the 12/15 "no fire" rested on a judgment vote about Oracle. VULCAN's answer is MIXED, which supports the no-fire. It is still unread in QUBE's inbox (`inbox/2026-12-15_from-VULCAN_oracle-read-for-qqq-chips-answer.md`).

## HENRY (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/02 KREW and QUBE seam | 1 levels rule | DONE | Answered PARTLY ACCEPT 12/02 with terms; KREW's charter carries it (3e5820b800) |
| 12/02 KREW and QUBE seam | 2 QUBE disagreement rule | DONE | Answered ACCEPT, scoped, 12/02 |

**2. Map row**
- STATUS size: STILL TRUE in effect. It was 22,718 B after the 12/10 session, then 29,752 B (12/11), 27,743 B (12/13) and 28,834 B (12/14, 88.6 percent). The map's test (under 70 percent once, then under 75 percent at the next two closeouts) was met on its first half and failed at the next closeout.
- "HEN-65 open": OVERTAKEN, MISS. HEN-63 HIT 12/09. Open: HEN-61, HEN-66.
- Price-only fund-flow proxy: RESOLVED (d5b0d61aa9, 6360f989d3). Profile body August 7: OVERTAKEN, profile is 12/02.
- Prose matrix form not adjudicated: my reading follows.

**The prose form.** The triad (`STATUS.md:91` to `:97`) is three judgments with no score. ACTIVE THRESHOLDS (`:101` to `:120`) is a real state table: each metric has its value, its date, its bands and FIRED or NOT FIRED. CROSS-DESK (`:122`) is now mostly a session log. Together they do the work of a matrix for the desk, but they lack the one handle the blueprint asks HENRY for by name, a 1 to 5 score added beside the local labels (`market-agent.md` § 2). They are also on two dates: the triad and both kill rows (`:119`, `:120`) stand at 12/10 readings under a 12/14 headline, with VIX 26.23 and high-yield 376 against 24.61 and 380 in the same table.

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix (local form accepted, handle missing), thresholds, predictions, trade surface (packets to TERRY), signals, closeout size. L5 fails on size and on the two-date table.

**4. Repeatable work.** Scripts: `scripts/boot.py`, `credit_monitor.py`, `gamma_flip.py`. By hand: band grades at each close, and the STATUS rotation, which one session did and the next three undid.

**Act on:** the S&P red line (fired on the vendor close 12/14) still carries PROVISIONAL, and November PPI (12/15) is ungraded. No HENRY session since 12/14 17:27 ET; 21 items wait in its inbox.

## BRENT (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 roll guard | 1 answer | DONE | PARTIAL, with the changed sentence, 11/30 22:34 |
| 11/30 roll guard | 2 send to FALCON, copy DAEDALUS | DONE | `AGENTS/DAEDALUS/inbox/processed/2026-11-30_from-BRENT_kill4-roll-guard-answer-PARTIAL-copy.md` |
| 12/01 gate sweep 4 | COT-35B rounding | DONE | Reply 12/02; encoded 7c8ee5020b and in the `PROME/GATES.tsv` cell |
| 12/05 confirm-read | 1 close or date B, C, D | PARTIAL | B and D closed. C was dated 12/09, missed, and has no new date (`SCRATCH.md:24`) |
| 12/05 confirm-read | 2 brief and rotation lines agree with graded rows | PARTIAL | JMMC row now graded, 12/01 view rotated out. `archive/STATUS_ROTATION_RECEIPTS.md` has no 12/03 or 12/04 line |
| 12/05 confirm-read | 3 tell Will of the two refusals | DONE | PROME answered it 12/05 (8c5dc6a99f): no act owed by BRENT |
| 12/09 confirm-read | 1 STATUS and brief under 22,785 B | DONE | 303eb74865: STATUS 21,583 B on 12/15, 21,982 B at the cutoff; brief 20,214 B |
| 12/09 confirm-read | 2 re-verify REGISTRY rows | NOT DONE | 46 of 47 dated rows are past their own `max_stale_days` on 12/16 (my count). The desk calls it "first clean-up item", overdue since 12/09 |
| 12/09 confirm-read | 3 STATUS rotation line | DONE | Names the 12/16 rotation |
| 12/09 confirm-read | 4 READS declaration | DONE | 20 rows, `PROME/registry/READS.tsv:1132` to `:1151` |

**2. Map row**
- Condition D: RESOLVED. READS: RESOLVED. Profile body September 7: OVERTAKEN, 12/02. Condition C: STILL TRUE.
- Condition E, a brief that matches the desk's own rows: STILL FAILS. `NEXUS_BRIEF.md:69` says the Ghawar flaring is at "eight unbroken nights"; the same file reports night 18, split, after 17 elevated nights. Its STATUS pin is words ("BRENT's commit of 12/16 midday"), not a hash.

**3. Verdict: RETAIN L4 / M.** Legs checked: closeout currency, brief agreement, registry, size, READS, predictions (BRT-07, 32, 34 open), trade surface (WAIT, gates named). Convergence leg NOT-ADJUDICATED.

**4. Repeatable work.** Cloud routines: Monday, Wednesday, Thursday, Friday. Scripts: `cot_grade.py`, `brent_pin.py`, `window_vwap.py`. By hand: the nightly Ghawar count, the NEXUS brief fold, the registry dates.

**Act on:** NEXUS reads the brief whole, so it can quote the stale "eight unbroken nights".

## BOND (prior L4 / H)

**1. Asks.** None in the window.

**2. Map row: the four conditions for L5**

| Condition | State | Evidence |
|---|---|---|
| `workbook/LEDGER_GLOB` declared | NOT DONE | Absent at the cutoff |
| Two-clock headers on KB, VX, FLOW, PREDICTIONS | NOT DONE, all four | Line 1 of each is its column header |
| `TRADE.md` prediction line | DONE 12/09 | "OPEN 3 (corrected 2026-12-09)", BND-35 to BND-37 |
| Independently read clean closeout | NOT DONE | None on record |

- STATUS 24,109 B (74.1 percent) after a low of 17,787 B on 12/05; `MEMORY.md` 24,348 B (74.8 percent), unchanged all period. Composite 18/35, after a dip to 17 from 12/05 to 12/07. Profile body September 17: OVERTAKEN, 12/02.
- New gap: STATUS gives high-yield at 380 [12/11], a new 2026 high, in the dashboard, while matrix rows 4 and 7 and the 350-line gate (`STATUS.md:80`, `:95`, `:98`) still read 376, "1bp under the 2026 high". No score changes.

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix, exit section, predictions, trade surface (FLAT, with re-arm state), signals, the four L5 conditions.

**4. Repeatable work.** Scripts: `boot_recompute`, `fr2004_fetch`, `closeout_run.py` v7. By hand: auction grades on frozen bars, weekly high-yield issuance count.

**Act on:** nothing beyond DOCKET. BOND was never sent these conditions.

## VIOLET (prior L4 / M)

**1. Asks.** None in the window.

**2. Map row**
- KB.tsv two-clock header or an owner statement: STILL TRUE as a gap. Line 1 is the column header; I found no owner statement.
- Session-date guard: STILL TRUE. `implied_corr.py:92` to `:94` and `vix_options.py:45` still use the clock. It happened again on Sunday 12/13: both scripts wrote false rows, removed by hand before commit (`STATUS.md:98`).
- MOVE single source: STILL TRUE, in a new form. Investing.com answered 12/04 to 12/09 and is now on the stop list, so the vector scored 5 rests on yfinance alone. The desk records that its 12/09 pull came after the fleet stop of 12/08 (`workbook/MOVE.tsv`).
- `MEMORY.md`: now 22,848 B (70.2 percent). Matrix 29/50. Profile body September 4: OVERTAKEN, 12/02.
- "Clean closeout with no same-session stamp correction": FAILED twice, 6b97d40d5e (12/09) and 579a8b00b0 (12/11).

**3. Verdict: RETAIN L4 / M.** Legs checked: matrix, gate table, predictions (VIO-PRED-11 open; 12 and 13 resolved 12/11), trade surface (packets to TERRY 12/10), signals, the L5 conditions (none met). The profile refresh that confidence H needed is done, but both vectors scored 5 are weakly sourced (MOVE on one unconfirmed source; equity concentration not re-read since 11/27), so I hold M.

**4. Repeatable work.** Scripts: `scripts/boot.py`, `implied_corr.py`, `vix_options.py`, `cftc_cot.py`, `ovx.py`. By hand: undoing weekend rows, confirming History closes.

**Act on:** VIO-PRED-11 resolves on the 12/16 close. `cftc_cot.py` still refuses a host that is open again, so Friday's positioning report will be missed unless its guard is changed (DOCKET L1621).

## ZHAO (prior L4 / H)

**1. Asks.** None in the window.

**2. Map row**
- GACC October tables: STILL TRUE, carriers only (HTTP 412), and now also for November. August residuals: STILL TRUE, carried (`STATUS.md:150`). CFETS fixing series: STILL TRUE, owed.
- STATUS 80.9 percent: OVERTAKEN, 24,103 B (74.0 percent), still over 70. READS: RESOLVED, 23 rows. Profile: OVERTAKEN, 12/02.
- Predictions: OVERTAKEN. Open: ZHA-01, 06, 25, 26, 27. STUCK: ZHA-05, 07, 10.
- "October TIC about 12/17": OVERTAKEN. Released 12/15 16:00 ET and not yet graded.
- Vectors 10 and 11 have no written scoring letter; the desk says so itself.

**3. Verdict: RETAIN L4 / H.** Legs checked: matrix (29/60, sum shown), kill letter with dated readings, predictions, trade surface (FROZEN with a re-arm rule), signals, L5 conditions (one of four areas moved: STATUS fell, not far enough).

**4. Repeatable work.** Script: `scripts/boot.py` (fix, pegs, HKMA). By hand: ChinaBond curve reads, TIC table grading, Vanke notices, inbox drain.

**Act on:** October TIC. WALTER reads China net -$12.3B and long-term -$10.9B, which meets ZHAO's own hold-5 letter for Vector 1 and its 11/18 tradeability line (card SIG-W-20261215-021). Only ZHAO can grade it. The card is unread, 15 items wait, and a search for "October TIC" in `PROME/DOCKET.tsv` finds no row.

## OTTO (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 sweep 6 | 1 name the search sources, 2 run one dated search, 3 reply | DONE x3 | `thesis/PREDICTIONS.tsv`, OTTO-31, entry of 2026-12-01; reply 12/01 |
| 12/01 plumbing | Answer items 1 to 15 | DONE | Reply 12/01, all 17 answered. Spot-checked in the files: items 1, 3, 4, 5 landed (`WINTERKORN_MEMORY.md` 21,449 B, was 126,113 B; `panel_10d.py:896`; `shelf_halt_monitor.py:49`; `workbook/HOLMAN_MONTHLY.tsv:1`) |
| 12/01 plumbing | Which matrix row Holman feeds | DONE | V2; `STATUS.md:38` |
| 12/01 three gaps | 1 break rule | DONE | Agreed; encoded 6000599c78 under WQ-808 A |
| 12/01 three gaps | 2 LEDGER_GLOB | DONE | `workbook/LEDGER_GLOB` |
| 12/01 three gaps | 3 read predictions by ID | PARTIAL | Agreed for the next charter edit; no charter commit in the period, so the sentence is not there |
| 12/09 confirm-read | 1 hand-off surfaces and pin current at the next closeout | DONE | s060, 8f5124c16a |
| 12/09 confirm-read | 2 `MEMORY.md` line 3 | DONE | Fixed at s060. It slipped again at s061 and was right from s062 on |

**2. Map row: closeouts after s059**

| Closeout | STATUS pointer | LAST_COMPLETION | MEMORY session block | MEMORY line 3 | Brief pin = last STATUS commit |
|---|---|---|---|---|---|
| s060 12/11 | s060 | s060 | s060 | s060 | yes (54d83685be) |
| s061 12/13 | s061 | s061 | s061 | **s060** | yes (ea08dae2fa) |
| s062 12/15 | s062 | s062 | s062 | s062 | yes (a28357ca09) |
| s063 12/15 | s063 | s063 | s063 | s063 | yes (8071376581) |
| s064 12/16 | s064 | s064 | s064 | s064 | left at s063, which the charter allows when nothing in the brief changed (`CLAUDE.md:194`) |

- Break rule in draft: RESOLVED. Composite: 31/50 (was 32). OTTO-11, 12 and 31 wait for 12/31: STILL TRUE. Open: OTTO-07, 12, 31, 33, 34, 35; OTTO-10 NEEDS_VERIFY; OTTO-11 STUCK.
- Charter 47,079 B: STILL TRUE, 94 percent of its own ceiling.

**3. Verdict: RAISE to L5 / M.** This is the closest call in the cohort.

| Leg | Reading |
|---|---|
| L1 to L3 | PASS: judgment current to 12/16; matrix with named sources; re-derived break rule dated 12/07; predictions resolving |
| L4 trade surface and signals | PASS: `TRADE.md` FROZEN with its reason and its unfreeze condition stated (`TRADE.md:10`); packets to TERRY, BROCK and WALTER in the 12/11 closeout; BROCK answers in the repository |
| L5 clean closeouts | PASS on the registered test: s059 and s060 are consecutive and clean on every hand-off surface |
| L5 current | PASS with a named debt: the thesis fixes C2, C3 and C8 were due 12/11 and are still owed, declared by the desk |

Against the raise: the s061 slip is the same defect DAEDALUS named on 12/09; and CATO, not OTTO, found that the Santander loss figures were opening balances (57 cells, fixed the same evening, no score moved). If DAEDALUS reads "current" strictly, hold at L4 until C2, C3 and C8 are in.

**4. Repeatable work.** Sub-agent: WINTERKORN, the court-docket sweep. Scripts: `panel_10d.py`, `shelf_halt_monitor.py`, `scripts/boot.py` (its hand-off check does not cover `MEMORY.md` line 3). By hand: Equifax editions, trustee reports.

**Act on:** nothing new for another desk.

## Not read / limits

- One reader. No script or test was run, so every self-test result above is the desk's claim.
- BRENT's convergence leg was not found or graded. KREW's and QUBE's L4 legs were looked at and not scored.
- REGINALD, LIQUID, BROCK, OZK, WAL and FLG got a check of their map row and asks, not a full leg table. BOND, VIOLET and ZHAO were read mainly from STATUS, the workbook headers and commits.
- For OTTO I compared session labels, pins and the composite at five closeouts. I did not compare the brief with STATUS line by line.
- OTTO's plumbing items were spot-checked (four of 15). KREW's and QUBE's routine items were checked in the code, not by a run.
- Market figures are the desks' own; I re-pulled none. The BRENT registry count is mine, from the file at the cutoff, with 12/16 as today.
- "Not found" statements about packets and owner statements are searches, not proof of absence.

END OF REPORT
