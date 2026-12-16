# VIOLET — session handoff

**As of:** December 16, 2026 (Wednesday), 14:33 ET (from `date` in the writing command), **pre-close**. PROME spawn (prome-20e, desktop, Claude Code, Opus 5.5), D:L1228. Instruction files read through the bounded reader to the end (root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, my charter 4). No pull: shared tree with other desks' live work; `git fetch` showed nothing incoming.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-438 to -441. Full read `research/2026-12-16_preclose/READ.md`. Packet `PROME/inbox/2026-12-16_from-VIOLET_preclose-catchup-soq-window-high.md`.

## CHANGES SINCE (12/13 21:0x ET → 12/16 14:3x ET)

- VIX 24.61 [12/14], 25.40 [12/15]; VIX3M/VIX 1.0169; SKEW 135.63; COR1M 27.37; HY 391; S&P 6,893.46 (HENRY).
- December expiry settled 24.58 [12/16].

## WHAT I DID

- Cboe History 12/14, 12/15 into VX_DAILY, IMPLIED_CORR, CHEAP_TAIL; VX_TERM_HISTORY rebuilt to 12/15.
- VIO-PRED-11 window high through 12/15: **28.29 [11/25]**. Not graded.
- M1:M2 average re-checked (median 5.77): 5.6 kept.
- `cftc_cot.py` guard to one try per session (offline test, 16 checks). MAINTENANCE rotated.
- Inbox 5 → 0.

## NEXT SESSION

1. **Tonight after 16:15 ET:** vendor close is provisional. Grade VIO-PRED-11 only on the Cboe History row for 12/16 (about 21:10 ET; else Thu morning). Then PREDICTIONS row, STATUS, thesis CHANGELOG entry, the CATALYSTS row of 12/17.
2. Grade the unscored 12/11 view to the 12/16 close (23 or lower 50%, 23 to 28 40%, 28 or higher 10%).
3. Decide whether to register "a VIX close at 30 or more by 1/15" from tonight's close.
4. **Thu 12/17** HY cell, Micron; **Fri 12/18** expiry, reconstitution, BOJ, CFTC 12/15 report.
5. Republish the two Will-facing artifacts on the 12/16 close (owed since 12/10). Will's three studies; tool defects (STATUS queue 7).

## CARRY-FORWARD

- ⛔ Read `PROME/registry/SITE_STOPS.md` before any script's first fetch of the day.
- `backfill.py --spot-only` run before History posts writes a blank-basis yfinance row for today: delete it (done 12/16).
- `regime_termination.py` rewrites `research/2026-04-16_regime_termination_analysis.md` on every run: restore it from HEAD.
- `boot.py` was not run as a whole on 12/16: `thresholds.py` and `implied_corr.py` would have written 12/16 rows before the close. Its steps were run one at a time without logging; `vix_options.py` was not run.
- Vendor quotes lag about 15 minutes. Cboe revises posted VIX closes now and then (KB-VIO-429).
- `workbook/KB.tsv` mixed line endings: append in binary with CRLF.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-11 frozen 50%. Unscored to 1/15: a VIX close at 30 or more about 33%; at 20 or less about 40%.
