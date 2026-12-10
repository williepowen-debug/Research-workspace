# VIOLET — session handoff

**As of:** December 10, 2026 (Thursday), 16:2x ET (from `date` 16:18 at start of write-back). PROME spawn (session prome-82, desktop, Claude Code, Opus 5.5), Tier 1 wake on D:L1463 brought forward by WALTER's FLASH SIG-W-20261210-008. Instruction files read through the bounded reader to the end.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-434. Day record `research/2026-12-10_vix-flash/READ.md`.

## CHANGES SINCE (12/09 17:3x ET → 12/10 14:31 ET)

- Cboe History 12/09: VIX **20.73** (my TICK row said 21.53, corrected), VIX9D/VIX 1.0463, SKEW 137.02 (under 140).
- CPI 08:30 (core +0.24% m/m, PROME's BLS read). VIX low 19.89 at 09:41, then a steady chip-led slide to 26.53 at 13:40 (WALTER 008, 009).
- Cboe's quote service re-confirmed stopped for good (WALTER 20261210-001).

## WHAT I DID

- Flash read at 14:35 (vendor TICK): correlation shock (COR1M 15 → 26), rates vol and credit calm, CPI not the start; packet to TERRY; interim message to PROME (515687d725). Inbox WALTER lane 3 → 0 (e75996c911).
- Correction: a Microsoft–Nscale UK exit I named as a candidate cause is the 10/18 Telegraph item (WALTER 929034d583); removed (4c8c653c20).
- Close read: VIX 26.3-26.39 (+27%), VIX3M/VIX 0.98, VX Z6 24.79 vs F7 23.41 (backwardation), VVIX 115.7, COR1M 26.19, S&P −2.93%. KB-VIO-434. Convergence 28 → 31/50 PROVISIONAL on TICK.
- CPI and Huang rows fired (CATALYSTS, CALENDAR; `research/2026-12-10_vix-flash/catalysts-fired.tsv`).
- VIO-PRED-12: Cboe `VIX_History.csv` had no 12/10 row at 16:17 or 18:00 ET (VIX9D 28.34 and VIX6M 25.84 had posted): PENDING.

## NEXT SESSION

1. **12/11 before the open:** backfill Cboe History 12/10 (`backfill.py --spot-only --spot-days 10`); read each file's last row. If VIO-PRED-12 is still PENDING, grade it on that row (GRADE.md §6; NO-VERDICT if no row by 12/14).
2. **12/11:** grade VIO-PRED-13 (D:L1464; any close ≥ 25.00 12/07-12/11). Grade the +30%-in-5-days line (credit leg: FRED HY 12/10 first-published) and the VIX3M/VIX inversion on History; send the 🔴 rows to HENRY, RED, LIQUID if met (NEXUS CROSS-DOMAIN; outbox only if acute). Re-score the matrix on History.
3. **12/11:** NVDA 12/11 expiry vs its implied move; VIX9D/VIX into the funding deadline (00:00 12/12).
4. **12/16:** Z6 SOQ vs 24.79 settle; VIO-PRED-11 (D:L1228); L441 M1:M2 recheck.
5. Second MOVE source and CFTC replacement; Will's three studies; tool defect queue item 6; rotate MAINTENANCE.md (303 lines).

## CARRY-FORWARD

- ⛔ Read `PROME/registry/SITE_STOPS.md` before any script's first fetch of the day. Cboe History file: separate not-classed row; it answered normally 12/10.
- Vendor quotes lag about 15 minutes; `fast_info` and 1m-bar closes differ by about 0.1 (26.3 vs 26.39 at the close): quote both or name which.
- Today's TICK row was written at boot 14:31 and superseded at 16:17 (`thresholds.py --supersede`); backfill makes it SETTLE.
- Option IVs: solve from mids on the parity forward (`research/2026-12-09_fomc-10q-day/skew.py`).
- `workbook/KB.tsv` mixed line endings: append in binary with CRLF.
- A search result is a lead, not a dated event: check the date at WALTER's BOARD before naming a cause.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-12 40% (vendor close says FALSE; History grades), VIO-PRED-13 25% (very likely TRUE), VIO-PRED-11 frozen 50% (my view about 5%). Unscored to the 12/16 close: fade to 21-23 about 45%; 23-28 about 40%; close 30+ about 15%.
