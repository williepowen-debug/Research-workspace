# Instrument repairs, Sunday night 2026-11-29 (VULCAN)

Written 2026-11-29 22:43 ET (`date`), BEFORE any edit (WQ-229: acceptance conditions first). Authority: CATALYSTS row 2026-12-04 "semi_watch.py SNDK silent-drop repair" and PROME DOCKET L1304 ("FIRST the semi_watch.py repair"); PROME launch message 11/29 (both L-126 defects). No band, cadence, basket or window method changes; the 11/27 S2 row and the slot-12 MAG7/LAYER rows are never rewritten.

## R1. semi_watch.py drops a ticker silently (L-126)

Defect, in the defect's terms: `fetch_cross_section()` runs `dropna(axis=1, how="any")`, so a ticker with one missing vendor day disappears from `per`; `_mean()` then averages the members that remain and writes the result under the full group label (`memory_core_1mo_pct` = "MU+SNDK" was MU alone on 11/27), and the run prints "OK - all legs fetched" with rc 0.

Acceptance conditions:
- A1. Every ticker in `TICKERS` that is absent from the final per-ticker result (dropped for a missing day, or never returned by the vendor) is named in `notes` as `dropped=<T1,T2,...>` (sorted).
- A2. A group mean (memory core, legacy memory, hdd, semicap, foundry, aicompute) with ANY member dropped is `ERR:dropped-<T...>`, never a partial mean under the full label; QQQ/SOXX keep their existing `ERR:missing`.
- A3. A spread whose input is ERR is `ERR:uncomputable` (existing behaviour, must still hold).
- A4. Any dropped ticker makes the run rc 1 (PARTIAL) and the printed verdict is not "OK".
- A5. Every ticker present: row values, notes (`window=...` only) and rc 0 are identical to the pre-repair code on the same frame.
- A6. Method unchanged: same calendar one-month window, same any-missing-day drop rule, same raw-vs-adjusted choice (auto_adjust=True as before). The repair changes what is REPORTED, not what is computed.

Neighbours (WQ-229 five): ordinary = all present (A5); overlap = SNDK dropped hits both memory core AND legacy memory, both must ERR while hdd stays numeric; a semicap name dropped (KLAC) ERRs semicap only, memory core numeric; wrong owner = N/A (single-owner tool, no shared writer); missing information = a ticker column wholly absent from the vendor frame (not just one NaN) must also be named; concurrent activity = N/A for the logic (the 11/27 lesson that a dry run does not certify the written run is a vendor-flake property, handled by the ERR itself on whichever run drops).

Tests: offline fixture `tools/test_semi_watch.py` (synthetic frames, monkeypatched spot leg, never writes S2_SERIES.tsv), plus a live `--dry-run`.

## R2. Slot-12 layer shares not citable (AVGO missing on the written run)

Read at the tool 22:45 ET, before editing. Defect, in the defect's terms: `layer_contributions()` in `tools/mag7.py` sums each tier over the members it could PRICE. On the 11/27 written run AVGO was in the SPY holdings file but the vendor returned no clean close, so `t1_pp` was NVDA+AMD+MRVL under the T1 label and `t1_share_pct` (19.0 / 44.9 / 47.0) printed as gradeable. The `validation` cell said `T1-missing:AVGO`, which uses the same word as a member that has really left the index (QRVO, a real event per SCHEMA), so a reader cannot tell a vendor failure from an index change.

Acceptance conditions (written 22:45 ET by `date`, before the edit):
- B1. A declared tier member that IS in the holdings file but has no clean close makes that tier's share cell (t1, t2, t3, platform) the literal `UNGRADEABLE` on every window, whatever the index move.
- B2. `validation` separates the two cases: `<G>-unpriced:<T>` (in holdings, vendor failed) and `<G>-missing:<T>` (absent from the holdings file, the SCHEMA meaning, unchanged).
- B3. A member absent from the holdings file (QRVO class) does not by itself make a share UNGRADEABLE.
- B4. With all members priced, the shares, `share_state` and `validation` are what the pre-repair code gives.
- B5. The pp cells keep their value and type (SCHEMA Float, required). ⚠️ Residual, NOT fixed tonight: a tier pp with an unpriced member is still a partial sum; it must be read with `validation`. Making it ERR needs a SCHEMA change (Float to String) and a validator test, which is an instrument change returned to PROME, not done here.
- B6. The 11/27 slot-12 LAYER rows are not rewritten. Their T1/T2/T3 shares stay not citable (as KB-485 says).

Neighbours: ordinary = all priced (B4); overlap = AVGO unpriced hits T1, T2 and T3 at once (nested tiers), all three UNGRADEABLE, platform gradeable; wrong owner = N/A (single-owner tool); missing information = QRVO absent from holdings (B3) together with a platform name unpriced (platform UNGRADEABLE); concurrent activity = N/A for the logic (the flake is caught on whichever run it hits).

Tests: offline `tools/test_mag7_layer.py` on the extracted helper (no download, no write). The live run is the 12/04 slot itself; no off-cadence row is written tonight.

## Results

Code commit 2faa6dc8ac (22:47 ET). Four states, kept apart:

| Repair | IMPLEMENTED | TESTED | INDEPENDENTLY VERIFIED | STILL UNRESOLVED |
|---|---|---|---|---|
| R1 semi_watch | yes, 2faa6dc8ac | `tools/test_semi_watch.py` 24 of 24 pass (A1-A6 and the neighbours; A5 checks group means against the pre-repair code on the same frame); the pre-repair `_mean` returns -34.2 (MU alone) for the 11/27 case, so the test can fail; live `--dry-run` 22:44 ET 11/29 read `memory_core_1mo_pct ERR:dropped-SNDK`, notes `dropped=SNDK`, rc 1, nothing written | no (author's tests only) | the vendor has no SNDK closes 11/20-11/27 (yfinance, read 22:45 ET), so the 12/04 row will likely carry ERR for memory core and legacy memory; restoring a number needs either a vendor backfill or a method change (per-ticker windows), which is PROME's |
| R2 mag7 layer | yes, 2faa6dc8ac | `tools/test_mag7_layer.py` 15 of 15 pass (B1-B4 and the neighbours); live `--dry-run` 22:46 ET (holdings 11/25, nothing written) printed `T2-unpriced:SNDK;T3-unpriced:SNDK;LEGACY-missing:QRVO`; AVGO priced on this run | no | tier pp cells are still partial sums when a member is unpriced (B5, needs a SCHEMA change); the 11/27 slot-12 layer rows stay uncitable for T1/T2/T3 shares and are not rewritten |

The dry-run layer figures (T1 share 40.3% 5d, 48.1% 21d, 53.2% 63d) are a TEST RECEIPT, not a series row: they are off-cadence and are not cited as slot-12 data.
