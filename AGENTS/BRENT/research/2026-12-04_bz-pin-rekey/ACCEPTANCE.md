# D:L1359 — Brent continuous-ticker re-key: acceptance conditions (written BEFORE the edit)

**Written:** 2026-12-04 11:17 EST (`date`), BRENT live session. Row: PROME DOCKET line 1359. Rule being implemented: [REGISTRY](../../workbook/REGISTRY.tsv) header "BRENT GRADED-CONTRACT RULE" ①–④ (2026-09-28). supersedes: the advisory sentence in header ③ ("BZ=F output from thresholds.py is ADVISORY ... until the registry instrument is re-keyed (that is PROME's fleet L409/L429 repair, not this edit)"), which this re-key retires. Extends existing readers; adds no check, gate or rule (Will 10/31: fewer checkers).

## Conditions (each must hold at the diff; PROME verifies)

| # | Condition | How it is tested |
|---|---|---|
| A1 | One shared resolver, `scripts/brent_pin.py`, returns the pinned ICE Brent contract by header ②: the earliest month (current calendar month through +5) whose **last trading day is after today (ET)**; last trading day = the weekday before the vendor `expireDate` (UTC date). Both `thresholds.py` and `instrument_check.py` use it; no second schedule. | Unit run on fixed dates with a stub expiry table: 11/27 → BZF27; 11/30 → BZG27 (BZF27 last trade Mon 11/30); 12/04 → BZG27; live run today → BZG27.NYM |
| A2 | **Fails closed.** If the resolver cannot name a contract (no `expireDate`, vendor error), every Brent level row is UNGRADED with a named reason. It never falls back to `BZ=F`. | Stub returning no expiries → rows listed under UNGRADED; rc 2 |
| A3 | `thresholds.py` grades the six `MKT-BZ-F-*` rows on the pinned contract and prints the contract name beside every Brent reading; `BZ=F` prints beside it as continuous context, labelled with the month it resolves to where the vendor says, and graded nothing. | Live run: alert lines and the CRUDE block name `BZG27.NYM`; `BZ=F` line marked "continuous, not graded" |
| A4 | Within 2 sessions (weekdays) either side of a pin switch, `thresholds.py` prints a ROLL WINDOW line naming both months, so header ④ (roll-induced crossings) can be applied. It decides nothing. | Stub date 12/29 with G27 last trade 12/30 → ROLL WINDOW printed |
| A5 | `instrument_check.py` probes the pinned contract for the seven rows keyed `yf:BZ.PIN` (six MKT-BZ-F-* plus THESIS-BRENT), and reports the resolved name in its detail. | Live `--id MKT-BZ-F-BELOW-85` run |
| A6 | REGISTRY: on those seven rows, only `symbol` (`BZ=F` → `BZ.PIN`), `probe` (`yf:BZ=F` → `yf:BZ.PIN`) and the descriptive text naming the series change. **No test_id, kind, status, direction, level, classification, window or last_verified changes.** Header ③'s advisory sentence and its "PROME's repair" pointer are replaced by a dated line saying the re-key landed here. | `git diff --word-diff` on REGISTRY |
| A7 | No line changes state because of the re-key. 12/04 check: pin BZG27 ~90.6 vs BZ=F (March) ~88.0; no registered Brent level (70, 75, 85, 100, 120, 140) lies between them. | Stated with the live quotes in the delivery note |
| A8 | Other `=F` rows (CL=F, NG=F, HO=F, the WTI−Brent and diesel-crack composites) are untouched: out of scope (WTI−Brent is the matched-label mode-iii rule; different instruments). | Diff shows no other rows |

## Known edge, disclosed before the edit

BZG27 vendor `expireDate` is 2026-12-31 00:00Z, so the resolver's last trading day for February is **Wed 12/30**; ICE's rule (last business day of the second month before delivery) may make it Thu 12/31. If so, the pin switches one session early on 12/30. A4's ROLL WINDOW line covers 12/28–1/01, so header ④ applies and no crossing in that window is written as a market event without re-reading both months. Re-check the ICE expiry calendar before 12/28.
