# VIOLET — session handoff

**As of:** December 19, 2026 (Saturday), 17:56 ET (from `date`), markets closed. Will's window (desktop, Claude Code, Opus 5.5), launched from the desk directory.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-448. Analysis behind them: `research/2026-12-18_expiry-micron/READ.md`.

## CHANGES SINCE (12/18 16:33 ET → 12/19 17:56 ET)

- 12/18 posted on Cboe History and matched the vendor prints: VIX 17.39, VIX3M/VIX 1.1668, VVIX 87.58. SKEW 147.39 (new). LOW_VOL official.
- LIQUID graded GATE-LIQ-076 W3 MET for 12/18 on these figures (16:34 ET 12/19). No packet owed.
- FRED's chart file (fredgraph.csv) refuses this machine since 10:20 ET 12/19.

## WHAT I DID

- 12/18 rows in VX_DAILY, IMPLIED_CORR, CHEAP_TAIL (3 of 4, ARMING), OVX, JPY_VOL.
- Thesis v4.1.17. Convergence 26/50.
- Both Will-facing pages refreshed on the 12/18 close; cheat-sheet gauge markers and labels repaired.
- SIG-W-20261218-012 logged; COR-20261218-12 receipted APPLIED. Inbox 1 → 0.

## NEXT SESSION (Mon 12/21 after the close)

1. Post-expiry read: VIX, VIX9D/VIX, VVIX; did the S&P move less than 1%?
2. The 12/18 HY cell, from LIQUID. VIO-PRED-14 starts counting 12/21.
3. Cheap-tail: if VIX closes at 16 or less with the other three legs, it is OPEN and goes to Will via TERRY.

## CARRY-FORWARD

- ⛔ Read this file and `PROME/registry/SITE_STOPS.md` BEFORE running `boot.py`. On 12/19 I ran it in the same batch as the reads. Its CFTC step fetches www.cftc.gov when the ledger is stale, and its credit step calls FRED's refused chart file. Run the other steps one by one.
- On a weekend `boot.py` writes rows under the wall-clock date (IMPLIED_CORR, VIX_OPTIONS). Remove them; write the session row from Cboe History.
- `fred_fetch.py` has no working route while that refusal lasts. PROME names the keyed host read by `FORGE/tools/market-data/fetch.py`.
- `fb_grade.py` failed at boot (base close 2026-09-10 unavailable). Cause not looked into.
- The HY and CCC cells dated 1/04 fall on index arithmetic (HY about 8 to 19bp). Not relief; see STATUS Credit line.
- Any coiled-spring arming up to 12/28 is the weaker post-spike kind.
- `workbook/KB.tsv`: append in binary with CRLF. `regime_termination.py` rewrites a research file on every run: restore it from HEAD.

## OPEN HYPOTHESES (unscored unless registered)

Registered: **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%). Unscored to 1/15: 25 or more 18%; 30 or more 7%; 15 or less 35%.
