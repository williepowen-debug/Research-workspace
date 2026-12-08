# BOND SCRATCH — 2026-12-08 13:14 ET TUESDAY DUE-ROW SESSION, STANDARD CLOSEOUT (PROME wave, D:L1499, D:L1321)

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **3** (7Y 11/25, 3Y 12/7, 10Y-R 12/8); auction health 3; HY function VX-BND-02 **4**; credit-equity VX-BND-07 2; dealers VX-BND-04 2; VX-BND-13 3. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Treasury par 12/07 2Y/10Y/30Y 4.79/5.01/5.37, real 10Y 2.89. ICE 12/07 HY 363 / CCC 1364 / IG 96; VIX 23.26 [12/07]. FR2004 long end $153.8B [as-of 11/25]. Custody $2,528.067B [12/02]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/07) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/08)

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, PROME/COMPLETION_SPEC.md 4, each to eof with `PROME/tools/boot_read.py`; PROME's 12/08 BRIEF whole and the 12/05 BRIEF's Limits, Git, Delivery sections; DOCKET lines 1499, 1321 and 1500 whole. No pull (brief). docket_check rc0 (coupons verified through 12/15); corrections rc0; boot_recompute rc1: the same seven FR2004 "as-of 11/18" history clauses as 12/07 (not edited) and two STATUS "40bp below" distances (fixed, 37bp on T5YIFR 2.13 [12/07]).
- **10Y-R `91282CRX1` 12/08:** REGISTERED CLEAN on bars frozen 12/03 (KB-BND-655). Indirect 73.41 / direct 22.59 / dealer 4.00, cover 2.64, high yield 4.977. Results first seen in TA_WS at 13:03 ET (updated 13:03:10); raw record recomputed. Counter 2 → 3; auction health held 3. Unscored view clean 65%: clean happened.
- **ICE 12/07 cell:** HY 363 (+8), CCC 1364, IG 96; VIX 23.26 (FRED first published, read 13:07 ET). VX-BND-02 stays 4; VX-BND-07 NOT MET (KB-BND-656).
- **Treasury 12/07 curve** flat (KB-BND-657).
- **20–30Y buyback 12/08:** offered $15.971B, accepted $0.910B of the $6B cap; F2 OFF-THE-RUN (tenth of ten), routed to RED; ledger row in registry/f2_reads.tsv (KB-BND-661).
- **Inbox 4 → 0:** PROME funding-lapse notice and WALTER 20261207-015 → KB-BND-659 (rows marked CONDITIONAL); SAM JGB 30Y AMBIGUOUS → KB-BND-658; WALTER 20261208-007 row 1 → KB-BND-660 (combo:LIQUID/funding), row 2 is VULCAN's.
- **Closeout runner (D:L1321), option (i):** v5. Acceptance conditions written first (`analysis/2026-12-08_due-row/RUNNER_REPAIR.md`). splitlines → split on "\n"; exact match for CLOSEOUT_LOG.tsv, prefix for closeout_runs/; ".." never exempted; hit-shaped line after a block = incomplete. Selftest 69/69; CATO reproduce.py: five wrong RAN results now FINDINGS, controls unchanged; new checks fail 20 of 21 on the old code. IMPLEMENTED and TESTED; NOT independently verified. Dated-records false alarms: disposition to PROME, not repaired.
- **TERRY packet:** 10Y-R clean, HY 363; no investment implication.

## NOT MOVED

No threshold, gate, token, position or prediction changed. No score moved (counter 2 → 3 moves nothing; VX-BND-02 already 4). No trade proposal.

## CLOSEOUT (standard)

C1 STATUS updated (12/07 header and three judgment paragraphs → `archive/2026-12-08_STATUS_rotation.md`). C2 KB-BND-655 to 661; VX-BND-01, 02, 07. FLOW no-op. C3 no-op: nothing DUE (earliest 12/17). C4 no thesis-level change; token unchanged. C5 docket 12/08 row marked done; 12/17, 12/22, 12/23 and the 12/31 BND-35 leg marked CONDITIONAL. C6 TRADE no-op: no gate or position change. C7 this file. C8 RECEIPT overwritten; board_log 2 rows. C9 no promotion. C10 not run (standard): the charter's FILES row still describes closeout_run v4; owed as a C4-class charter edit (not done: no charter edit in this session's authority). C11 NEXUS_BRIEF rewritten (figures changed). C12: see the memo.

## NEXT (dated)

1. **Wed 12/09** FOMC + SEP 2:00 PM ET: curve vs the path. **Thu 12/10** 30Y-R `912810UY2` 1:00 PM ET, grade with `--frozen-bars AGENTS/BOND/registry/auction_bars/2026-12-10_912810UY2.json` (I′ 63.89, OLD 59.95/14.74, cover 2.30); H.4.1 custody vs $2,528.067B; FR2004 as-of 12/2 (a second long-end build fires VX-BND-04's upgrade leg). DOCKET line 1500.
2. **Fri 12/11** funding deadline (DOCKET line 1507): if a lapse starts 12/12, re-check the CONDITIONAL rows (KB-BND-659).
3. Closeout-runner: an independent read (PROME arranges); then the clean closeout run on a quiet tree (D:L1321); the dated-records false-alarm disposition.
4. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.

## FORWARD VIEW (unscored; not registered)

30Y-R 12/10: clean about 70% (unchanged; the 11/12 original cleared at 68.11 vs 63.89, and the risk-off backdrop helps duration). A fire with directs taking the gap is substitution, not a hole. VX-BND-02: a return to 3 needs two closes at or below 350 from 363, unlikely before 12/11 (about 10%). FOMC 12/09: hike about 97% priced (ORACLE 12/04); curve slightly more likely flatter than steeper on the decision session if the projections ratify the strip.

## OPEN THREADS

- WQ (offered, not opened, do not act): whether two consecutive refunding I′ fires should move the auction-health score.
- KB-BND-619 non-month-end repo-draw leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- ORACLE's January-futures-gap question (front-end basis, carried).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 4 → 0 (PROME 1, SAM 1, WALTER 2). Packets out: TERRY (10Y-R clean, HY 363, no investment implication), RED (F2 read 12/08, off-the-run), PROME memo `PROME/inbox/2026-12-08_from-BOND_10y-auction-12-08.md`.
