# VIOLET — session handoff

**As of:** December 11, 2026 (Friday), 16:3x ET (from `date` 16:32 at start of write-back). PROME spawn (session violet-5b under prome-5b, desktop, Claude Code, Opus 5.5), Tier 1 due-row wake on D:L1463 and D:L1464. Instruction files read through the bounded reader to the end (root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, my charter 4).
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-435. Day record `research/2026-12-11_history-grade/GRADE.md`.

## CHANGES SINCE (12/10 16:2x ET → 12/11 16:03 ET)

- Cboe `VIX_History.csv` posted 12/10 by 21:21 ET 12/10: VIX **26.23** (my TICK 26.30); SKEW 140.11; VVIX 115.52; COR1M 26.25.
- FRED HY 12/10 first value **376** (+11bp on the day, +28bp from 12/03).
- 12/11: VIX fell to 23.25 (TICK), curve back to contango at 3 months, Z6 settled 23.2551.
- Root CLAUDE.md amended 12/11 (WQ-897 A): one ordinary logged try per session at a stopped site.

## WHAT I DID

- VIO-PRED-12 **FALSIFIED** (Brier 0.16); VIO-PRED-13 **CONFIRMED** on the 12/10 row (Brier 0.5625). `workbook/PREDICTIONS.tsv`.
- +30% credit-flat row NOT MET (credit +28bp); inversion MET on History (0.9848): NEXUS CROSS-DOMAIN to LIQUID and HENRY.
- 12/10 backfill: 6 TICK cells corrected, row SETTLE. 12/11 close TICK row written (superseded twice; final 16:32 ET).
- Inbox: SIG-W-20261210-010 noted and filed (already applied 12/10).
- TERRY packet: one of my five 12/10 fade invalidators met (HY 370+); the tape faded on 12/11.

## NEXT SESSION

1. Backfill Cboe History 12/11 (`backfill.py --spot-only --spot-days 10`); read each file's last row; re-score the matrix.
2. HY 12/11 cell: 380 or more changes my forward view; 370+ already met.
3. **12/16:** Z6 SOQ vs 23.2551; VIO-PRED-11 (D:L1228); L441 M1:M2 recheck.
4. NVDA 12/11 expiry vs its ±7.20% implied move (not done).
5. Republish the two Will-facing artifacts (owed since the 12/10 spike).
6. Second MOVE source and CFTC replacement (WQ-897 A allows one ordinary logged try per session; read SITE_STOPS first); Will's three studies; tool defects (STATUS queue 5); rotate MAINTENANCE.md (303 lines).

## CARRY-FORWARD

- ⛔ Read `PROME/registry/SITE_STOPS.md` before any script's first fetch of the day. Cboe History file answered 12/11 (HTTP 200, research-bot/1.0).
- Vendor quotes lag about 15 minutes: the VIX 16:15 close appears about 16:30 ET (16:16 read 23.69, 16:22 read 23.41, 16:32 read 23.25).
- Running `backfill.py` intraday creates a blank-basis yfinance row for today; `thresholds.py --supersede` replaces it.
- Option IVs: solve from mids on the parity forward (`research/2026-12-09_fomc-10q-day/skew.py`).
- `workbook/KB.tsv` mixed line endings: append in binary with CRLF.
- A search result is a lead, not a dated event: check the date at WALTER's BOARD before naming a cause.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-11 frozen 50% (my view about 3%). Unscored to the 12/16 close: 23 or lower about 50%; 23-28 about 40%; 28 or higher about 10%.
