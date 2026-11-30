# VIOLET — session handoff

**As of:** November 29, 2026 (Sunday), 22:50 ET (from `date`).
- **Task:** PROME prome-54 Sunday-night drain (Will 22:37 ET): whole inbox, unfinished items, set up Monday.
- **Limits:** $0; no band, threshold or letter change; no pull or push (PROME pushes the wave).
- **Canonical numbers:** [STATUS](STATUS.md); record `research/2026-11-29_sunday-night/GRADE.md`; KB-VIO-413 to -415.

## CHANGES SINCE (11/27 10:07 ET → 11/29 22:40 ET)

- 11/27 half-day close on Cboe History: VIX 23.81, VIX3M/VIX 1.0004, VVIX 107.84, SKEW 145.90, OVX 45.86. HY 377 [11/25], 11/27 unposted.
- Cboe History host now 307-redirects to `cdn-api.cboe.com` (plain host move; `curl -L` and `backfill.py` follow it).

## WHAT I DID

- Boot (four instruction files to EOF with `boot_read.py`: root 4 pages, AGENTS 1, USER 3, charter 4). Inbox 7 → 0 (6 WALTER, 1 PROME reader sweep).
- **Prediction 2' FAILED on close 1** (11/27, 23.81 ≤ 25.00); thesis v4.1.12 + CHANGELOG; matrix 36 → 33/50.
- backfill: 5 cells CORRECTED on the 11/27 TICK row, stamped SETTLE. IMPLIED_CORR 11/29 row re-dated to 11/27; six 11/29 VIX_OPTIONS rows discarded (weekend wall-clock stamp).
- Catalysts: 11/27 and 12/10 rows to the fired file; Huang week 12/01 to 12/03 added (UNCONFIRMED). Twin check clean.
- VIX weekly fall −33.7% verified 7th largest since 1990. Reader-sweep rows dispositioned in STATUS. TERRY packet.

## NEXT SESSION

1. HY 11/27 cell (FRED, expected Mon 11/30); CFTC 11/24 report; History for the 11/30 close. No grade owed.
2. Fix the weekend-stamp defect in `implied_corr.py` and `vix_options.py` (session guard as in `thresholds.py`, KB-VIO-395); DAEDALUS 8/17 script ACTIONs. (CHEAP_TAIL 11/25 and 11/27 regraded tonight.)
3. Refresh both Artifacts (cheat-sheet v19 and Operating Picture v21 still show 2' armed on the 11/25 close): owed.
4. 12/01 to 12/03 Huang hearings (VULCAN confirms); about 12/04 Nvidia 10-Q; 12/16 SOQ vs Z6, PRED-11 resolves, L441.

## CARRY-FORWARD

- **Owners:** RED (FT-06, FT-10, RED-29) · LIQUID (HY) · HENRY (gamma, SPX) · BOND (rates) · VULCAN (Nvidia) · ORACLE (priced odds) · SAM (BOJ, JPY) · BRENT and FALCON (Gulf oil).
- **Cboe History high/low cells carry bad prints**; closes only. Holiday bars: orphan VIX is no session (KB-VIO-247, D:L342).
- **Vendor change columns after a holiday** are against Cboe's holiday bar; compute changes against the last true session.
- **Weekend boots** write wall-clock-dated rows in IMPLIED_CORR and VIX_OPTIONS until item 2 is fixed: check `git diff` on those two ledgers before committing.

## OPEN HYPOTHESES

**Second leg vs slow fade (unscored):** sticky credit (HY new high 377) with vol unwound; second leg over 28 by 12/04 about 25%; PRED-11 about 15%.
