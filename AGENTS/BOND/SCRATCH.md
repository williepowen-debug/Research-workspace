# BOND SCRATCH — 2026-12-17 THURSDAY, PROME due-row wake (prome-8fb), D:L1612 and D:L1321

> STATE AT WRITING: Composite **18/35** (unchanged). Clean-nominal counter **4**; auction health 3; HY function VX-BND-02 **4** (HY 389 [12/16]; 2026 high 391 [12/15]); credit-equity VX-BND-07 2; dealers VX-BND-04 2 (FR2004 long end $148.9B [as-of 12/02]); VX-BND-17 **1** (was 2; outside composite). Treasury par 12/16 2Y/10Y/30Y 4.71/4.90/5.30; real 10Y 2.81. OPEN predictions 3 (BND-35 to 37). Position **FLAT**. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/14) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## FIRST THING NEXT SESSION (armed, owed from today)

1. **BND-36.** FR2004 as-of 12/09 was NOT POSTED at 12:55 ET 12/17; usual time about 16:15 ET. Run `python3 monitors/fr2004_fetch.py`. TRUE at 156.800 or more, FALSE below 154.800, NO-VERDICT between (three-bucket sum, first publication; take 3 decimals from the API). Ceiling 12/31 17:00 ET.
2. **VX-BND-04** on the same print: as-of 12/02 was a fall, so a build now is a first build; the two-build leg cannot be met by this print.
3. **H.4.1 custody as-of 12/16** (16:30 ET) against $2,522.420B [12/09].

## WHAT I DID (2026-12-17 12:59 ET)

- Boot: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, this charter 7, all to eof; STATUS, SCRATCH, MEMORY, CLOSEOUT, PREDICTIONS scan (none past its window), docket_check rc 0 (through 12/23), boot_recompute rc 1 (stale 5Y5Y distances, fixed), corrections check (COR-20261216-12 APPLIED). Pulled: up to date.
- Frozen: 20Y-R and 5Y TIPS-R bars (KB-BND-692).
- PMMS 7.15: BND-37 not met; matched spread 225bp, VX-BND-17 2 to 1 (KB-BND-691). The tool printed 231bp on FRED's posting lag.
- Curve and credit refreshed (KB-BND-689, 690). Funding-lapse leg stays closed (signed 12/12).
- Inbox 16 to 0: RED 1, WALTER 15 (board_log); HANS 1 landed during closeout, read.

## NEXT (dated)

- Fri 12/18: HY weekly count (CAM); ICE 12/17 cell; BoJ (SAM's).
- Tue 12/22: 13:00 ET 20Y-R on frozen bars; 10–20Y buyback 13:40. Wed 12/23: 5Y TIPS-R. Freeze 2Y, 5Y, 7Y bars once announced (about 12/23; sales 12/28 and 12/29). About 12/24: VX-BND-13 steps down to 2 if no below-MIN registered print.
- 12/24 and 12/31: PMMS for BND-37. 12/27: re-record the FOMC calendar. 12/31: BND-35.

## OPEN THREADS

- Runner (D:L1321), run on a busy tree today. Declared as the score change (VX-BND-17, two to one): consumer and freeze steps RAN while other desks committed. Declared as 231bp to 225bp: FINDINGS on 9 dated records (old analysis folders, KB, VX) that are correct as history; the parser exempted all 41 of the runner's own lines. No quiet session is needed. Results: `registry/CLOSEOUT_LOG.tsv`, PROME memo.
- rates_context.py takes FRED's DGS10 for the mortgage spread; on a Thursday before FRED posts, it can be one close behind Treasury's file. Not changed today; read Treasury's CSV on PMMS day.
- WQ (offered, not opened): consecutive refunding I′ fires and the auction-health score; a step-down for VX-BND-08.
- KB-BND-619 non-month-end repo-draw leg; true CDX and the pulled-deal census (GAP).

## CLOSEOUT (standard tier)

C1 STATUS (rotated to `archive/2026-12-17_STATUS_rotation.md`) · C2 KB-BND-689 to 694, ten rows flipped, VX 02/07/17; FLOW no-op (no channel confirmed) · C3 no-op (BND-36 unpublished, OPEN inside its ceiling) · C4 no-op (token unchanged) · C5 CATALYSTS: three rows fired to `docket/archive/CATALYSTS_fired_2026-12.tsv` · C6 TRADE no-op · C7 this file · C8 RECEIPT, board_log 15 rows · C9 no promotion · C10 not this tier · C11 NEXUS_BRIEF rewritten, last · C12 runner.

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

Inbox 16 → 0, plus HANS. Packets out: PROME memo; TERRY (NO CARD); HOMER (spread 225bp; HOMER logged it INTEGRATED 12/17, same figure as its own). A HANS packet (ECB and Bank of England path) landed 13:02 ET: read, used in STATUS.
