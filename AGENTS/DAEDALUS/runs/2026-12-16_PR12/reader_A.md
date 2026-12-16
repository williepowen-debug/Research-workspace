# Production Review 12, reader A

Cutoff `ba2ab0f083`; period from `46bee4f26c`. `path:line` means the file at the cutoff. "DOCKET:N" is file line N of `PROME/DOCKET.tsv`. No repository script or test was run.

## Question 1 totals

| Desk | Asks graded | DONE | PARTIAL | DECLINED | NOT DONE | NOT DUE | NOT-ADJUDICATED |
|---|---:|---:|---:|---:|---:|---:|---:|
| PROME | 105 | 85 | 3 | 2 | 7 | 6 | 2 |
| WALTER | 16 | 16 | 0 | 0 | 0 | 0 | 0 |
| ORACLE | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| DEWEY | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| TERRY | 18 | 13 | 0 | 0 | 0 | 4 | 1 |
| RED | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| NEXUS | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| CREED | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CYPHER | 13 | 11 | 0 | 0 | 2 | 0 | 0 |
| HANS | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| LABOR | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| CARL | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| MIDAS | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| SAM | 28 | 19 | 3 | 1 | 5 | 0 | 0 |
| **Total** | **201** | **165** | **6** | **3** | **14** | **10** | **3** |

## PROME (prior L4 / M)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| 11/30 sweep 5 | U1 items 1 and 2 | DONE ×2 | 62fb324c70 (HEARTBEAT amendment) |
| 11/30 sweep 5 | S1 re-cut the gate row | DONE | PROME/GATES.tsv:29, re-cut, RETIRED 12/09 |
| 11/30 sweep 5 | S2 | DONE | DOCKET:247 RESOLVED (WQ-843 B, parked by Will 12/04) |
| 11/30 sweep 5 | S3 index CoreWeave and HYG | DONE | DOCKET:1345 (CoreWeave indexed; HYG declined with a reason) |
| 11/30 sweep 5 | S4 mirror the grant in the charter | PARTIAL | Logged at PROME/AUTONOMY.md:43, :116, :117; no match in PROME/CLAUDE.md; PROME says the charter line is Will's |
| 11/30 sweep 5 | S5, S6, S7 | DONE ×3 | PROME/BOOT.md:72; PROME/WILL_QUEUE.md:44; DOCKET:1345 |
| 12/01 ladder sentence | put to Will | DONE | PROME/WILL_QUEUE.md:193 (WQ-803 A) |
| 12/02 KREW/QUBE completion | 2 items | DONE ×2 | DOCKET:1391, :1412; PROME/state/READS.tsv:882–947 |
| 12/02 KREW built | 7 items | DONE ×7 | PROME/ROSTER.md:120, :125, :271; AGENTS/_NETWORK.md:34, :105, :106; DOCKET:1385, :1391; PROME/WILL_QUEUE.md:185 |
| 12/02 QUBE built | 6 items | DONE ×6 | PROME/ROSTER.md:126, :272; AGENTS/_NETWORK.md:65, :107; DOCKET:1389 |
| 12/02 session completion | 3 items | DONE ×3 | DOCKET:1391 (item 1 overtaken: Review 11 ran the same day) |
| 12/02 Review 11 delivery | (1) close line 1196 item 7 | DONE | DOCKET:1196 lists only item 8 as remaining; no explicit closing line for item 7 seen |
| 12/02 Review 11 delivery | (2) memory promotion | DECLINED | Row still at memory/auto/INDEX_COLD.md:263; a flow-pass decision |
| 12/02 Review 11 delivery | (3) profiles | DONE | PROME/state/READS.tsv:948, :977, :1008, :1039 |
| 12/02 Review 11 grades | 4 items | DONE ×3, NOT-ADJUDICATED ×1 | f42fbd0d81; DOCKET:1412; DOCKET:1396. Item 2: the parts I checked are done; VIOLET and MARCO were not checked |
| 12/02 staleness rollup | BROCK, FERT | DONE ×2 | AGENTS/BROCK/workbook/FLOW.tsv:1–2; AGENTS/FERT FARM_ECONOMICS.tsv:1–2 |
| 12/02 staleness rollup | CORAL, WAL | NOT DONE ×2 | CORAL FL_ENROLLMENT.tsv:1 has no `# Cadence:` line; WAL PREDICTIONS.tsv:1 repeats the old phrase; DOCKET:1416 says both "ride" |
| 12/04 orch-log | 2 items | DONE ×2 | DOCKET:1410 |
| 12/05 WQ-851 | 2 items | DONE ×2 | PROME/state/READS.tsv:498, :499; 86416b165d; a3b7f8e844 |
| 12/05 line 1410 residue | 2 items | NOT DUE ×2 | Conditional on a trigger that has not fired |
| 12/05 scorecard | 2 items | DONE ×2 | a10b350ce4; 744 ORCH_LOG rows dated 12/05 or later carry `OK` |
| 12/05 session delivery | 2 items | DONE ×2 | PROME/state/READS.tsv:1131 on; memory/2026-12-05.md:45 |
| 12/09 boot dispositions | verify CYPHER's stop-note | NOT DONE | DOCKET:1360 records it as owed; no PROME check found. DAEDALUS's own read of 12/11 covers the substance |
| 12/09 reads re-attest | 2 items | DONE ×2 | PROME/state/READS.tsv:327; DOCKET:1619 |
| 12/09 self-review | 4 items | DONE ×3, NOT DONE ×1 (optional) | 33bbd8c226; PROME/WILL_QUEUE.md:119 (WQ-877 C). The optional wording fix in PROME's filed copy was not made |
| 12/09 WQ-877 applied diff; applied; Will's yes | 2 + 2 + 4 | DONE ×8 | 2a82c382bd; 49e869ed2b |
| 12/10 evening | 1 optional | NOT DONE | No evidence found |
| 12/10 KURA apply; SAM process; session delivery; TERRY check E | 3 + 2 + 1 + 1 | DONE ×7 | 23814942a0; 61ee98014f; 4ec88f5037; 7b514b1d92 |
| 12/10 Will direction | register it | PARTIAL | Filed as information (e017916cb1); no decision on a PROME surface seen |
| 12/10 WQ-886 built | 4 items | DONE ×2, DECLINED ×1, NOT-ADJUDICATED ×1 | DOCKET:1592; PROME's own three-case check not read |
| 12/10 WQ-886 ruled | 2 items | DONE ×2 | d0113771fa |
| 12/10 WQ-890 | 4 items | DONE ×3, PARTIAL ×1 | The row reads 108,000; `PROME/proposals/wq890-app-options.md` still says 103,000 |
| 12/11 and 12/13 line 1619 deltas | 2 + 1 | NOT DUE ×3 | Due 12/18; DOCKET:1619 |
| 12/11 row 900 notes | 3 items | DONE ×3 | 9a13f2699d; f1349cf24b; AGENTS/TERRY/PAPER_BOOK_DESIGN.md:128 |
| 12/11 WQ-896 design read | 3 items | DONE ×3 | fbf7652a54; 7f0786e16e |
| 12/12 base rate (three packets) | 1 + 1 + 2 | DONE ×4 | 185a39b671; bd682cdd32; 88fd8aefd3; 768afdeed6 |
| 12/12 closeout; 12/11 scorecard | 1 + 1 | DONE ×2 | b26eca45a8 |
| 12/12 guard standard | (1) ratify or not | NOT DUE | DOCKET:1636, PENDING, dated the cutoff day |
| 12/12 guard standard | (2), (3) tell KREW and QUBE | NOT DONE ×2 | DOCKET:1636 still PENDING although both desks had sessions 12/14 and 12/15 |
| 12/12 KRE thread notes | 4 items | DONE ×4 | 4b4daf801f; e91cab156e |

**2. Is the map row still true**

- Five sweep-5 items: RESOLVED (DOCKET:1345).
- SCRATCH cap pressure: RESOLVED (27,818 B).
- 12/02 deferred audit: OVERTAKEN; end-of-day closeouts 12/09 to 12/12, 12/14 and 12/15 record an audit (e212de1517, 7efebdb917, 9df0553869, 62f4f162a7, 01e4c7bf19, eeaeef0acd).
- New: the weekly spine audit is overdue. The last is `PROME/reports/2026-12-03_spine-audit-22.md`, 13 days before the cutoff; I found no DOCKET row for a 23rd.
- New: the Sunday 12/13 evening session was checkpointed, so its closeout gate and audit did not run (PROME/SCRATCH.md:6).
- Next_upgrade: the trigger is DAEDALUS's spine sweep 6, due 12/21, so it can fire, but PROME cannot run it. PROME's part is closeouts audited at the time (met on six end-of-day closeouts, not on 12/13) and its own weekly audit.

**3. Grade verdict:** RETAIN L4 / M. Legs checked: L4 (registry and gate rows live) and the L5 trigger, which has not fired.

**Others should act on**

- PROME: run spine audit 23 now; the weekly control is 6 days past its own limit.
- PROME: tell KREW and QUBE the two guard-standard asks at their next wake (DOCKET:1636).
- PROME: send CORAL and WAL their two ledger-header asks; the 12/13 sweep brief did not carry them.

## WALTER (prior L4 / H)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| Boot audit | 4 items | DONE ×4 | 12/05 reply packet (answers 1 and 2); AGENTS/WALTER/research/2026-12-05_walter-process-proposal/PROPOSAL.md:66–96 |
| Proposal review | 2 items | DONE ×2 | PROPOSAL.md:118–131, every condition adopted |
| Read-cap answer; installed | 2 + 3 | DONE ×5 | 86416b165d; a3b7f8e844; AGENTS/WALTER/registry/boot_basis_hashes.json:27 |
| WQ-849 D and E | 5 items | DONE ×5 | f107c8a8aa; 909bf3ef62; 2d13ecd97c; AGENTS/WALTER/tools/dispatch_card.py:274; design/BOARD_CONSUMPTION_SPEC.md:75; design/ROUTING_TABLE.md:10, :80 |

**2. Is the map row still true**

- READS attestation behind: RESOLVED (PROME/state/READS.tsv:177, 2026-12-14).
- Boots often end PARTIAL: STILL TRUE. I counted roughly 18 PARTIAL and 12 COMPLETE receipts from 12/02 to 12/16 by first verdict word; recount before quoting.
- SESSION_LOG 1,610,484 B: STILL TRUE, but it has no cap and is not a boot read.
- New: the charter rewrite (WQ-849 G, DOCKET:1467) was dated 12/15 and is not built; a new date has been asked of Will.
- Next_upgrade (confirm-read of the closeout): done here; re-cut.

**3. Grade verdict:** RAISE to L5 / M.

| Leg | Read | Result |
|---|---|---|
| L4 output consumed by others | BOARD rows actioned across this cohort's board logs | MET |
| L5 clean closeouts | Charter steps 7g–7k and 12–16 against 08041a5748 (12/15) and ab7a838155 (12/16): both rewrite LAST_COMPLETION, MEMORY, REGISTRY, SESSION_LOG, STATUS, checks.json and the delivery log | MET |
| L5 current | STATUS has one `## BOTTOM LINE`; delivery log 202 of 202 on 12/15 and 46 of 46 on 12/16 | MET |
| Gaps disclosed | Skipped step 7i and seven own errors named in the receipt | MET |

Confidence is M, not H: one reader, two closeouts, and the checks' exit codes are WALTER's own receipt.

**Others should act on**

- Will/PROME: the charter-rewrite date (WQ-849 G) has lapsed and needs a new one.

## ORACLE (prior L4 / H)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| Band-scan review | 3 items | DONE ×3 | AGENTS/ORACLE/tools/test_band_scan.py:30–38, :84–90; ef8ab00856; 22a05b685b |
| Gate-basis sweep 4 | 1 reply | DONE | 12/03 reply (3 FIX, 1 ALREADY-DEFINED), encoded at VX-ORC-12 |

**2. Is the map row still true**

- December FOMC path: OVERTAKEN (the Fed raised 25 bp to 4.00–4.25% on 12/09).
- Band-scan read owed: RESOLVED.
- Reduce-weight rule (AGENTS/ORACLE/CLAUDE.md:177) names no instrument: STILL TRUE; F1_BRIER.tsv has n = 6, mean 0.224.
- Daily grading has no owner: STILL TRUE (WQ-599). The last graded read is 12/14; the 12/15 and 12/16 pulls are ungraded.
- STATUS dashboard tables are still the 11/26 pull: STILL TRUE, and declared on the page.
- New: no January Fed gate is encoded; the laptop and desktop scheduled pulls collide (MAINTENANCE, 12/14).
- Next_upgrade: ORACLE cannot name the grading owner itself, so that leg is re-cut to what it can do.

**3. Grade verdict:** RETAIN L4 / H. Legs checked: role rubric, outside consumption, and the L5 "current" leg, which the 11/26 tables fail.

**Others should act on**

- PROME: name a grading owner for the daily pulls, or rule that they are collected ungraded.

## DEWEY (prior L4 / M)

**1. Asks applied:** no DAEDALUS packet in the window.

**2. Is the map row still true**

- Boot step 4 scans only `inbox/WALTER/` (AGENTS/DEWEY/CLAUDE.md:169): STILL TRUE. A commission left by another desk in `inbox/` is not in its boot read.
- Source Quality heading: 3 of 18 reports added in the period lack it (12/03 Collier out-of-state sales, 12/03 KRE follow-ups, 12/08 AI loan holders).
- Corrections after delivery: none of substance found. PROME's arithmetic check of the Arbor map and the Nvidia census found no error (964d8c9a54); Arbor gained an addendum and one count was corrected (32586ecd49).
- Next_upgrade (owed confirm-read): done below.

**3. Grade verdict:** RAISE confidence, L4 / H.

| Leg | Read | Result |
|---|---|---|
| L3 role rubric applied | Charter OUTPUT FORMAT, Source Quality, WALTER lane and CLOSEOUT against the period's reports | MET, with the 3 missing headings above |
| L4 consumed: OTTO | 133486d008 records the loan-level result against V6 (ML-OTTO-428), NO VERDICT, no score moved, as DEWEY labelled it | MET |
| L4 consumed: TERRY | a4695c1758 records the same test, +2.21 points, interval −1.54 to +6.25, NO CARD | MET |
| L5 clean closeouts | Not read end to end | NOT-ADJUDICATED |

**Others should act on:** nothing.

## TERRY (prior L5 / H)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| 12/01 gate-basis sweep 4 | reply per row | DONE | AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-TERRY_gate-basis-sweep-4-reply.md |
| 12/02 KREW seam | 3 items | DONE ×3 | 2026-12-02_from-TERRY_KREW-QUBE-seam-answers.md (all ACCEPT) |
| 12/02 QUBE seam | 4 items | DONE ×4 | Same packet; the open point (precedence) was ruled 12/02, PROME/WILL_QUEUE.md:182 (WQ-816 A) |
| 12/10 check E | (1) drop the carried line | DONE | AGENTS/TERRY/STATUS.md:23 ("closed today", 12/11) |
| 12/10 check E | (2) optional INDEX date | NOT-ADJUDICATED | The reworked cell was not identified |
| 12/11 WQ-896 draft | 3 items | DONE ×3 | 7f0786e16e; PROME/inbox/processed/2026-12-11_from-TERRY_close-grades-and-wq896-install.md:33, :96–98 |
| 12/12 WQ-904 script | (1) to (4) how to run it on a new card | NOT DUE ×4 | No new card since 12/12; Disney is a WORTH_A_LOOK row |
| 12/12 WQ-904 script | (5) template lines 5 and 87 | DONE | AGENTS/TERRY/TRADE_CARD_TEMPLATE.md:5, :87; 63397ea7e1 |

**2. Is the map row still true**

- CoreWeave 12/02 grade handed off; held packet named only in a commit message: OVERTAKEN. The 12/16 STATUS block names what is owed.
- STATUS size: OVERTAKEN (20,045 B).
- Next_upgrade leg "due rows performed or re-dated": the COMBO-GULF-ESCALATION review was due 12/15, is recorded "NOT done" and has no new date (STATUS, Carried line; 2f2c91e1ed).

**3. Grade verdict:** RETAIN L5 / H. Legs checked: cards and registry current, closeouts 12/15 (2f2c91e1ed) and 12/16 (7d80bce5ff) disclose what they left undone.

**Others should act on:** nothing beyond TERRY's own re-date of that review.

## RED (prior L5 / M)

**1. Asks applied** (12/02 staleness sweep 8)

| Ask | Result | Evidence |
|---|---|---|
| Re-stamp OUTCOME_SPEC after a spec review | DONE | AGENTS/RED/registry/OUTCOME_SPEC.tsv:1 (12/15) |
| Re-read VX-RED-012 or say why not | DONE | AGENTS/RED/workbook/VX.tsv, VX-RED-012 row (12/08, Flip_If NOT MET) |
| Header line on WATCHLINES | DONE | AGENTS/RED/docket/WATCHLINES.tsv:1 (12/15) |

**2. Is the map row still true**

- STATUS size: OVERTAKEN (22,359 B).
- OTTO's CHG-RED-059 reply unread: RESOLVED. A new OTTO companion read and a correction arrived 12/15 after RED's session; CHG-059 is due for re-review on 12/16.
- "WALTER's scan view is the only machine reader": PARTLY TRUE. No program outside RED parses RED's tables, so closing the state-token draft stands. WALTER's boot also reads RED's CALENDAR, CATALYSTS and, by row, the trigger registry (PROME/state/READS.tsv:139, :182, :191).

**3. Grade verdict:** RETAIN L5 / M.

| Owed read | Result |
|---|---|
| Charter BOOT and write-back | Read (AGENTS/RED/CLAUDE.md:35–81), long lines in part. W10 blocks a commit on rc 1 and rc 2 |
| Challenge table against canon | MATCH: the six open IDs, status tokens and re-review dates agree (STATUS:87–92; CHALLENGES.tsv) |
| Prediction tally | MATCH: 26 resolved, 6 ACTIVE in the ledger; STATUS:116 says 15 + 11 and 6 |
| closeout_check.py (a) to (e) | Read. Each compares STATUS with canon and fails on a mismatch; none looks at market-level cells |
| STATUS CURRENT ASSESSMENT | Two vintages in one file: the weights table gives high-yield spreads as 377 [11/25] (STATUS:20, :21, :23), the trigger table gives 380 [12/11] (STATUS:69, :71) |

Confidence stays M: the weights table is stale in the section the read was for, and I read its long cells in part.

**Others should act on**

- PROME: wake RED for CHG-059 and for VULCAN's Oracle 10-Q packets. CHG-057's row says to re-review early if the 10-Q names funding; the packet came 12/15 17:06 and is unread.

## NEXUS (prior L5 / M)

**1. Asks applied** (11/30 pin check): three answers and the reply, DONE ×4 (AGENTS/DAEDALUS/inbox/processed/2026-12-01_from-NEXUS_pin-check-three-answers.md).

**2. Is the map row still true**

- Cap 12 of 12 with two Will-ruled exceptions: STILL TRUE.
- Write authority not adjudicated: RESOLVED below.
- STATUS 22,783 B: OVERTAKEN (23,869 B, 73% of the read cap).

**3. Grade verdict:** RAISE confidence, L5 / H.

| Owed read | Result |
|---|---|
| Schema lines 1–7 and § 4.6 against the charter | BOUNDED. The cap covers any change to what a brief is; the next one forces a full re-spec that is Will's; each exception "approves that change only" (templates/NEXUS_BRIEF_SCHEMA.md:145 on). The charter repeats the cap (AGENTS/NEXUS/CLAUDE.md:122) |
| Read-cap of its declared whole reads | By file size, every single-file read is under 32,550 B; the largest is STATUS at 23,869 B. The checker itself was not run |
| Latest pass | 12/15 (0fc06de2f3): 31 briefs read, skipped steps named |

**Others should act on**

- NEXUS: rows M-09 and R4 (STATUS:22, :36) still carry Oracle's prepayments as $504M, down from $11,363M, without the correction. VULCAN's correction (12/15 17:08, unread in the inbox) says that is a net figure and that Oracle must refund $13.3B under a US rule: it is not evidence of US customers pulling back.

## CREED (prior L4 / H)

**1. Asks applied:** no DAEDALUS packet in the window.

**2. Is the map row still true**

- Convergence 30/45: STILL TRUE. n = 10 and mean Brier 0.306: not recomputed; nothing resolved in the period.
- Open predictions: now three by Status column (PRED-CREED-002, 008, 015).
- WQ-792 sentence owed: RESOLVED (a7aced5d0f). Inbox backlog: RESOLVED on 12/13; six WALTER cards have arrived since.
- Three stale STATUS lines: one RESOLVED (catch-up pointer), two STILL TRUE. The instrument table still says "re-stamped 2026-10-21", and the check row still says "run 2026-11-05" (STATUS:42) though the checks ran on 12/03, 12/05 and 12/13.
- New: STATUS is 26,173 B, 80% of the read cap.
- Next_upgrade spot check against the Trepp PDF: NOT-ADJUDICATED (no web use).

**3. Grade verdict:** RETAIN L4 / H.

| L5 leg | Result |
|---|---|
| creed_selfcheck.py | Header and check 1 read: it tests fire marks and row counts, not the dates STATUS states about itself |
| Clean closeouts (12/05, 12/08, 12/13) | Content and receipts good; the two stale lines survived all of them | 

**4. Repeatable work**

- Monthly Trepp tables and the mREIT cohort's 8-K and dividend checks: the main session, helped by `threshold_scan.py`, `s8a_relative.py` and `trepptalk_sweep.py`.

**Others should act on:** nothing.

## CYPHER (prior L2 / M)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| 11/30 sweep 6 | 3 items | DONE ×3 | 12/01 reply; 11cd9ab83a |
| 12/02 profile | "You own" table; boot-card reads | DONE ×2 | AGENTS/CYPHER/CLAUDE.md:41–47, :13 |
| 12/09 stop note | 6 items | DONE ×6 | 8231c29487; c952813d86; AGENTS/CYPHER/boot.py:340–360 |
| 12/11 diff read | 2 optional | NOT DONE ×2 | boot.py:340 still lets the reason run past a `\|`; no future-date test in `_recheck_stop()` |

**2. Is the map row still true**

- No prediction resolved: STILL TRUE. All eight are OPEN: CYP-03, 05, 06, 07, 08 (12/31), CYP-01 (1/08), CYP-02 (1/31), CYP-04 (4/30/2027).
- Composite 25/40: OVERTAKEN (26/40 raw, 17/40 adjusted, 12/15).
- WAVE-2026-10 mechanical: STILL TRUE. New: WAVE-2026-12 opened 12/15 with rows 1 and 2 fired and no bank named.
- CYP-08's interim count (57 on 12/11) is past its line of 50; it still resolves only at the 12/29–12/31 pull.

**3. Grade verdict:** RETAIN L2 / M. Legs checked: every L3 leg except a resolved prediction passes; that one cannot fire before 12/29.

**4. Repeatable work**

- 14-day incident re-checks and EDGAR 8-K searches: the main session, prompted by `boot.py`. The stop note now takes settled rows off the clock.

**Others should act on:** nothing.

## HANS (prior L5 / H)

**1. Asks applied** (11/30 sweep 6): C-4 re-graded, date stamped, reply sent, DONE ×3 (AGENTS/HANS/thesis/KILL_TREE.md; 2026-12-02_from-HANS_sweep6-c4-regrade-done.md).

**2. Is the map row still true**

- WQ-806 A waiting to be encoded: RESOLVED 12/05 (5c137cbbae; registry/THRESHOLDS.tsv:17).
- THRESHOLDS.tsv 29,645 B: RESOLVED (23,523 B, 72%).
- TTF levels are vendor bars: STILL TRUE.
- Open predictions, whole list: HNS-08, 11, 12, 13, 15, 16.
- New: `closeout_check.py` timed out at 300 seconds on 12/13; its steps were run one by one (399c52e25a).

**3. Grade verdict:** RETAIN L5 / H. Legs checked: kill tree re-graded 12/10, both conditions of the prior Next_upgrade met early, 12/13 closeout receipt.

**4. Repeatable work**

- Levels, storage and spread refresh at each boot: `boot.py` and `fetch_eu.py`, then hand transcription by the main session.

**Others should act on:** nothing.

## LABOR (prior L5 / H)

**1. Asks applied:** no DAEDALUS packet in the window.

**2. Is the map row still true**

- Composite 22/80: OVERTAKEN (24/80).
- Grades due 12/03 and 12/04: RESOLVED. LAB-20, 22 and 24 TRUE, LAB-18 FALSE. Open, whole list: LAB-08, LAB-12.
- ISHM packet: RESOLVED (in inbox/processed).
- STATUS at the rotate line: RESOLVED (22,766 B, under 70%).
- Charter 47,819 B: STILL TRUE, 96% of its 50,000 B ceiling.
- New: LABOR has no READS declaration and offered on 12/13 to write one if PROME sends the form.

**3. Grade verdict:** RETAIN L5 / H. Legs checked: all three sustain conditions, met at 24c92001ab.

**4. Repeatable work**

- Each weekly or monthly print is graded off a frozen card by the main session, with `fetch_primary.py` and the card checkers.

**Others should act on**

- PROME: send LABOR the READS form (DOCKET:1196 item 8).

## CARL (prior L5 / M)

**1. Asks applied** (12/02 staleness sweep 8): DONE ×4, all in fb9e5cad61.

| Ask | Evidence |
|---|---|
| POLLY Allstate row | sub_agents/POLLY/workbook/CARRIER.tsv:2 (stale, refresh owed, no date set) |
| STUE court dates | sub_agents/STUE/workbook/TIMELINE.tsv:57, :58 (outcome unknown; recorded dismissed) |
| GIG platform prints | sub_agents/GIG/workbook/PLATFORM.tsv:2 (points to KB-CARL-600) |
| DOC headers | sub_agents/DOC/workbook/COVERAGE.tsv:1, ML.tsv:1 |

**2. Is the map row still true**

- Score 52/70: STILL TRUE. Twelve open predictions: STILL TRUE, the same list (CRL-10, 12, 13, 20, 22, 23, 28, 29, 30, 31, 35, 36).
- TEAM.md dates DOC and GIG to August 10: STILL TRUE (TEAM.md:51, :52), while their own files say 10/28 and 10/29.
- STUE STATUS 69,632 B: STILL TRUE. Ledgers behind STATUS: now 26 by CARL's own receipt (SCRATCH).
- STATUS size: 23,368 B, 72%.

**3. Grade verdict:** RETAIN L5 / M.

| Owed read for Conf H | Result |
|---|---|
| Whole read of DOC, GIG, STUE | NOT-ADJUDICATED: heads and ledger headers only |
| TEAM.md roster rows | NOT MET |
| Open prediction windows | No hard date passed. CRL-29's November re-check is recorded (11/26) |
| STATUS under 75% | MET |

**4. Repeatable work**

- Auto-loan trust reports, card and student-loan releases: the main session, with `abs_monitor.py` and the docket counters. The sub-desks have had no data refresh since 11/14 or earlier.

**Others should act on:** nothing.

## MIDAS (prior L5 / M)

**1. Asks applied**

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| 12/05 | Rewrite NEXUS_BRIEF; fix the minor lines | DONE ×2 | 089b1b9ab4; upgrades/2026-12-09_L5_CONFIRM_READS.md:15 |
| 12/09 | State rotation cost and measure it in the next rotating commit | DONE | d7a4153035 (12/11) |

**2. Is the map row still true**

- Composite 11/20 and open list MIDAS-12, 18, 19, 22, 23: STILL TRUE.
- NEXUS_BRIEF unrewritten: RESOLVED (current to 12/15).
- New: WQ-918 was ruled B on 12/15; the packet is in the inbox and not yet encoded.

**3. Grade verdict:** RETAIN L5 / M.

| Owed confirm-read | Result |
|---|---|
| 12/11 closeout (d7a4153035) | Clean; charter step 4b stated and measured |
| 12/13 closeout (7c44d953a1) | Clean; destination stated, no measurement |
| 12/15 closeout (552427b8a8, 837c8657a9) | STATUS text was moved to the archive; neither commit states the cost or a measurement, which step 4b (CLAUDE.md:56) requires |

The step was done once when asked and then lapsed, so Conf H is not supported.

**4. Repeatable work**

- Daily closes, ratios and band reads: `metals_watch.py` and the COT scripts, with the main session grading.

**Others should act on:** nothing.

## SAM (prior L4 / H)

**1. Asks applied** (all dated 12/10)

| Packet | Ask | Result | Evidence |
|---|---|---|---|
| KURA backlog sort | 3 items | DONE ×3 | AGENTS/SAM/MAINTENANCE.md:15 (59 asks ruled) |
| KURA design view | 4 items | DONE ×4 | 2026-12-10_from-SAM_kura-v2-owner-view.md |
| Revision 2 receipt | 2 items | DONE ×2 | 7a0864f692 |
| WQ-890 changeover | 4 items | DONE ×4 | 7a0864f692; 81820f5a24; 2026-12-10_from-SAM_kura-v2-m3-committed.md |
| Process analysis | 1, 5, 7 | DONE ×3 | board_log.tsv:485; 5 and 7 made moot by KURA v2 |
| Process analysis | 3, 6, 8 | PARTIAL ×3 | scripts/boot.py:52–80 prints KURA only; the KURA parts of 6 and 8 are moot, METSUKE_MEMORY.md:472 is still OPEN and that file is 366,647 B |
| Process analysis | 2, 4, 9, 10 | NOT DONE ×4 | No "REVIEW DUE" in scripts/boot.py; CLAUDE.md:180–191 still holds the threshold table; no closeout record file; `--orient` undecided |
| Pull and push | (1) optional sentence | DECLINED | MEMORY.md:66 gives the reason |
| Pull and push | (2) leave METSUKE alone | DONE | WQ-887 C |
| Script facts | 1, 3 | DONE ×2 | MEMORY.md:67 |
| Script facts | 2 re-map `orientation()` with a test | NOT DONE | MEMORY.md:67 |

All five NOT DONE items wait on a "repair session" that has no date.

**2. Is the map row still true**

- SAM-33 and SAM-43 open: STILL TRUE, the whole list.
- STATUS 73%, MEMORY 71%: now 72% (23,476 B) and 65% (21,229 B).
- Boot ends in a failure code on the Tokyo Tanshi chart: cause STILL TRUE (script unchanged); runs since 12/10 not counted.
- KURA v2: first run graded, 6 of 6 asks applied. RECONCILIATION.md dated June: STILL TRUE.
- Charter threshold table differs from the thesis: STILL TRUE.

**3. Grade verdict:** RETAIN L4 / H.

| L5 gate leg | Result |
|---|---|
| Registered BOJ or USD/JPY prediction with a date | MET (SAM-43, resolves on the 12/18 decision) |
| CALENDAR and CATALYSTS in step, read by an outsider | MET in this read: the same 24 dated events in both, 12/17 to 1/29 |
| STATUS and MEMORY under 70% | NOT MET: STATUS is 72% |
| Convergence leg of L3 | No convergence matrix located in STATUS, THESIS, the charter or VX; carried from the prior row, needs a ruling on what counts |

**4. Repeatable work**

- Workbook upkeep: the KURA sub-agent, prompted by boot. Dockets and memory checks: KOYOMI and METSUKE, on command.
- The daily Tokyo Tanshi chart review: the main session, by eye.

**Others should act on**

- SAM: set a date for the repair session. The charter still says USD/JPY under 147 means "Forced carry unwind" while the thesis calls it an investigation level, with a Bank of Japan decision on 12/18.

## Not read / limits

- No script, test or checker was run. Return codes are the desks' own receipts; sizes are from git.
- Not read whole: CARL's DOC, GIG and STUE; RED's and CREED's long STATUS cells; DEWEY's closeouts end to end.
- Not checked: CREED's figures against the Trepp PDF; PROME's own WQ-886 test; the VIOLET and MARCO parts of one Review 11 ask; CREED's Brier.
- Asks marked optional by DAEDALUS are graded like the rest, so some NOT DONE rows are not defects.
- WALTER's boot receipt counts are approximate.
- One reader; no second reader checked this file.

END OF REPORT
