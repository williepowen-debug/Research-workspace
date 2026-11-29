# BOND SCRATCH — 2026-11-29 standard closeout (desktop, PROME prome-e3 dark-desk catch-up, session `bond-2026-11-29-892a1de5`)

> STATE AT WRITING (01:3x ET 11/29): Composite **18/35** (5+3+2+4+1+1+2, unchanged; WQ-750 A keeps VX-BND-13 = 3 and VX-BND-02 = 4). **Clean-nominal counter 1**; auction health 3. Outside composite: VX-BND-13=3, 15=2, 16=4, 17=1, 18=2, 19=3, 20=2. **OPEN predictions 3 (BND-35 to 37), earliest resolution 12/17.** Position **FLAT** (FORGE 10/30; last broker capture 10/30). Latest cells: Treasury 2Y/10Y/30Y 4.69/4.94/5.33 [11/27 half day]; real 10Y 2.79 [11/27]; 5Y5Y 2.14 [11/27]; HY/CCC/IG 377/1417/99 [11/25]; SOFR−IORB +4bp [11/24]; PMMS spread 230bp matched [11/25]; FR2004 long end $139.9B, 3–6Y $45.931B [as-of 11/18]; FHLB ratio 3.6 [9/30]. THESIS v1.2.13, token unchanged.

## ADDENDUM — 2026-11-29 13:5x ET, fix-now session (PROME prome-9b wave; Will's word 13:29 ET; no pull, no push)

> STATE AT THIS ENDING: unchanged from the block above (composite 18/35, counter 1, OPEN predictions 3, FLAT), plus: **WQ-761 A ENCODED** in `workbook/VX.tsv` (VX-BND-13 and VX-BND-02 thresholds rewritten to version A, VX-BND-13 with the step-down; scores 3 and 4 unchanged); Bund 10Y 3.36 [11/27], WQ400 0 of 36; CCC 1417 = FRED-window high.

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, all to eof via `boot_read.py`; brief and both PROME packets read whole; STATUS, SCRATCH, MEMORY, CLOSEOUT read. corrections rc=1 → COR-20261129-01 APPLIED → rc=0. docket_check rc=0 (3/3 December coupons, verified through 12/10; blind span 12/11–12/20 UNVERIFIED as designed). boot_recompute rc=1: six FR2004 vintage lines in THESIS (4) and DEALER_CAPACITY (2), all dated history or labelled prior, left as the 01:3x session left them.
- **Encoded WQ-761 A** (before/after text in the PROME memo). **12/9 line reconciled:** none registered; reason on the docket row; the 12/3 wake row's item (4) cleared.
- **Reader rows:** VX rows 03, 05, 06, 07, 11, 12, 14, 15, 17, 19 refreshed to dated readings, no score moved · AUCTION_HEALTH current-state line now counter 1 with the November path · FRBNY Q3 FX row disposed on SAM's 11/18 primary read (KB-BND-608, FL-BND-11, TRADE reactivation row).
- **Inbox:** 2 top-level + 1 WALTER → 0 + 0. WALTER SIG-W-20261129-001 (France correction) applied to KB-BND-607.
- **No-ops:** THESIS/CHANGELOG (no thesis change; token unchanged) · predictions (none DUE, none registered) · MEMORY (no new lesson; the stamp slip below is the fleet's existing `finding_a_stamp_written_from_narrative_drifts_from_the_wall_clock`) · outbox (no 🔴-acute signal) · TERRY (no trigger, gate or score changed; TERRY already told no card at 01:3x).
- **C12:** two addendum runs FAILED on the 1c consumer scan. Run 1: real self hits (old VX-BND-13 red text unlabelled in KB-BND-596, wq750_backscore.txt, the VX note), labelled; cross hit in a dated DAEDALUS run file, FYI packet sent, acked. Run 2: failed on its own transcript (runner defect: `--self` scans `registry/closeout_runs/`). Both failed-run blocks moved verbatim to `archive/2026-11-29_fixnow_closeout-transcript_two-failed-runs.md`. **Owed tool repair:** exclude `registry/closeout_runs/` from the self scan in `closeout_run.py`, with a selftest fixture. Runs 3–4 then FAILED again: run 3 on freeze integrity only (the digest includes HEAD and other desks' wave commits moved it), run 4 on both. **C12 RECORDED FAILED; committed by exact pathspec on PROME's option A (2026-11-29).** `--verify` not reached. The repair (both causes) is docketed for **2026-12-05** (or the first BOND session after with no wave committing); PROME said not to repair and not to move more transcript blocks today.
- **Self-caught:** I first stamped STATUS, NEXUS and RECEIPT "14:0x ET" before running `date` (13:53); corrected before the freeze.

## WHAT I DID

- **Boot:** root CLAUDE.md (4 pages; pages 2–4 confirmed to eof against the harness-injected copy, same amendment line), USER.md (3), AGENTS.md (1), BOND CLAUDE.md (6) via `PROME/tools/boot_read.py` to eof; common brief `PROME/reports/2026-11-29_dark-desk-catchup/BRIEF.md`; STATUS, SCRATCH, MEMORY, PROTOCOL, CLOSEOUT read. **No pull** (brief: do not pull, do not push; several desks in one checkout). corrections rc=1 → COR-20261127-01 APPLIED (KB-BND-582 note), COR-20261127-05 NO-OP → rc=0. docket_check rc=1 (three December coupons undocketed by CUSIP) → rows added → 3/3, verified through 12/10. boot_recompute rc=1: FR2004 vintage drift on STATUS/NEXUS/SCRATCH/DEALER_CAPACITY (fixed by rewrite; THESIS lines are dated history, left) and T5YIFR distance 37 → 36 (fixed).
- **Inbox:** 1 top-level + 7 WALTER → 0 + 0 (census before and after). 7 board_log rows; all 8 to `inbox/processed/`.
- **Data:** Treasury par/real 11/25 and 11/27 (KB-BND-602); ICE 11/25 377, new 2026 high, 11/26 is a holiday carry (KB-BND-603); CAM HY weekly 11/13, 11/20 (no freeze shown, no pulled deal named = GAP); FR2004 as-of 11/18 (KB-BND-604); Fed path vendor 11/27, about 99% December (KB-BND-606); sub-threshold items logged (KB-BND-607).
- **WQ-291 armed:** PRE $45.931B pinned, bar $54.531B; `analysis/2026-11-29_catchup/wq291_5y_1124_grade.py` (dry run rc 3 GAP). Forward view NOT MET about 75% (dealer award about $6.3B vs $8.6B step).
- **3Y 12/7 bars frozen** (`registry/auction_bars/2026-12-07_91282CSB8.json`, grader-accepted). **Reopenings NOT frozen:** pre-announcement TA_WS rows lack originalSecurityTerm/maturityDate, grader GAP; preview AUDIT ONLY (KB-BND-605). No tool change.
- **WQ-750 drafts** to `PROME/inbox/2026-11-29_from-BOND_wq750-row-rewrite-drafts.md` (A/B for each row, 12-month back-scores; not in force).
- **Correction found:** the 11/25 PMMS spread 229bp used the 11/23 close; matched basis (last close before the survey) is 230bp, on the edge. STATUS corrected and labelled.
- **Stale KB:** 4 rows past Stale_By flipped to STALE (578, 585, 586, 588).

## NOT MOVED

No level, operator, instrument, score or consequence changed. Token unchanged. No grade made (no print landed since 11/25).

## NEXT SESSION (dated)

1. **Thu 12/3 after 16:15 ET (PROME wake, DOCKET L1285):** `../../.venv/bin/python analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931` (PRE re-checked; rc 2 if revised) · after the 12/3 announcement freeze 10Y-R `91282CRX1` and 30Y-R `912810UY2` through `grade_auction.py` (check the GAP cleared; if not, the tool needs a fix before 12/8) · F2 read of the 12/2 op (`buyback_f2.py`) · VX-BND-20 review · PMMS 12/3 for BND-37. (12/9 curve-shape row: disposed 11/29, none registered. WQ-761 A: encoded 11/29. Neither is owed on 12/3.)
2. 12/7, 12/8, 12/10 grades on frozen bars; 12/8 F2; 12/9 FOMC; 12/17 BND-36 (as-of 12/9; long end must reach $156.8B from $139.9B); 12/27 re-record the FOMC calendar.
3. **2026-12-05 (docketed):** repair `closeout_run.py`, so that `--self` excludes `registry/closeout_runs/` and the freeze digest copes with HEAD moving under concurrent commits (see ADDENDUM C12). Quiet session: FR2004 10/21 revision cause; the 11/27 week HY count; the TRADE.md recommendations table (position-history rows, no FROZEN banner yet). Bund/WQ400 and the VX-BND-06 proxy were read 11/29 (addendum).

## OPEN THREADS

FR2004 10/21 revision cause unchecked. Japan intervention funding (custody +$19.8B [11/18]). True CDX and the pulled-deal census unchanged (GAP). WQ291 funding window UNGRADED. Cause of the 11/27 Treasury selloff not established.

## STATED NO-OPS

THESIS/CHANGELOG (no thesis-level change; FR2004 lines are dated history) · TRADE.md (no gate state or position change) · FLOW (no channel change) · predictions (none past its timeframe, none registered) · MEMORY: one line added to the 10/29 freeze bullet (reopenings freeze after announcement).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL / DELIVERY

Sent: TERRY `AGENTS/TERRY/inbox/2026-11-29_from-BOND_catch-up-rates-credit-dealers-no-card.md` (copy in outbox); PROME drafts (above); PROME memo `PROME/inbox/2026-11-29_from-BOND_catch-up.md`. Not pushed (PROME pushes after the wave).
