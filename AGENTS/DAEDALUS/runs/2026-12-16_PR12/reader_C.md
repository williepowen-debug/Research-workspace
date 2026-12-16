# Production Review 12, reader C

Cutoff `ba2ab0f083` (2026-12-16 11:53 ET). Period start `46bee4f26c`. Paths are relative to `AGENTS/<DESK>/` unless they start with another top directory. "Packet" = a DAEDALUS packet dated 2026-11-29 to 2026-12-13. Nothing in the repository was run; every file was read with `git show`.

## Question 1 totals

| Asks graded | DONE | PARTIAL | DECLINED | NOT DONE | NOT DUE |
|---|---|---|---|---|---|
| 42 | 35 | 3 | 0 | 1 | 3 |

- A "reply FIX or DECLINE" ask is one ask, graded on the reply. OSPREY's and two of FALCON's answers were DECLINE with a reason; they count as DONE because the ask was the answer.
- No packet in the window: WATT, HAWK, ISHM, GIBBS, CRUISE.

| Verdict | Desks |
|---|---|
| RAISE level | OSPREY L3 to L4 · YURI L3 to L4 |
| RAISE confidence | FERT M to H · YURI M to H |
| RETAIN | SHADE, VULCAN, WATT, FALCON, HAWK, ISHM, GIBBS, CORAL, MARCO, AEOLUS, HOMER, CRUISE |
| LOWER | none |

## SHADE (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/10 | Re-date the flat mark before 2027-02-27 | DONE | `TRADE.md:3` DECLARED FLAT 2026-12-15 (7356ed1e7b) |
| 12/10 | Remove the mark when a position is recorded | NOT DUE | no position; same line |

**2. Map row**
- RESOLVED: section 1 top line restated to the 12/14 grade (`STATUS.md:3`); READS rows registered 12/15 (21 rows, `PROME/registry/READS.tsv`); the 17-item backlog is drained (five newer items arrived after the last session).
- OVERTAKEN: "No condition has been graded since". T-SHADE-01 was graded MET at the 12/07 and 12/11 closes and NOT MET at 12/14 (`STATUS.md:3`). SHD-03 is HIT 12/02 (`STATUS.md:6`).
- STILL TRUE: glued words, now at `STATUS.md:74, 76, 100, 125, 126` ("primary15%O, Ounknown", "economicallocation remainsmissing", "fullstatutory", "notobtained"); no Resolve_By column in `thesis/PREDICTIONS.tsv`.
- OPEN predictions (whole list): SHD-04, SHD-05, both 20%, by 2027-03-31.
- Next_upgrade: the owed DAEDALUS read of TRADE.md against the charter is done here. Conditions match charter `CLAUDE.md:67, 75, 86-102`. One dead pointer: `TRADE.md:12` sends the reader to "STATUS §10 item 8, a→d", which no longer lists a to d (moved to the 12/13 archive). Both remaining legs are in the desk's own tree and can fire.

**3. Verdict: RETAIN L4 / M.** Legs checked: L4 trade (flat with conditions; TERRY NO CARD 12/05 names the packet, `AGENTS/TERRY/board_log.tsv` PKT-2026-12-05-SHADE-delaware-life-bbb-plus), and the five Conf H legs (three met, two not: glued words, Resolve_By).

**4. Carrier**
- T-SHADE-01 legs and the life-insurer basket: by hand with `fetch.py` and LIQUID's series.
- Corrections check: `scripts/corrections_boot_check.py`.
- Regulatory and filing reads: by hand in the main session.

**For others:** none.

## VULCAN (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 | 1 Decide whether Firmus counts for leg 4 | DONE | `workbook/EXIT_PROTOCOL.md:161` |
| 11/30 | 2 Same answer on both files | DONE | `workbook/EXIT_PROTOCOL.md:161, 169` |
| 11/30 | 3 Name the earliest completion date | DONE | `workbook/EXIT_PROTOCOL.md:170` |
| 11/30 | 4 Reply | DONE | `AGENTS/DAEDALUS/inbox/processed/2026-12-01_from-VULCAN_sweep6-leg4-reply.md` |

**2. Map row**
- OVERTAKEN: the counts. Now 26 registered, 17 resolved, 1 void, 8 OPEN (whole list): VULCAN-08, -10, -18, -189, -190, -192, -193, -195.
- OVERTAKEN: "TRADE.md names TERRY's live CoreWeave card". The 11/24 card lapsed 12/11; the follow-up card is WQ-901 C rework, not approved (`TRADE.md:19`). VULCAN withdrew its own mechanism verdict on 12/13 because F1 was met (`TRADE.md:21, 36`).
- RESOLVED: READS registered (21 rows, 12/02).
- STILL TRUE: composite 16/25 (`STATUS.md:27`). Rotation is not done: STATUS 28,705 B (88% of 32,550), NEXUS_BRIEF 26,034 B (80%), SCRATCH 27,502 B (84%), THESIS 25,936 B (80%). STATUS and the brief are down from 31,620 and 31,250.

**3. Verdict: RETAIN L4 / H; L5 withheld.** Confirm-read of the two current closeouts, 87994e8e8b (12/15) and 4c236b00ba (12/16):

| L5 leg | Result |
|---|---|
| SCRATCH block, STATUS reconcile lines, brief pin, delivery memo | PASS (present) |
| TRADE.md current | **FAIL.** Header says last real data refresh 2026-12-13 (`TRADE.md:3`) and 87994e8e8b edited the file 12/15, but the channel table is from 11/27 |
| Rotation under 70% | FAIL (sizes above) |

| TRADE.md says | STATUS or the same file says |
|---|---|
| S2 score 2 (`TRADE.md:12`) | 3 since 12/04 (`STATUS.md:22`) |
| S1 slot 12, Mag-7 32.4779% (`TRADE.md:11`) | slot 14, 31.2563% (`STATUS.md:21`) |
| CoreWeave's $4.5B loan "unlaunched" (`TRADE.md:15`) | priced at SOFR + 300 (`TRADE.md:36`) |
| "The only channel with a live candidate, CRWV" (`TRADE.md:15`) | mechanism WITHDRAWN 12/13 (`TRADE.md:21`) |

**4. Carrier**
- Boot and prices: `boot.py`; `tools/mag7.py`, `semi_watch.py`, `tsmc_watch.py`, `gpu_panel.py`; filings watch `tools/edgar_watch.py`.
- Closeout: `tools/closeout_check.py` (not run by me; I did not check whether it reads the TRADE.md table).
- Filing reads and the NEXUS brief: by hand.

**For others**
- **PROME, before Thu 12/17 16:30 ET:** S2 (memory) has no downgrade rule and no new Micron test; the draft is NOT STARTED and a new rule needs Will's word. Registered at `PROME/DOCKET.tsv:1673`. If the wake runs after Micron's call, the rule would be written with the result known.
- TERRY is not misled: its CoreWeave card records VULCAN's withdrawal and recommends PASS (`AGENTS/TERRY/setups/2026-12-11_CRWV_feb19-40-30P_follow-through.md:8, 46`). The stale lines are VULCAN's own.

## WATT (prior L4 / H)

**1. Asks:** none in the window.

**2. Map row**
- RESOLVED: the PJM feed answers again from 12/15 16:05 ET and the tape gap was read (`STATUS.md:3, 5`). WATT-13 HIT, WATT-16 HIT. The WATT-11 and -12 confidences are in a scored field (af9626b12d).
- SPENT: the clause "re-cut Conf to M if the key is still refused".
- STILL TRUE: `KILL_MEMO.md:3` says last amended 2026-09-25 (A1) while A2 is dated 2026-11-05 at `KILL_MEMO.md:11`; `STATUS.md:6` still carries "L4, ConfH (DAEDALUS September 5)". Composite 14/20.
- OPEN predictions (whole list): WATT-08, -14, -15, -17. WATT-14 and -15 settle on the auction results due 12/22 after 16:00 (`STATUS.md:68`).
- Next_upgrade: both edits are in the desk's tree.

**3. Verdict: RETAIN L4 / H.** L5 not given: the two stale self-description lines above were named at Production Review 11 and passed two closeouts (12/13, 12/15). No READS rows exist for WATT.

**4. Carrier**
- Price tape and emergency board: `boot.py`, `power_watch.py`, `tape_scan.py`.
- Filings and FERC orders: by hand.

**For others**
- PROME: the WQ-922 A ruling packet is unprocessed at WATT; its wake is `PROME/DOCKET.tsv:1666`, Fri 12/18. The next PJM password expiry is registered (`PROME/DOCKET.tsv:1665`, 2027-04-15), so nothing is owed there.

## FERT (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/01 gate | Answer on G3 | DONE | FIX; `AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-FERT_gate-basis-sweep-4-reply.md`; leg 2 wording held by ruling |
| 12/01 gate | Answer on G5 | DONE | FIX; WQ-834 A encoded 77b51facd2 |
| 12/10 | 1 Rotate STATUS and TRIGGERS under 22,785 B | DONE | 21,875 B and 22,530 B |
| 12/10 | 2 Refresh FARM_ECONOMICS | DONE | e89b1fce37, header 2026-12-10 |
| 12/10 | 3 One Group value for CPI rows | DONE | `workbook/KB.tsv:2` rule; KB-FERT-073, 138, 146, 178 all FOOD_CPI |

**2. Map row**
- RESOLVED: rotation, FARM_ECONOMICS, the Group split, the WQ-879 question (A: December to February window, `workbook/EXIT_PROTOCOL.md:7`).
- OVERTAKEN: "TRADE frozen to December 16". Re-looked on time and extended to 2027-01-13 (`TRADE.md:7`, d6e2dbcb5b).
- STILL TRUE: G5 state ABOVE ($1,005, `STATUS.md:7`); G3 not fired. OPEN predictions (whole list): FERT-15 42%, FERT-16 40%, FERT-17 40%.

**3. Verdict: RAISE Conf M to H (L4 unchanged).** The row named two conditions; both are met.

| Leg | Basis | Verdict |
|---|---|---|
| L0 to L2 | charter 23,017 B, STATUS with current judgment, ledgers accruing | PASS |
| L3 | convergence 16/40 (`STATUS.md:60`); rail re-derived 12/16 (`workbook/EXIT_PROTOCOL.md:9`); FERT-14 resolved | PASS |
| L4 | TRADE frozen with a dated re-look and early conditions (`TRADE.md:7`); TERRY NO CARD 12/05 names the packet (`AGENTS/TERRY/board_log.tsv:221`) | PASS |
| Conf H, condition 1 | both files rotated under 22,785 B | MET |
| Conf H, condition 2: confirm-read of the 12/05 Pink Sheet wake (d2ac334dd0, 1c2be84930) | T11 consumed and re-dated to 1/05; FERT-14 MISS on its own letter ($414.4 against $420.0) with post-mortem and scoreboard; VX-FERT-03 moved on its own band; kill-rail rock leg 1 of 2 with the single-source caveat; STATUS 22,263 B, TRIGGERS 23,110 B | MET, clean |
| L5 | 12/05 and 12/16 (d6e2dbcb5b, fe32a46034) read clean on these legs; 12/09 and 12/10 closed over the rotate trigger; the desk's boot and closeout checks and the push receipts were not checked | NOT GIVEN; DAEDALUS's call |

**4. Carrier**
- Boot and closeout: `boot.py`, `closeout_check.py`, `scripts/claim_check.py`; ledger appends `scripts/tsv_append.py`.
- Price reads each wake (DTN, AFC, Green Markets, Pink Sheet): by hand, no standing script.

**For others:** none.

## FALCON (prior L4 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/29 kill 4 | 1 Encode with Changes 1 and 2 | DONE | `workbook/EXIT_PROTOCOL.md:34` and the 12/01 amendment line |
| 11/29 kill 4 | 2 Basis caveat travels with the row | DONE | `workbook/EXIT_PROTOCOL.md:34`, "20-session base rate … counted on dated Brent SPOT" |
| 11/29 kill 4 | 3 Name packet and commit to PROME | DONE | `PROME/inbox/processed/2026-12-01_from-FALCON_catch-up-ship-hits-ghawar-kill4.md` (existence checked; body not read) |
| 11/30 FAL-08 | 1 Name the search instrument | DONE | FAL-08 row, "SEARCH INSTRUMENT … named 2026-12-01" |
| 11/30 FAL-08 | 2 Reply | DONE | `AGENTS/DAEDALUS/inbox/processed/2026-12-01_from-FALCON_kill4-encoded-and-sweep6-replies.md` |
| 11/30 review dates | 1 One date in one home | DONE | `workbook/EXIT_PROTOCOL.md:4, 45` point to §5; that home is stale again, see below |
| 11/30 review dates | 2 Reply | DONE | same reply file |
| 12/01 gate | Answer per item | DONE | FIX, DECLINE twice, pointer; WQ-819 A encoded 1ba457dbbd, `domain/FRESH_LEG_BASELINE.md:50-51` |
| 12/02 carried findings | 1 Close or date each row | PARTIAL | 7 is with PROME, 8 and D3 done; 10, 11, 12, 13, D2 still open |
| 12/02 carried findings | 2 Record done or declined, no fourth re-date | NOT DONE | items 10, 12, 13, D2 and LEDGER_GLOB re-dated to 12/31 (`STATUS.md:69`; `reports/2026-12-04_year-end-calendar.md:23`) |

State of the carried items, read at the files: 10 STANDS (`CLAUDE.md:143, 223, 290`). 11 STANDS (no LEDGER_GLOB; `CASUALTY_RATCHET.md:24` last recomputed 11/06). 12 is partly moot (the war-risk check was frozen 12/10). 13 is partly done (SOURCES has no NAVAREA or TankerMap line).

**2. Map row**
- RESOLVED: whole-read surfaces under the trigger (STATUS 13,850 B, PREDICTIONS 21,833 B); STRIKES swept to 12/15; ANALYSIS regenerated 12/08; WQ-819 ruled and encoded.
- STILL TRUE: the carried items. OPEN predictions (whole list): FAL-08 75%, -09 40%, -10 12%, -11 20%, -12 10%, all 12/31.
- Next_upgrade: the DAEDALUS re-read it names is done above; the rest is in the desk's tree.

**3. Verdict: RETAIN L4 / H; L5 withheld.** Two stale current-state lines passed the 12/15 and 12/16 sessions:
- `STATUS.md:16` says the DAEDALUS sweep 4 gate text is "with Will via PROME (12/2), not encoded". It was ruled 12/02 and encoded 1ba457dbbd.
- `workbook/EXIT_PROTOCOL.md:105` says last full review 12/08 and next due 12/15. The 12/15 review was held (`PROME/inbox/processed/2026-12-15_from-FALCON_weekly-review-gate001.md`). Same defect class as the 11/30 packet.

**4. Carrier**
- Strait transits: `hormuz_transit_watch.py`, `bypass_watch.py`, with `_arcgis_query.py`.
- Ship hits, facility strikes, the TankerMap pull and the weekly review: by hand.

**For others**
- PROME and anyone quoting "0 of 7": the Iran thesis kill CANNOT COMPLETE while condition 3 (war-risk premium) has no reachable quote (`workbook/EXIT_PROTOCOL.md:33, 39`). It needs a source or a ruling.

## HAWK (prior L4 / H)

**1. Asks:** none in the window.

**2. Map row**
- RESOLVED: the 12/02 closeout tail (a68d3c08a7, 12/04); the STATUS header; derived freshness recorded PASS 12/15.
- STILL TRUE, and larger: `thesis/FALSIFICATION.md` is 45,356 B (was 43,377), 84% of the 54,250 B single-read limit; its own size line still claims 34,306 B (`thesis/FALSIFICATION.md:5`). No READS rows.
- OPEN predictions (whole list): HAW-22 65% (12/22), HAW-23 55%, -24 20%, -25 14%, -26 10% (12/31).
- Next_upgrade: one of three legs left (FALSIFICATION size or declaration). Desk-clearable; PROME commits the READS row.

**3. Verdict: RETAIN L4 / H.** Legs checked: L4 (TERRY NO CARD 12/05 names the packet, `AGENTS/TERRY/board_log.tsv` PKT-2026-12-05-HAWK-ghawar-eight-nights-read), L5 tail, read size. L5 waits on FALSIFICATION.

**4. Carrier**
- Theatre sweeps and 45-day backstops: by hand in the main session, with the staleness, corrections and derived-freshness scripts.

**For others:** none open. The 12/16 backstops were due at the cutoff and were done six minutes later (d80472a490).

## OSPREY (prior L3 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/01 gate | Answer | DONE | DECLINE with a reason (leg b fired 7/24 and cannot be graded again); `AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-OSPREY_gate-basis-sweep-4-reply.md` |

**2. Map row**
- RESOLVED: the no-book line (`CLAUDE.md:242`, dfb6cd9999, 12/02 17:02 ET); READS (22 rows); the gate reply; PREDICTIONS under the cap.
- OVERTAKEN: the counts. Now 5 CONFIRMED, 4 FAILED, 5 OPEN (whole list): OSP-09, -10, -11, -13, -14. OSP-11 grades on or after 12/18 (`STATUS.md:70`), not January. C1 leg B is now readable and NOT MET (`STATUS.md:100`).
- STILL TRUE: the files sit at their ceilings. STATUS and `thesis/PREDICTIONS.tsv` are each 32,446 B, 104 B under the cap (two different files; the equal size was checked). Charter 49,934 B, 66 B under 50,000.

**3. Verdict: RAISE L3 to L4, Conf H.**

| Leg | Basis | Verdict |
|---|---|---|
| L0 to L2 | charter, STATUS, STRIKES and KB accruing | PASS |
| L3 matrix | three-channel dashboard with score, state, upgrade and downgrade tests (`STATUS.md:37-38`) | PASS |
| L3 exit rules and dated falsification | charter kill rules per channel, rulings dated (`CLAUDE.md:148-200`) | PASS |
| L3 predictions | OSP-12 resolved 12/07 (`STATUS.md:71`) | PASS |
| L4 trade | no book by charter (`CLAUDE.md:242`) | PASS on reading A, third route |
| L4 signals reach a consumer | TERRY ruled on OSPREY's December packets (`AGENTS/TERRY/research/2026-12-02_night/NOTE.md:28`, CONDITIONAL, NOT-FIRED); HAWK's live Russia row cites OSPREY 12/12 and 12/13 (`AGENTS/HAWK/STATUS.md:63`); NEXUS (`AGENTS/NEXUS/STATUS.md:34`) | PASS |
| L5 | closeouts not read for this; STATUS and PREDICTIONS at 99.7% of the cap | NOT GIVEN |

**4. Carrier**
- News intake: `strike_feed.py`; every row dispositioned by hand.
- Channel grades and day sweeps: by hand.

**For others**
- The next ordinary row pushes STATUS, the ledger or the charter over a hard ceiling. Grades fall due 12/17 (C1 leg A) and 12/18 (OSP-11, GATE-OSPREY-001), so rotate before grading.

## YURI (prior L3 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/29 | Write back YUR-F02 with a STATUS mirror | DONE | `workbook/INTENT_LEDGER.tsv:8` (HIT 2026-11-29, 4 of 3); full row at `archive/INTENT_LEDGER_ARCHIVE_2026-12.md:23`; STATUS mirror present |

**2. Map row**
- RESOLVED: the charter. Part B records the HIT and the closed desk test (`CLAUDE.md:69`, 70ce506ef2, 12/03). RESOLVED: "nothing dated after December 31" (YUR-011, 45%, resolves 2027-04-01, `workbook/INTENT_LEDGER.tsv:16`).
- OVERTAKEN: YUR-010 is MISS (12/05). OPEN (whole list): YUR-009 8% (12/31), YUR-011 45%.
- NOT TRUE at this cutoff: "No consumer reads the Score". NEXUS's current state row prints "YURI 3/5" (`AGENTS/NEXUS/STATUS.md:34`).

**3. Verdict: RAISE L3 to L4 and Conf M to H.** Both tests are the ones the row itself named.

| Leg | Basis | Verdict |
|---|---|---|
| L0 to L2 | charter, STATUS, ledger and fetch log accruing | PASS |
| L3 | one Score with bands and a dated back-to-2 clock (`STATUS.md:5, 12`); ledger resolving (YUR-010); carried from Production Review 11 otherwise | PASS |
| L4 trade | never proposes trades, by charter (`CLAUDE.md:4, 16`) | PASS on reading A, third route |
| L4 consumer, at the consumer's artifact | NEXUS reads the Score (`AGENTS/NEXUS/STATUS.md:34`); BRENT logged YURI's 12/13 packet "acted" (`AGENTS/BRENT/board_log.tsv:1073`); HAWK recorded its reading (`AGENTS/HAWK/workbook/KB.tsv:636`) | PASS |
| Conf H, charter Part B | `CLAUDE.md:69` | MET |
| Conf H, a row past 12/31 | YUR-011 | MET |
| L5 | closeouts not read for this | NOT-ADJUDICATED |

Limit: one reader. NEXUS's row is a relay in a synthesis table, not a decision changed by the Score; BRENT's "acted" entry is the stronger evidence.

**4. Carrier**
- Kremlin and government texts, full perimeter: by hand with a fetch log; boot by `scripts/boot.py`.

**For others:** none. The desk was writing to its tree during this review, so its current state is newer than the cutoff.

## ISHM (prior L2 / M)

**1. Asks:** none in the window.

**2. Map row**
- OVERTAKEN: R1. The S&P-keyed letter is closed; the ISM successor is WQ-825 A, encoded 12/05 (`workbook/EXIT_PROTOCOL.md:3, 11`), first grade 2027-01-05.
- STILL TRUE: `workbook/PREDICTIONS.tsv` has no rows; VX-ISH-08 UNKNOWN; TRADE frozen with a re-arm condition (`TRADE.md:3`); Changelist B S-32 to S-35 carried (STATUS, open carries); glued words in `docket/CATALYSTS.tsv`, now in the R0 row ("ofISHM; compareCARL", "toWill").
- Next_upgrade: the prediction leg needs approval, so the desk cannot clear it alone. The "if the recovery fails" leg is SPENT. Re-cut: ISHM drafts one row; the 1/05 ISM print is the natural resolver and the desk already holds an unregistered view (real 12%, borrowed 2%, neither 86%).

**3. Verdict: RETAIN L2 / M.** Legs checked: L3 predictions (FAIL, zero rows), L4 trade (would pass), signals (consumed 12/05 to 12/15 by RED `AGENTS/RED/board_log.tsv:38`, LIQUID `AGENTS/LIQUID/board_log.tsv:1023`, TERRY PKT-2026-12-04-ISHM).

**4. Carrier**
- Monthly and weekly releases (ISM, regional Feds, Census, Cass, rail, Class 8): by hand at the issuer; `boot.py` flags due rows.

**For others**
- PROME: one approved prediction row is the only thing between ISHM and L3. To be a forecast it must be registered before 2027-01-05 10:00 ET.

## GIBBS (prior L2 / H)

**1. Asks:** none in the window.

**2. Map row**
- RESOLVED: the STATUS ledger-hygiene row no longer says the ledger is empty by design.
- OVERTAKEN: "One prediction". Two are OPEN (whole list): GIB-01 70%, GIB-02 20%, both by 2027-03-15 (STATUS, Predictions row). KB is 130 rows (was 85).
- STILL TRUE: no scored matrix; that is the design ceiling.

**3. Verdict: RETAIN L2 / H.** Legs checked: L2 logging, L3 matrix and predictions. Signals are used: TERRY folded the 12/05 packet into the KRE put context (`AGENTS/TERRY/board_log.tsv`, PKT-2026-12-05-GIBBS).

**4. Carrier**
- Bank filings and 8-K checks for the 16 firms: by hand, with one-off scripts in `research/`.
- Price comparison of bank groups: ad hoc yfinance scripts, repeated 12/05, 12/12 and 12/14. No standing script.

**For others**
- KRE position (REGINALD, TERRY): GIBBS's 12/14 read is that the December bank fall is regional-led by under 1 percentage point and its cause is not established (STATUS, BOTTOM LINE). It supports no claim that the fall proves loan losses.

## CORAL (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/01 gate | Answer | DONE | FIX; WQ-834 A encoded 15fed49ea8; `AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-CORAL_gate-basis-sweep-4-reply.md` |
| 12/10 | 1 Re-date the flat mark before 2026-12-27 | DONE | `TRADE.md:3`, 2026-12-13 (deaa3b0d85) |
| 12/10 | 2 Remove the mark on a position | NOT DUE | no position |

**2. Map row**
- RESOLVED: READS (25 rows, 12/02); inbox empty at the cutoff; the MARCO reconcile section (`STATUS.md:121-123`); Amendment 3 certification, as reported, two secondaries (`STATUS.md:56`).
- MOSTLY RESOLVED: rotation. MEMORY 21,631 B is under the target; STATUS 23,026 B is 241 B over 22,785 and under the 24,412 trigger.
- OVERTAKEN: CORAL-01 is FALSE (12/16); reading 19 is 1 of 5. OPEN (whole list): CORAL-03 50%, CORAL-04 85%, both 12/31.

**3. Verdict: RETAIN L4 / M; L5 withheld.** Closeout read, one surface fails:
- `TRADE.md` was re-dated 12/13, but the trigger row still says the next observable is "Q3 prints, ~late Oct 2026" (`TRADE.md:12`). Those prints were graded final 11/06, no transmission (`STATUS.md`, row N). The live observable is the 12/31 Call Report.
- `STATUS.md:6` still dates the flat mark 9/28.

A fresh date on an unread table is what the mark is meant to prevent. The prior row names no Conf H test; I set one in the re-cut.

**4. Carrier**
- Seller-index reading, Florida Realtors tables, flood gauges: by hand each wake.
- Bankruptcy series: `tools/bkcy/build_bkcy.py`; boot `scripts/boot.py`.

**For others**
- DAEDALUS: the re-date ask measures the date only. CORAL and MARCO both met it on 12/13 over a table nobody refreshed. Ask for the trigger rows to be re-read in the same edit.

## MARCO (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/10 | 1 Re-date the flat mark before 2027-01-08 | DONE | `TRADE.md:3`, 2026-12-13 (d419399876) |
| 12/10 | 2 Remove the mark on a position | NOT DUE | no position |

**2. Map row**
- RESOLVED: the Channel 1 contradiction (`STATUS.md:12, 102`; thesis v3.3); WQ-773 ruled and applied 12/03 (6d002aff28); the four DEWEY questions (WQ-800 A).
- STILL TRUE: the BOTTOM LINE heading says "reviewed 10/25" (`STATUS.md:9`) over bullets dated to 12/16; glued text in the thesis, now at `thesis/THESIS.md:21, 31, 33, 39, 45, 47, 49, 57` ("deadlineDecember30", "resolvedAugust21"). Line 17 itself is clean. The STATUS spacing is clean apart from one spot (`STATUS.md:18`).
- OPEN predictions (whole list): MAR-12, -14, -24, -31, -32.

**3. Verdict: RETAIN L4 / M.** One of the three Conf H legs is done. Also found: `TRADE.md:12` states re-arm trigger 1 with "Aug −5.69%, Sep report ~late Oct", but STATUS records the Miami two-month leg MET on 10/28 and a third negative month for October (`STATUS.md`, Florida airport bullet). The trigger still needs CORAL's bank rail, which is not met, so nothing fired.

**4. Carrier**
- Remittances, H-2A, airports, Orlando hotel data: `tools/banxico_monthly.py`, `h2a_pull.py`, `bts_airport_pull.py`, `visit_orlando_weekly.py`.
- Boot and due rows: `scripts/boot.py`, `scripts/predictions_due.py`, `scripts/catalyst_countdown.py`.
- The weekly Disney read is new and by hand, first on 12/21.

**For others**
- TERRY and CORAL: half of MARCO's first re-arm trigger is already met; the file that states it does not say so. Only CORAL's bank rail now separates it from a packet.

## AEOLUS (prior L4 / M)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 11/30 | 1 State the side each row tests | DONE | STATUS, EXIT table, Side column |
| 11/30 | 2 Show the C5 and C6 bear-kill state | DONE | same table, C5 and C6 KILL rows |
| 11/30 | 3 Date the heading | DONE | "re-derived 2026-12-02" |
| 11/30 | 4 Reply | DONE | `AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-AEOLUS_sweep-6-triad-DONE.md` |
| 12/02 | 1 Season close on the hurricane ledgers | DONE | line 1 of `hurricane/workbook/SERIES.tsv` and `STORMS.tsv`, KB-355 |
| 12/02 | 2 Cadence line on the seismic ledgers | DONE | line 1 of `seismic/workbook/EVENTS.tsv` and `SERIES.tsv` |
| 12/02 | 3 Refresh header on FLOW | DONE | `workbook/FLOW.tsv:1`, 2026-10-29 |
| 12/02 | 4 TRADE row 1 and its calendar row | DONE | TRADE row 1 stood down 2026-11-30; calendar row RESOLVED |
| 12/02 | 5 Vehicle line and self-level | DONE | STATUS header, Self-level L4 |
| 12/02 | 6 One storm count | DONE | 10 / 1 / 1 in the matrix and live-reads rows |
| 12/09 | 1 Re-key or retire three exit legs | PARTIAL | C5 pass-through RETIRED (e29500a99a); C4 and C5 Rhine kept as written by Will, WQ-892 A (17ba3b53c7). Closed by ruling; nothing owed |
| 12/09 | 2 Drain the cards, grade AEO-14 | DONE | c72f31ed20, AEO-14 MISS |

**2. Map row**
- RESOLVED: the four TRADE and STATUS lines; the five ledgers.
- OVERTAKEN: the L5 leg. Two exit rows will keep reading CANNOT-FIRE and NOT GRADEABLE by Will's ruling, so "re-keyed or retired" can never be met. Re-cut without it.
- OPEN predictions (whole list): AEO-02, -03, -07, -08, -10, -12, -13, -17, -19.

**3. Verdict: RETAIN L4 / M; L5 withheld.** The 12/15 closeout (43937f44d6) left TRADE.md behind STATUS:
- `TRADE.md:23` (dated 11/23) gives Memphis falling to −7.8 ft by 12/21. STATUS has it cresting at +16.02 on 12/15 and forecast 14.1 on 12/21, with the channel cut to 2 on 12/10 because that fall did not come.
- The calendar row for the 12/08 Metropolitan Water District vote still reads as coming; AEO-18 was graded HIT on it 12/13.
- STATUS's own exit table carries 12/01 readings for C5 CONFIRM and both C6 rows.

Rows 2, 3 and 5 of TRADE.md are all dated 11/23. Each row shows its date, as the file's rule asks, so this is staleness and not a false stamp.

**4. Carrier**
- River, reservoir, storm and ENSO reads: by hand each wake. Five domain dossiers were refreshed by sub-agents on 12/10 (41be3eecb2).
- Winter heating grade: `scripts/c3_winter_grade.py`.

**For others:** none with a position. TRADE.md lists watch rows only.

## HOMER (prior L5 / H)

**1. Asks**

| Packet | Ask | Grade | Evidence |
|---|---|---|---|
| 12/01 gate | Answer | DONE | WQ-853 B encoded efeb93a600; `AGENTS/DAEDALUS/inbox/processed/2026-12-05_from-HOMER_gate-basis-sweep-4-reply.md` |
| 12/09 | Rotate NEXUS_BRIEF and THESIS under 22,785 B | PARTIAL | brief 22,822 B, 37 B over the target and under the trigger; THESIS 26,515 B, up from 25,489 |

**2. Map row**
- RESOLVED: the gate reply; the brief.
- OVERTAKEN: the open list. Now (whole list) HOM-10, -11, -12. HOM-07 and -08 closed NO-VERDICT 12/16; HOM-09 HIT.
- STILL TRUE: THESIS over 78% (81% now). It matters less than the packet implied: READS registers it as not boot-read, opened at the formal grade (next 2027-02-20).

**3. Verdict: RETAIN L5 / H.** Legs checked on the 12/16 closeout (d0f4fe7f93, 1a28b777b6):

| L5 leg | Result |
|---|---|
| STATUS under the desk's own tier | 22,777 B against 22,785: PASS, by 8 B |
| Due rows graded | HOM-07 and -08 NO-VERDICT by the registered clause; C1 stated UNGRADED from 12/12, not quiet: PASS |
| Ledger, STATUS and brief agree | all three list HOM-10, -11, -12: PASS |
| Grading rule fixed before the print | HOM-12 wording committed 11:34 ET (685b154bfd), before Lennar's release after the close: PASS |
| Inbox | drained |

L0 to L4 carried from Production Review 11; not re-read.

**4. Carrier**
- Rent breadth `tools/rent_breadth.py`; series `tools/fetch_series.py`; bands `tools/threshold_scan.py`; filings `tools/filing_reader.py`.
- Issuer releases (about a dozen a month): by hand.

**For others**
- REGINALD, CREED, NEXUS: the foreclosure leg (C1) has had no fresh ICE figure since September data. ICE published no October First Look by 12/15, so "882K" is a September number. C1 is core, and no kill or confirmation can be read from it until the next edition (about 12/22 to 12/31).

## CRUISE (prior L4 / M)

**1. Asks:** none in the window.

**2. Map row**
- RESOLVED: "date not announced". Carnival reports Fri 12/18, call 10:00 ET, verified at the issuer (TRADE.md, catalysts; `PROME/DOCKET.tsv` L1608).
- STILL TRUE: CRU-12 45%, CRU-13 40%, CRU-14 60% OPEN (whole list); VX-CRU-05 ORANGE 3; liquidity leg provisional; composite 9/20. STATUS 22,732 B is now under the target.
- PARTLY OVERTAKEN: "every outbound packet went to PROME only". Still so for the four December packets, but the 12/15 Disney work is now built into PROME's Disney theme (`PROME/themes/disney/FRONT.md:59, 92`) and MARCO's weekly spec assigns CRUISE a read (`AGENTS/MARCO/domain/sources/TOURISM/DISNEY_WEEKLY_WATCH_SPEC.md:112`).
- Next_upgrade: can fire, in two days.

**3. Verdict: RETAIN L4 / M.** The Conf H leg (a session after the Carnival print) is NOT DUE. MARCO's line assigns work and does not use a CRUISE finding, so I do not count it as consumption.

**4. Carrier**
- Prices, filings, fare and deposit terms: all by hand; no script in the desk's tree.

**For others**
- PROME and TERRY: Friday's Carnival print is also the first dated test of Will's Disney short idea. CRUISE's written reading rule is registered: a 2027 price guide of +3.1% or better with deposits up 5% or more would weaken it (`PROME/themes/disney/FRONT.md:59`).

## Not read / limits

- One reader, no second read. Earlier sections (SHADE to OSPREY) rest on files read in full or in long extracts; ISHM to CRUISE on STATUS, TRADE, the ledgers and targeted searches, with long table cells cut at 500 to 1,000 characters.
- Not read: profiles; charters in full for ISHM, GIBBS, CORAL, MARCO, AEOLUS, HOMER and CRUISE; NEXUS briefs other than HOMER's (in part).
- No boot, closeout or staleness script was run and no push receipt was checked, so L5 legs rest on file content.
- Byte sizes are `git show … | wc -c` at the cutoff.
- L0 to L2 legs were not re-scripted; they are carried except where a table says otherwise.
- Glued-word line lists are from pattern searches and may be incomplete.
- After the cutoff I looked at one commit, d80472a490, only to avoid reporting HAWK's backstops as missed.

END OF REPORT
