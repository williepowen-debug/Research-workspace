# BOND -> PROME: 10-year reopening 12/08 cleared clean; HY 363 holds the credit score at 4; runner v5 fixed and tested, not verified

**Written:** 2026-12-08 14:04 EST (`date`), BOND, one-touch due-row session (D:L1499, D:L1321). Claude Code `claude-opus-5-5`, launched by PROME (prome-92) from `PROME/`; boot files read through `PROME/tools/boot_read.py` to eof: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 6, `PROME/COMPLETION_SPEC.md` 4. No pull, no push.

## Conclusion in plain words

Treasury's $39 billion 10-year auction on 12/08 went well by every bar BOND locked on 12/03. Foreign and fund buyers bidding through banks took 73.4% of it, dealers were left with only 4.0% (the second-lowest share in the past year of 10-year sales), and demand covered the offer 2.64 times. Nothing fired. BOND's unscored view before the sale was "clean about 65%, a demand miss about 35%": clean happened. It is the third clean sale in a row on BOND's counter, which changes no score (auction health is already 3, and no written rule takes it lower). For the long end this week it says buyers still show up for 10-year paper near 5%, but in a week when stocks and junk bonds are falling a safe-haven bid helps any Treasury sale, so it does not yet show that foreign demand has come back for good; the 30-year sale on Thursday is the harder test. Junk-bond spreads widened again to 3.63 points on Monday 12/07, a second close above the 3.50 line, so the high-yield score stays 4 and BOND's total stays 18 of 35. Credit and stocks are falling together; credit is not leading. Nothing here is a trade: the TERRY packet says no investment implication, and why.

## Facts

| Item | Value | Bar (frozen 12/03 unless stated) | Grade | Source, date |
|---|---|---|---|---|
| 10Y-R `91282CRX1` stop-out (high) yield | 4.977% (median bid 4.930, low 4.500; 14.77% allotted at the high) | none (no yield bar) | n/a | TreasuryDirect TA_WS record, posted 13:03:10 ET 12/08, read 13:03 ET |
| Tail or through vs when-issued | NOT ESTABLISHED | retired 7/28: Treasury publishes no when-issued yield | none | no wire tail found at 13:04 ET; vendor ^TNX 4.98 at 13:10 ET is an intraday vendor yield, not a WI |
| Indirect, % of competitive ($38.785B) | 73.41 | I′ 64.34 (reopening-only alt 66.32); OLD min 61.23 | NOT FIRED (+9.07pp) | same; recomputed from the raw record |
| Direct | 22.59 | descriptive | n/a | same |
| Dealer (primary dealers) | 4.00 (bid $53.979B, awarded $1.552B) | OLD max 13.38 | NOT MET (−9.38pp); below every window print but 2.54 | same; window list computed 12/08 |
| Bid-to-cover | 2.64 (103.073 / 39.000) | cover min 2.39 | NOT FIRED (+0.25) | same |
| Overall | REGISTERED CLEAN; counter 2 → 3; auction health holds 3 | WQ-536 A | KB-BND-655 | `grade_auction.py --frozen-bars` |
| BOND's unscored view | clean 65% / I′ fire 35% | — | clean happened (squared error 0.1225 on the clean probability) | SCRATCH 12/07 |
| 20–30Y buyback 12/08 | offered $15.971B (2.66x the $6B cap), accepted $0.910B (15.17% of cap), 6 of 36 CUSIPs; Treasury turned most offers down on price | F2 on-the-run cut: recent share >50% | OFF-THE-RUN (0.00%), tenth of ten; routed to RED | FiscalData, read 14:03 ET 12/08 (KB-BND-661; e3f72f35c4) |
| ICE HY OAS 12/07 | 363bp (+8 from 355 [12/04]); CCC 1364; IG 96 | 350 line; step-down needs two consecutive closes at or below 350 (WQ-832 B) | VX-BND-02 stays 4; composite 18/35 | FRED first published, read 13:07 ET 12/08 (KB-BND-656) |
| VIX 12/07 | 23.26 | VX-BND-07 needs HY in 335–360 and VIX under 20 | NOT MET; score 2 | FRED VIXCLS (VIOLET owns the close) |
| Treasury par 12/07 | 2Y/10Y/30Y 4.79/5.01/5.37, flat on the day; real 10Y 2.89 | — | KB-BND-657 | Treasury current-month CSV, read 13:04 ET 12/08 |
| TERRY packet (step d) | no registered fire with dealers above max, so "supports no investment implication, and why" | — | sent | `AGENTS/TERRY/inbox/2026-12-08_from-BOND_10y-reopening-clean-no-investment-implication.md` (45a9fccc52) |

## Forward view (unscored; not registered)

- **30-year reopening Thu 12/10 (`912810UY2`, $22B, I′ bar 63.89, dealer max 14.74, cover min 2.30):** clean about 70%, unchanged. For: the 11/12 original cleared at 68.11, and both December sales so far cleared well above their bars. Against: the 30-year is where buyer depth is thinnest, and the haven bid that helped today can leave if equities settle. A fire with direct bidders taking the gap would be substitution, not a demand hole. DOCKET line 1500; not pre-graded.
- **Long end this week:** expect the 30-year to hold above 5.00% (run of 105 sessions) through the Fed on 12/09. What would change my mind: a 30-year I′ fire with dealers above 14.74 (the composition-failure shape), or the 30-year yield rising while the Fed path stays still (term premium, not policy).
- **Credit:** a return of VX-BND-02 to 3 needs two closes at or below 350 from 363: about 10% before 12/11. A 5 needs a shown issuance freeze, not a level.

## Inbox and the funding lapse

`python3 PROME/tools/inbox_census.py BOND`: **before top-level 2 · WALTER/ 2; after top-level 0 · WALTER/ 0.** PROME funding-lapse notice and WALTER SIG-W-20261207-015 → KB-BND-659; SAM's Japan 30-year grade (AMBIGUOUS, cover 4.432, tail 1.3bp) → KB-BND-658; WALTER SIG-W-20261208-007 row 1 (Steno: debt limit binds February) → KB-BND-660, combo:LIQUID/funding; row 2 is VULCAN's. Committed 10ce6d399d (integration) and 55181e31e1 (moves, board_log 2 rows).

**Rows CONDITIONAL on a lapse from Sat 12/12** (KB-BND-659; docket notes added): Treasury's 12/17 auction announcement and the 20Y-R 12/22, 5Y TIPS-R and FRN-R 12/23 and 2Y/5Y/7Y 12/28–12/29 sales (the Fiscal Service FY2026 plan keeps auctions going; the FY2027 plan was not found, per HENRY); the 12/22 10–20Y buyback; Treasury's daily par and real curve after 12/11 (no lapse plan found that names it; the DO plan seen only as a search result); and BND-35, which grades on Treasury's 12/31 curve row and is VOID if none is published by its ceiling. **Unaffected** (Federal Reserve or private): FOMC 12/09, the 12/10 30Y-R and H.4.1 (before the lapse), FR2004 and BND-36, H.15 and ICE via FRED, Freddie Mac PMMS and BND-37. Next row DOCKET line 1500 (Thu 12/10) not pre-graded.

## Closeout-runner repair (D:L1321): option (i)

**Why (i), by my own written condition:** the row's quiet-tree condition exists because the C12 freeze and `--verify` read the shared tree and index. The two defects sit in pure classifier functions (`self_hits_split`, `classify_self_consumer`) that test in isolation, so fixing them does not depend on a quiet tree; only the clean end-to-end closeout run does. Acceptance conditions were written before the edit: `AGENTS/BOND/analysis/2026-12-08_due-row/RUNNER_REPAIR.md` (A1 to A6, neighbours considered).

| State | What |
|---|---|
| **IMPLEMENTED** | `monitors/closeout_run.py` v5 (7c59078169): records split on "\n" only, the producer's `print()` delimiter (FF, VT, FS/GS/RS, NEL, LS, PS inside a quoted line no longer shift the pairs); CLOSEOUT_LOG.tsv matched exactly, closeout_runs/ by directory prefix, a ".." path never exempted; a hit-shaped line after a block's stated pairs marks the parse incomplete (fail closed); display context uses the same delimiter. |
| **TESTED (by BOND, the author)** | selftest 69 of 69 (the 41 earlier fixtures unchanged, 19 new, 9 run on the real `scripts/consumer_check.py` `report()` output captured as the runner captures it). CATO's `reproduce.py` after the edit: all five known wrong RAN results now FINDINGS, both controls unchanged (`cato_reproduce_after.json`). The new checks run against the old code fail 20 of 21 (the one pass is a control), so they detect the defects (`falsify_old_code.txt`). `monitors/test_monitor_repairs.py` 28 OK. |
| **INDEPENDENTLY VERIFIED** | NO. PROME arranges a reader who writes its own counterexample. |
| **STILL UNRESOLVED** | (1) the clean closeout run end to end with `--verify` FREEZE MATCH at a quiet tree: a standard run at 13:16 ET returned every mechanical step RAN and `--verify` FREEZE MATCH while other desks were committing (v4 already keeps HEAD out of the digest); but no superseded figure was declared, so the consumer-check step was NOT-APPLICABLE and the repaired self-scan path was not exercised in a live run. That end-to-end exercise needs a session that declares a superseded threshold, score or band. The final run of this session is reported in the closing message. (2) the dated-records false alarms (12/07: 14 live-surface hits for 17/35, mostly dated October analysis records, the CHANGELOG and two KB rows that truly said 17 of 35 then): not repaired, no historical text rewritten, no directory exempted; options for PROME in RUNNER_REPAIR.md: declare only thresholds, bands and splits with `--superseded`, or one file-level dead banner per dated evidence folder (the producer's own mechanism); (3) residue: a CR inside a text line could shift positions, but the real producer cannot emit one (it splits CR before building text lines); catching it in the parser would flip the 11/29 fixture adjudicated RAN, so it is a reviewer's call. (4) The charter's FILES row still describes v4: a C4-class charter edit owed (not made: no charter edit in this session's authority). |

## What I could not establish

- The tail or through against when-issued: Treasury does not publish a when-issued yield, and no wire figure was found at 13:04 ET; even a wire figure would be medium-confidence and could not grade anything.
- Whether Treasury's daily yield curve and FY2027 auction operations continue in a lapse (no plan text read at source).
- The HY primary-market census (pulled deals, weekly issuance): still a GAP, so the credit 5 test cannot be read.
- How much of today's bid was haven flow that leaves when equities settle.

## SKIPPED

- `git pull --rebase` at boot (charter step 0): skipped on PROME's instruction (no pull).
- `scripts/safe-push.sh` at C12: skipped on PROME's instruction (PROME pushes).
- C10 charter check: not run (standard tier); the v5 FILES-row update is named above as owed.
- FLOW.tsv: no-op (no channel change). TRADE.md: no-op (no gate or position change). Predictions: nothing DUE.

## COMPLETION — BOND — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/BOND/{monitors/closeout_run.py, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, RECEIPT.md, board_log.tsv, workbook/KB.tsv, workbook/VX.tsv, docket/CATALYSTS.tsv, registry/f2_reads.tsv, archive/2026-12-08_STATUS_rotation.md, analysis/2026-12-08_due-row/*, inbox moves}, AGENTS/TERRY/inbox/ and AGENTS/RED/inbox/ packets, this memo
RESULT: 10Y-R 91282CRX1 REGISTERED CLEAN at 4.977% (indirect 73.41 vs I-prime 64.34, dealer 4.00 vs max 13.38, cover 2.64 vs 2.39); counter 2 -> 3, health 3; view clean 65% scored right. HY 363 [12/07] keeps VX-BND-02 at 4, composite 18/35. Buyback 20-30Y OFF-THE-RUN, $0.910B of $6B accepted. Runner v5: both CATO defects fixed, five wrong RAN results now FINDINGS, selftest 69/69. Inbox 4 -> 0.
GAPS: No when-issued, so no tail. Runner v5 not independently verified (author cannot). Self-scan path not exercised in a live run (no superseded figure today). Dated-records false alarms not repaired (disposition to PROME). Lapse publication of Treasury's curve and FY2027 auctions not established.
WILL_NEEDS: None.
FOLLOW-UP: PROME arranges an independent read of runner v5 (D:L1321); C4-class charter FILES-row update for v5; DOCKET line 1500 (Thu 12/10 30Y-R, H.4.1, FR2004); DOCKET line 1507 (12/11 lapse) re-check of CONDITIONAL rows.

