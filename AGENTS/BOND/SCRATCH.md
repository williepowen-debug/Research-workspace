# BOND SCRATCH — 2026-12-13 SUNDAY MONDAY-READINESS SWEEP BY PROME (prome-d2f), one-touch session

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **4**; auction health 3; HY function VX-BND-02 **4** (HY 376 [12/10]; HY primary week to 12/11 nearly $8B, no freeze); credit-equity VX-BND-07 2; dealers VX-BND-04 **2 held** (FR2004 long end $148.9B [as-of 12/02]); VX-BND-08 held 2; VX-BND-17 2 (outside composite). Treasury par 12/11 2Y/10Y/30Y 4.74/4.88/5.26; real 10Y 2.79. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/12) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/13)

- **Boot (bounded):** explicit reads of root CLAUDE.md, AGENTS.md, USER.md, this charter (bounded reader, to eof); STATUS, SCRATCH, MEMORY, CLOSEOUT read. `git pull` SKIPPED (PROME's brief: shared tree, PROME pulled 20:06 ET). PREDICTIONS scan: none DUE. Corrections rc 0. docket_check rc 0 (verified through 12/23). boot_recompute rc 1: two stale T5YIFR distances on STATUS (38 → 41bp), fixed.
- **Inbox:** 0 top-level, 0 WALTER, before and after (census). Nothing to drain.
- **DOCKET line 1612 (due Mon 12/14), done tonight:** HY weekly count, week to 12/11: nearly $8B, five deals, December to date just over $12B (CAM 12/11, read 21:01 ET 12/13; KB-BND-685). Second straight week above $3B: VX-BND-02 stays 4. Funding-lapse branch already closed (KB-BND-684). FR2004 as-of 12/09 (BND-36) is Thursday's, not tonight's.
- **Treasury 12/11 curve read** (KB-BND-686): 10Y 4.88, 30Y 5.26, real 10Y 2.79, breakeven 2.09.
- **Workbook:** KB-BND-685, 686; six rows past Stale_By flipped (616, 659, 680, 646 SUPERSEDED; 645, 649 STALE). `monitors/CREDIT_PRIMARY_MARKET.md` 12/11 row. CATALYSTS: 12/15 and 12/17 rows added; runner-repair row re-dated 12/07 → 12/16.
- **Monday access tested (one request each):** FRED, NY Fed (FR2004, ACM), TreasuryDirect TA_WS, Treasury curve CSVs, FiscalData buybacks, CAM, yfinance: all answered. `analysis/2026-12-13_readiness/READS.md`.
- **Packet:** `PROME/inbox/2026-12-13_from-BOND_monday-readiness.md`. Nothing to TERRY (routine catch-up; no new investment implication).

## NOT DONE (PENDING, with times)

- **DOCKET line 1321 (runner, due 12/16):** no code edit tonight (the tree has about ten desks committing). What is left is the first clean end-to-end run on a session that declares a superseded figure; tonight declares none.
- **FRED ICE 12/11 cells:** post about Mon 12/14.

## NEXT (dated)

1. Mon 12/14: FRED ICE HY/CCC/IG 12/11 cells (VX-BND-02; step-down needs two closes at or below 350); H.15 12/11.
2. Thu 12/17: 11:00 ET announcement → freeze 20Y-R `912810UZ9` and 5Y TIPS-R `91282CRR4` bars the same day; 12:00 ET PMMS (BND-37 ≤6.97); about 16:15 ET FR2004 as-of 12/9 (BND-36 ≥$156.8B, three-bucket; a second build = VX-BND-04 upgrade leg); 16:30 ET H.4.1 custody as-of 12/16 vs $2,522.420B; ECB; BOJ 12/17–18.
3. Fri 12/18: HY weekly count (CAM). Mon 12/22: 20Y-R and the 10–20Y buyback (F2). 12/27: re-record the FOMC calendar. 12/31: BND-35, BND-37.

## FORWARD VIEW (unscored; not registered)

Unchanged: two weeks to 12/22, 10Y official 4.80–5.00 about 55% (12/11 4.88 is inside); back to 5.00 or higher about 30%; credit-led rally (HY above 400 with pulled deals) about 15%. The week to 12/11 issuance (about $8B through a selloff) argues against the tail branch for now.

## OPEN THREADS

- WQ (offered, not opened): whether two consecutive refunding I′ fires should move the auction-health score; whether VX-BND-08 should have a written step-down.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP).

## CLOSEOUT (standard tier, 12/13; end of day)

C1 STATUS (header rotated to `archive/2026-12-13_STATUS_rotation.md`; judgment, dashboard, gates, matrix evidence, catalysts, bottom line) · C2 KB-BND-685, 686, six Stale_By flips; VX no-op (no indicator moved); FLOW no-op (no channel learned) · C3 no-op (no prediction DUE) · C4 no-op (no thesis change, token unchanged) · C5 CATALYSTS: two rows added, one re-dated · C6 TRADE no-op (no gate or position change; no marks) · C7 this file · C8 RECEIPT overwritten; board_log no-op (no WALTER card consumed) · C9 no promotion (no new durable lesson) · C10 not this tier · C11 NEXUS_BRIEF rewritten (figures and a wait changed), touched last · C12 runner, no pull or push (PROME pushes). C12 run 1 FAILED on three weekday-shaped phrases of mine (claim check: "2026-12-13 Monday-readiness" twice in CATALYSTS; "Sat 12/12" in the STATUS twin, read as 2027); reworded, committed 26d4927136. Run 2 FAILED on handoff ordering (that STATUS commit postdated this file); this line rewrites SCRATCH after it; NEXUS_BRIEF declared --noop (no figure, threshold, send or wait changed since its 21:05 rewrite).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 0 → 0 (top-level and WALTER). Packets out: PROME readiness memo only.
