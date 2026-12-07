# BOND SCRATCH — 2026-12-07 13:41 ET MONDAY DUE-ROW SESSION, STANDARD CLOSEOUT (PROME wave, D:L1321)

> STATE AT WRITING (2026-12-07 13:41 ET): Composite **18/35** (17 → 18: VX-BND-02 3 → 4 on HY 355 [12/04]). Clean-nominal counter **2** (3Y 12/7 clean); auction health 3; HY function VX-BND-02 **4**; credit-equity VX-BND-07 2; dealers VX-BND-04 2; VX-BND-13 3. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Treasury par 12/04 2Y/10Y/30Y 4.79/5.01/5.37, real 10Y 2.90. ICE 12/04 HY 355 / CCC 1358 / IG 94; VIX 21.67 [12/04]. FR2004 long end $153.8B [as-of 11/25]. Custody $2,528.067B [12/02]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/05 heavy closeout) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/07)

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, each to eof with `PROME/tools/boot_read.py`; PROME's 12/07 BRIEF whole and the 12/05 BRIEF's Limits, Git, Delivery sections; DOCKET line 1321 whole. No pull (brief). docket_check rc0 (coupons verified through 12/15; blind span hand-checked 12/2); corrections rc0; boot_recompute rc1: six FR2004 "as-of 11/18" hits in THESIS and DEALER_CAPACITY are history clauses beside the as-of 11/25 figure (checked by reading the lines), not stale carries; not edited.
- **3Y `91282CSB8` 12/07:** REGISTERED CLEAN on bars frozen 11/29 (KB-BND-652). Indirect 70.21 / direct 21.89 / dealer 7.90, BTC 2.74, high yield 4.819. Cross-checked the raw TA_WS record (competitive awarded $57.389B; shares recomputed). Counter 1 → 2; auction health held 3.
- **ICE 12/04 cell:** HY 355 first published (+7), CCC 1358, IG 94; VIX 21.67. VX-BND-02 3 → 4 under WQ-761 A's red as written (WQ-832 B is step-down only; option card read). Composite 18/35 (KB-BND-653). VX-BND-07 NOT MET. HENRY and LIQUID read the same 355 (one source).
- **Inbox 1 → 0:** WALTER SIG-W-20261206-003 row 11 (BIS stablecoin paper, titles) → KB-BND-654, combo:treasury-demand.
- **Closeout runner (DOCKET line 1321):** NOT repaired: WALTER, QUBE and PROME committed within minutes of launch and HENRY, LIQUID, BROCK were launched the same minute. Carried with that reason.

## NOT MOVED

No threshold, gate, token, position or prediction changed. One score moved, by a rule already written (VX-BND-02). No trade proposal.

## CLOSEOUT (standard)

C1 STATUS updated (12/05 header and credit paragraph → `archive/2026-12-07_STATUS_rotation.md`). C2 KB-BND-652 to 654; KB-BND-534, 535, 541 flipped STALE; VX-BND-01, 02, 07. FLOW no-op. C3 no-op: nothing DUE (earliest 12/17). C4 no thesis-level change; token unchanged. C5 docket 12/04 and 12/07 rows marked. C6 TRADE no-op: no gate or position change. C7 this file. C8 RECEIPT overwritten; board_log 1 row. C9 no promotion: the 4 → 3 → 4 flip is the noise WQ-832 option A named, recorded in KB-BND-653, not a new lesson. C10 not run (standard). C11 NEXUS_BRIEF rewritten (figures changed). C12: run 1 FAILED (freeze moved while WALTER's 13:42 commit landed; that commit also swept my staged inbox rename); run 2 FAILED only on the self consumer scan, nine dated October records that truly said 17 of 35 (classifier defect, sibling of D:L1321); committed with C12 FAILED as on 11/29 and 12/05; no push (PROME pushes).

## NEXT (dated)

1. **Tue 12/08:** 10Y-R `91282CRX1` 1:00 PM ET, grade with `--frozen-bars AGENTS/BOND/registry/auction_bars/2026-12-08_91282CRX1.json` under `.venv` python (I′ 64.34). 20–30Y buyback op (F2 read to RED). ICE 12/07 cell: VX-BND-02 steps 4 → 3 only after two consecutive closes at or below 350 (WQ-832 B).
2. **Wed 12/09** FOMC + SEP 2:00 PM ET: curve vs the path. **Thu 12/10** 30Y-R `912810UY2` (I′ 63.89, bars `registry/auction_bars/2026-12-10_912810UY2.json`), H.4.1 custody vs $2,528.067B, FR2004 as-of 12/2 (a second build fires VX-BND-04's upgrade leg).
3. Closeout-runner repair (DOCKET line 1321) at the first quiet session; acceptance check = CATO's `AGENTS/CATO/runs/2026-12-05_prome-verification-brief/` reproduce script (five cases must change).
4. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.

## FORWARD VIEW (unscored; not registered)

10Y-R 12/08: clean about 65%, I′ fire about 35% (recent registered nominal fire rate 4 of 8 since 11/9 vs a September base rate of about 16–28% per tenor; the November 10Y fired at 61.23). 30Y-R 12/10: clean about 70%. A fire with directs taking the gap is substitution, not a hole. FOMC 12/09: hike about 97% priced (ORACLE); curve flatter on the decision session slightly more likely than steeper if the projections ratify the strip (peak +81bp over EFFR). VX-BND-02: a return to 3 before 12/09 needs two closes at or below 350 (about 25% with equities selling off 12/07).

## OPEN THREADS

- WQ (offered, not opened, do not act): whether two consecutive refunding I′ fires should move the auction-health score.
- KB-BND-619 non-month-end repo-draw leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- ORACLE's January-futures-gap question (front-end basis, carried).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 1 → 0 (WALTER 1). Packets out: TERRY (3Y clean, HY score back to 4, no investment implication), REGINALD (one HY figure for 12/04), PROME memo `PROME/inbox/2026-12-07_from-BOND_due-row-12-07.md`.
