# BOND SCRATCH — 2026-12-17 THURSDAY EVENING, PROME due-row wake (prome-8fb), D:L1612

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **4**; auction health 3; HY function VX-BND-02 **4** (HY 389 [12/16]); credit-equity VX-BND-07 2; dealers VX-BND-04 2 (FR2004 long end $155.158B [as-of 12/09], a first build); VX-BND-17 1. Treasury par 12/17 2Y/10Y/30Y 4.81/4.99/5.38; real 10Y 2.86. OPEN predictions 2 (BND-35, 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Midday SCRATCH (12/17) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## ADDENDUM 2026-12-19 Saturday, boot on Will's launch text (written 10:23 ET; wins over the 12/17 text below where they differ)

- State: composite 18/35, counter 4, FLAT, token unchanged. Par 12/18 2Y/10Y/30Y 4.81/4.98/5.37; real 10Y 2.84; HY 371 [12/17]; OPEN predictions 2 (BND-35, 37).
- Done: 2Y, 5Y and 7Y bars frozen (KB-BND-702), so the 12/23 freeze step below is finished; three docket gaps closed; eight WALTER cards drained; three correction receipts; KB-BND-700 to 704.
- Pending: HY issuance week to 12/18 (CAM not posted 15:56 ET 12/19): read it at the normal read and send PROME the count. It can no longer lift VX-BND-02 to 5 about 12/28; the next week that counts ends 1/8.
- WQ-944 RULED C (Will 15:55 ET 12/19), encoded 12/19 in `workbook/VX.tsv` VX-BND-02, STATUS, the credit monitor and the docket; KB-BND-705. From 1/4 to 1/29 print LIQUID's range beside every HY close; never call an index move credit relief. PROME verifies at the file.
- Not done, owed at closeout: NEXUS_BRIEF re-pin (HY and curve figures moved), VX-BND-07 reading cell, 16 KB rows past Stale_By, the runner, the push.
- Site stop (PROME, 12/19): fred.stlouisfed.org/graph/fredgraph.csv. Today's reads used the keyed API host, unaffected; `monitors/fr2004_join.py:224` uses the refused path: not run, no try made.

## WHAT I DID (2026-12-17 evening, written 16:41 ET)

- Boot: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, this charter 7, all to eof; STATUS, SCRATCH, MEMORY, CLOSEOUT, PROTOCOL, PREDICTIONS scan; docket_check rc 0 (through 12/23); boot_recompute (FR2004 vintage drift, fixed); corrections check OK. `git pull` refused on other desks' modified files; origin and HEAD were equal after a fetch.
- BND-36 NO-VERDICT at $155.158B (KB-BND-695). VX-BND-04 held 2, first build.
- Custody $2,551.187B [12/16], +$28.767B (KB-BND-696).
- 12/17 official closes 10Y 4.99, 30Y 5.38 (KB-BND-697). CSC Holdings index exit noted, LIQUID's to size (KB-BND-698). HANS and CYPHER packets read (KB-BND-699).
- Tool: `monitors/kb_lint.py` accepts Status NO-VERDICT (letters already carried that branch; the enum had no token). Selftest passes. IMPLEMENTED and TESTED, not independently verified.

## NEXT (dated)

- Fri 12/18: HY weekly count (CAM); ICE 12/17 cell (my view: 370 to 380, still above 350); BoJ (SAM's).
- Tue 12/22: 13:00 ET 20Y-R on frozen bars; 10–20Y buyback 13:40. Wed 12/23: 5Y TIPS-R. Freeze 2Y, 5Y, 7Y bars once announced (about 12/23; sales 12/28 and 12/29).
- **Thu 12/24 about 16:15 ET: FR2004 as-of 12/16. Above $155.158B = second build = VX-BND-04 2 to 3, composite 19.** Same day: PMMS, H.4.1. VX-BND-13 steps down to 2 about 12/24 if no below-MIN registered print.
- 12/27: re-record the FOMC calendar. 12/31: BND-35, PMMS for BND-37; index rebalance (two defaults leave).

## OPEN THREADS

- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts, it can be one close behind Treasury's file. Not changed.
- WQ (offered, not opened): consecutive refunding I′ fires and the auction-health score; a step-down for VX-BND-08.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP). Cause of the 12/16 and 12/17 yield rise: not established.

## CLOSEOUT (standard tier)

C1 STATUS (midday text rotated) · C2 KB-BND-695 to 699, three rows flipped, VX 04; FLOW no-op (no channel confirmed) · C3 BND-36 resolved · C4 THESIS dealer lines only, no version or token change · C5 CATALYSTS: two rows fired, 12/24 row added · C6 TRADE no-op (no gate or position change) · C7 this file · C8 RECEIPT; board_log no-op (no WALTER card) · C9 no promotion · C10 one charter clause (NO-VERDICT in the enum) · C11 NEXUS_BRIEF rewritten, last · C12 runner.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 2 → 0 (HANS, CYPHER). Packets out: PROME memo; TERRY (NO CARD); SAM (custody).
