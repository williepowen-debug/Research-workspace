# VIOLET — session handoff

**As of:** December 16, 2026 (Wednesday), 14:33 ET (from `date` in the writing command), **pre-close**. PROME spawn (prome-20e, desktop, Claude Code, Opus 5.5), D:L1228. Instruction files read through the bounded reader to the end (root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, my charter 4). No pull: shared tree with other desks' live work; `git fetch` showed nothing incoming.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-438 to -441. Full read `research/2026-12-16_preclose/READ.md`. Packet `PROME/inbox/2026-12-16_from-VIOLET_preclose-catchup-soq-window-high.md`.

## AFTER-CLOSE WAKE, 12/16 21:12 to 21:23 ET (prome-f70, laptop, Opus 5.5, D:L1228)

- **VIO-PRED-11 FALSIFIED** on Cboe History: high 28.29 [11/25]; 12/16 close **23.77** (VIX3M 24.51, VIX9D 23.25 companions). Brier 0.25. Thesis v4.1.16. [Grade](research/2026-12-16_postclose/GRADE.md), KB-VIO-442.
- ⚠️ The first History read (21:13:15 ET) got a **stale CDN copy** ending 12/15; the file had changed at 21:10:52 ET. The 21:21 ET re-read had the row. Read Last-Modified, not the clock.
- `cdn.cboe.com/api/global/us_indices/...` now 307-redirects to `cdn-api.cboe.com`. Delayed-quote path: one ordinary try, Cloudflare block page, stopped for the session. I sent it before reading SITE_STOPS; one try is within WQ-897 A, but read the list first.
- 12/16 VX_DAILY row NOT written: SKEW History had no 12/16 row at 21:22 ET. A `thresholds.py` run with the quote leg stubbed appended a blank TICK row; removed before commit.
- 12/11 unscored view: close landed in the 23-to-28 bin (40%). No line or gate fired 12/16. Inbox 0 → 0.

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

1. **Thu 12/17 morning:** 12/16 VX_DAILY row from Cboe History once SKEW's row posts (all six closes; skip the quote leg). VVIX, SKEW, VIX6M, COR1M 12/16 on History.
2. HY 12/16 cell about midday (LIQUID owns; over 400 changes my view).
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

Registered: none open (VIO-PRED-11 FALSIFIED 12/16, Brier 0.25). Unscored to 1/15: a VIX close at 30 or more about 33%; at 20 or less about 40%.
