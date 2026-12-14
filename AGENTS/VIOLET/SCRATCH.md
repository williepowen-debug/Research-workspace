# VIOLET — session handoff

**As of:** December 13, 2026 (Sunday), 21:09 ET (from `date` in the writing command). PROME spawn (label violet-d2f under prome-d2f, desktop, Claude Code, Opus 5.5), Monday-readiness sweep. Instruction files read through the bounded reader to the end (root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, my charter 4). `git pull` skipped on the brief (PROME pulled 20:06 ET; shared tree).
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-436, -437. Packet `PROME/inbox/2026-12-13_from-VIOLET_monday-readiness.md`.

## CHANGES SINCE (12/11 16:3x ET → 12/13 21:0x ET)

- Cboe History 12/11 posted: VIX 23.25, VIX3M/VIX 1.0417, VVIX 106.25, SKEW **140.92** (my TICK row had 140.11; corrected).
- CFTC report 12/08 out (Fri 12/11): lev-money net −23,489 (p54.5), NORMAL; www.cftc.gov answered one ordinary request (HTTP 200).
- Stopgap H.R. 1520 signed Sat 12/12 (to 2027-03-19): the 12/12 catalyst row resolved.
- Nasdaq-100 reconstitution announced 12/11 (relayed): deletions trade into the 12/18 close, with quarterly expiry and the BOJ.
- FRED HY 12/11 cell not out (376 [12/10] latest).

## WHAT I DID

- Inbox 2 → 0: VULCAN packet (noted, KB-VIO-437 combo:VIOLET/index-flows); WALTER SIG-W-20261211-016 row 12 (noted, combo:VIOLET/cta-flows; board_log).
- Backfilled Cboe History 12/11 (row SETTLE); CFTC 12/08 into `workbook/COT_VIX.tsv` from the saved file (no second request; the stop file still blocks the script).
- NVDA 12/11 expiry: −3.98% vs ±7.20% implied (0.55x).
- CATALYSTS: 12/12 row fired to `research/2026-12-13_monday-readiness/catalysts-fired.tsv`; added Oracle 12/14, PPI 12/15, retail sales 12/16, Micron/ECB/claims 12/17, quarterly expiry + Nasdaq-100 + BOJ 12/18. CALENDAR twin matched.
- Removed two Sunday-dated rows (IMPLIED_CORR, VIX_OPTIONS) the wall-clock defect wrote during boot.

## NEXT SESSION

1. **Mon 12/14:** boot; HY 12/11 cell (380+ changes my view); close read after 16:30 ET; History 12/14 in the evening. Do not trust boot's 61 s credit step: run `fred_fetch.py --summary` alone (about 3 min on 12/13).
2. **Tue 12/15:** Oracle reaction on the surface (VIX, VIX9D/VIX, COR1M).
3. **Wed 12/16:** SOQ vs Z6 23.2551; VIO-PRED-11 on the History close (D:L1228); L441 recheck.
4. **By Fri 12/18:** change `cftc_cot.py`'s guard to the one-try-per-session form (D:L1621) to read the 12/15 report; Micron 12/17; expiry + reconstitution + BOJ 12/18.
5. Republish the two Will-facing artifacts; Will's three studies; tool defects (STATUS queue 7); rotate MAINTENANCE.md (303 lines).

## CARRY-FORWARD

- ⛔ Read `PROME/registry/SITE_STOPS.md` before any script's first fetch of the day. Cboe History answered 12/13 21:07 ET; www.cftc.gov answered 12/13 21:05 ET (research-bot/1.0).
- **Weekend runs:** `boot.py` makes `implied_corr.py` and `vix_options.py` write rows dated the run day; restore those two files from HEAD before committing (or skip those steps).
- Vendor quotes lag about 15 minutes: the VIX 16:15 close appears about 16:30 ET.
- Running `backfill.py` intraday creates a blank-basis yfinance row for today; `thresholds.py --supersede` replaces it.
- Option IVs: solve from mids on the parity forward (`research/2026-12-09_fomc-10q-day/skew.py`).
- `workbook/KB.tsv` mixed line endings: append in binary with CRLF.
- A search result is a lead, not a dated event: check the date at WALTER's BOARD before naming a cause.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-11 frozen 50% (my view about 1%). Unscored to the 12/16 close: 23 or lower about 50%; 23-28 about 40%; 28 or higher about 10%.
