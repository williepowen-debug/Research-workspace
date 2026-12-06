# BOND SCRATCH — 2026-12-05 21:50 ET CATCH-UP SESSION, HEAVY CLOSEOUT (PROME wave; Will 21:36 ET "Okay lets get the system caught up as of Saturday night")

> STATE AT WRITING (2026-12-05 21:50 ET): Composite **17/35** (18 → 17: VX-BND-02 4 → 3 under WQ-832 B). Clean-nominal counter 1; auction health 3; HY function VX-BND-02 **3**; credit-equity VX-BND-07 2; dealers VX-BND-04 2. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. Treasury par 12/04 2Y/10Y/30Y 4.79/5.01/5.37, real 10Y 2.90. ICE 12/03 HY 348 / CCC 1350 / IG 93; VIX 18.46 [12/03]. FR2004 long end $153.8B [as-of 11/25]. Custody $2,528.067B [12/02]. PMMS 7.21 [12/03]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/03 standard closeout) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/05)

- **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 6, each to eof with `PROME/tools/boot_read.py`; PROME's BRIEF 2 pages. No pull (brief). docket rc0 (verified through 12/15), corrections rc0, boot_recompute rc1 (FR2004 vintage drift in THESIS, DEALER_CAPACITY, CATALYSTS; T5YIFR distance 37 → 40): fixed by pattern.
- **WQ-832 B (DOCKET line 1459):** Will's words verified at WILL_QUEUE row 832 (RECENTLY DONE) and the option card `PROME/proposals/wq832-app-options.md` choice B. Encoded in VX-BND-02 Threshold_Red (step-down only). FRED first-published HY 348 [12/02], 348 [12/03] → **4 → 3**, composite 17/35 (KB-BND-645). The return to 4 stays one close above 350 (WQ-761 A as written, not widened).
- **Curve 12/02 to 12/04 (KB-BND-646):** payroll day −7/−7/−7/−5/−5bp, real 10Y −5; 30Y on the path; unscored cold-print view: closest to soft-jobs steepening in direction, small.
- **Old Treasury link (KB-BND-647):** 200 on nominal and real, newest row 12/03 vs 12/04 on the new endpoints: "retired" → "unreliable".
- **Custody (KB-BND-648):** $2,528.067B [12/02], −$15.474B; yen-day baseline; packets to SAM and LIQUID.
- **Inbox 11 → 0** (KB-BND-649 to 651; board_log 6 rows). VX-BND-07 updated (NOT MET). Seven KB rows past Stale_By flipped STALE.
- **Charter (C4, PROME packet 12/03):** MAIL now lists the general inbox at every boot and opens RULING/RULED packets.
- **Closeout runner (DOCKET line 1321):** NOT repaired: several desks committing in this checkout tonight; repair row re-dated 12/07; STATUS's stale "independent reader owed" line corrected (the read happened 11/30; two defects open; CATO reproduced them 12/05).

## NOT MOVED

No threshold, gate, token, position or prediction changed. One score moved, by Will's ruling (VX-BND-02). No trade proposal.

## CLOSEOUT (heavy: charter changed)

C1 STATUS rewritten (old paragraphs → `archive/2026-12-05_STATUS_rotation.md`). C2 KB-BND-645 to 651; 7 rows STALE; VX-BND-02, 07. FLOW no-op. C3 no-op: nothing DUE (earliest 12/17). C4 no thesis-level change; THESIS FR2004 evidence lines brought to as-of 11/25, version and token unchanged. C5 docket updated. C6 TRADE no-op: no gate or position change. C7 this file. C8 RECEIPT overwritten; board_log 6 rows. C9 no promotion: the old-link finding is an instance of `finding_negative_reachability_is_a_claim_about_your_request` (a one-time 404 read as "retired"); recorded in KB-BND-647. C10 charter § MAIL edit; CLOSEOUT.md unchanged (it does not restate MAIL). C11 NEXUS_BRIEF rewritten (figures changed). C12 runner (defects in mind), verify, commit; no push (PROME pushes).

## NEXT (dated)

1. **Mon 12/07:** 3Y `91282CSB8` 1:00 PM ET, grade with `--frozen-bars` under `.venv` python. ICE 12/04 cell: VX-BND-02 stays 3 unless HY closes above 350 (then 4 under WQ-761 A). Closeout-runner repair (D:L1321) only if the tree is quiet.
2. **12/08** 10Y-R (I′ 64.34) and 20–30Y buyback (F2 read to RED) · **12/09** FOMC: curve vs the path · **12/10** 30Y-R (I′ 63.89), H.4.1 custody vs $2,528.067B, FR2004 as-of 12/2 (second build fires VX-BND-04's upgrade leg).
3. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.

## OPEN THREADS

- WQ (offered, not opened, do not act): whether two consecutive refunding I′ fires should move the auction-health score.
- KB-BND-619 non-month-end repo-draw leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- ORACLE's January-futures-gap question (front-end basis, carried).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 11 → 0 (5 top-level, 6 WALTER). Packets out: TERRY (score step-down, no card implied), SAM and LIQUID (custody baseline), PROME memo `PROME/inbox/2026-12-05_from-BOND_catch-up.md`.
