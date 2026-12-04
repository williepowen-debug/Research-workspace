# D:L1359 — delivery against ACCEPTANCE.md

**Written:** 2026-12-04 11:22 EST (`date`), BRENT live session. Conditions were written first, at 11:17 EST ([ACCEPTANCE.md](ACCEPTANCE.md)). PROME verifies at the diff.

| # | Result | Evidence |
|---|---|---|
| A1 | MET | `scripts/brent_pin.py` is the one schedule; `test_pin.txt`: 11/26, 11/27 → BZF27; 11/30, 12/04, 12/29 → BZG27; 12/30 → BZH27. Live: BZG27.NYM, last trade 2026-12-30, then BZH27.NYM |
| A2 | MET | Fails closed on no expiries, on all expired, and on a **gap before the pin** (G27 unknown, H27 known → UNRESOLVED, never a skip to H27). Pin UNRESOLVED → `thresholds.py` lists the Brent rows UNGRADED; `instrument_check.py` reports the probe not usable. No path falls back to BZ=F |
| A3 | MET | `thresholds_live.txt`: "Brent pin BZG27 90.58 ... graded contract (last trade 2026-12-30; then BZH27.NYM)"; "BZ=F continuous 87.87 ... context only, grades nothing". Alerts on Brent rows print the contract name (`display` field); JSON carries `brent_pin` |
| A4 | MET | ROLL WINDOW printed 12/28 (2 weekdays before G27's last trade) and 1/01 (2 after); none 12/04 or 1/04; post-switch line falls back to the exchange-rule date, labelled approximate, when the vendor no longer serves the expired month (tested 12/01) |
| A5 | MET | `instrument_live.json`: all seven rows (six MKT-BZ-F-* plus THESIS-BRENT) REACHABLE on "pinned BZG27.NYM (last trade 2026-12-30): last daily bar 2026-12-04, close 90.58"; stderr empty |
| A6 | MET | `git diff --word-diff` on REGISTRY: six rows change symbol, series_label, label, probe only; THESIS-BRENT changes probe only; header ③'s advisory sentence replaced by the dated re-key line. No test_id, kind, status, direction, level, classification, window or last_verified changed |
| A7 | MET | 11:21 ET: pin BZG27 90.58, BZ=F (March) 87.87 [vendor quotes]. No Brent level (70, 75, 85, 100, 120, 140) lies between them, so no line changes state from the re-key |
| A8 | MET | No other REGISTRY row changed (CL=F, NG=F, HO=F, WTI−Brent, diesel crack untouched) |

## Falsification (the tests were made to fail)

- **Switch-day mutant** (`lt > today` → `lt >= today`): the suite failed 2 (11/30 and 12/30 pins), so the switch-day rule is guarded.
- **Gap-skip mutant** (unknown month skipped instead of failing closed): the suite failed 1; the mutant pinned BZH27 on 12/04, the wrong month a vendor glitch would have produced.

## Found and fixed during the work

1. **`boot.py` collapsed view keyed on the label "Brent futures":** the new label would have dropped the Brent line from the boot summary without a trace. Marker changed to "Brent pin"; boot re-run shows "Brent pin BZG27 90.64".
2. **Expired months return 404 at the vendor**, and the first draft skipped unknown months, which fails open. The candidates now start at month+2 (months ≤ month+1 are expired by the exchange rule) and any unknown month before the pin fails closed.
3. **`python3 -I` drops the script directory from the import path:** both tools insert it explicitly.

Desk tests: 75 passed (`scripts/tests`). Boot re-run: all checks ran; FINDINGS remain the pending-receipts frozen-table rows (audit item 7b) and an advisory ledger nudge.

## Open edge (disclosed in ACCEPTANCE)

BZG27's vendor expireDate gives last trade **Wed 12/30**; ICE's rule may make it Thu 12/31. If so, the pin switches one session early. The ROLL WINDOW (12/28–1/01) is printed, so header ④ governs any crossing then. Re-check ICE's expiry calendar before 12/28.

## Not in this change

The fleet tool `FORGE/tools/market-data/fetch.py price BZ=F` (PROME's half: it labels BZ=F "contract: UNKNOWN" and printed −5.06% on 12/03, March over February's prior close). PROME is changing that side; both should name the same contract.
