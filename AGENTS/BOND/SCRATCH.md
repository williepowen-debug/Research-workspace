# BOND SCRATCH — 2026-12-10 THURSDAY DUE-ROW WAKE BY PROME (D:L1500), bounded session

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **4** (7Y 11/25, 3Y 12/7, 10Y-R 12/8, 30Y-R 12/10); auction health 3; HY function VX-BND-02 **4**; credit-equity VX-BND-07 2; dealers VX-BND-04 2; VX-BND-13 3 (steps down about 12/24 with no new below-MIN print). OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Treasury par 12/09 2Y/10Y/30Y 4.78/4.92/5.31; vendor intraday 12/10 13:19 ET 10Y 4.92, 30Y 5.30. ICE 12/08 HY 360. FR2004 long end $153.8B [as-of 11/25]. Custody $2,528.067B [12/02]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/09) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/10)

- **30Y-R `912810UY2` $22B REGISTERED CLEAN** on bars frozen 12/03: indirect 70.78 vs I′ 63.89, dealer 8.13 (max 14.74), cover 2.57 (min 2.30), high yield 5.300. My arithmetic from the TA_WS record matches the grader. Counter 3 → 4; score held 3. Unscored 12/09 view clean about 70%: clean happened (squared error 0.09). KB-BND-670; VX-BND-01; evidence `analysis/2026-12-10_auction-day/`.
- **FOMC 12/09 verified at the Fed statement** (+1/4 to 4 to 4-1/4 percent, 12-0). KB-BND-671. The curve read on the decision was done 12/09 (KB-BND-665, 667).
- **Oracle Treasury-leg ask (Will 12/08):** already answered 12/09 (KB-BND-664; memo PROME/inbox/processed/2026-12-09_from-BOND_fomc-curve-and-oracle-treasury-leg.md). Not redone.
- **WALTER lane 3 → 0:** 20261209-012 (KB-BND-674), 20261210-003 CPI (KB-BND-672), 20261210-006 Japan CGPI (KB-BND-673); board_log rows written.
- **TERRY:** packet, no investment implication, four-part line.
- STATUS, THESIS (evidence leg 2, channel row 1), TRADE (auctions line), AUCTION_HEALTH, NEXUS_BRIEF, docket rows updated. No version, token, gate, threshold, score or prediction change.

## NOT DONE (PENDING, with times)

- **H.4.1 as-of 12/09:** not posted at 13:19 ET (Fed page = 12/03 release; FRED WMTSECL1 newest 12/02). Release 16:30 ET 12/10. Re-read at the next BOND session: custody vs $2,528.067B (KB-BND-648).
- **FR2004 as-of 12/02:** not posted at 13:19 ET (`fr2004_fetch.py` newest 11/25). Usual release Thursday about 16:15 ET. A second long-end build fires VX-BND-04's upgrade leg; BND-36 needs ≥$156.8B on as-of 12/9 (resolves about 12/17).
- Closeout runner `--tier standard` ran 13:23 ET: every mechanical step RAN after one fix (a `re-test:` trigger on STATUS's no-tail sentence); 1c consumer_check NOT-APPLICABLE (no superseded figure declared); FLOW.tsv nudge advisory, no channel learned today. Judgement steps: STATUS written back, SCRATCH has STATE AT WRITING, THESIS evidence only (no version or token move), CATALYSTS and the STATUS twin match, NEXUS_BRIEF rewritten (a figure changed), RECEIPT overwritten, no promotion (no new durable lesson).

## NEXT (dated)

1. **Thu 12/10 after 16:30 ET or Fri 12/11:** H.4.1 custody and FR2004 as-of 12/02 (above).
2. **Fri 12/11** HY weekly count (CAM); funding deadline (DOCKET line 1507): if a lapse starts 12/12, re-check the CONDITIONAL rows (KB-BND-659).
3. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.
4. VX-BND-08 (indirect bid %) state cell still reads 11/25; three December prints at 70 to 73 sit above its 60 yellow line. Refresh the state cell; any score move only by its written rule.

## FORWARD VIEW (unscored; not registered)

VX-BND-02: a return to 3 needs two closes at or below 350 from 360; about 15% before 12/11. Oracle marks: about 60% that 20–30Y yields close 12/31 within ±15bp of 12/07 (5.41 / 5.37). Next long-end auction (20Y-R 12/22, if no lapse): clean more likely than not; the haven bid that helped December can leave if equities settle.

## OPEN THREADS

- WQ (offered, not opened, do not act): whether two consecutive refunding I′ fires should move the auction-health score.
- KB-BND-619 non-month-end repo-draw leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- ORACLE's January-futures-gap question (front-end basis, carried).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 0 top-level, WALTER 0 (from 3). Packets out today: TERRY (30Y-R clean, no card), PROME (delivery memo).
