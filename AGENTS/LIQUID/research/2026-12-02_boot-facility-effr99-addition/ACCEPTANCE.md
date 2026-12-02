# Conditions: `boot.py` adds the facility's last two operations and the EFFR 99th percentile (WQ-817 item 3)

**Written before the edit:** 2026-12-02 14:5x ET, LIQUID. **Authority:** WILL_QUEUE 817 Decision 1 item 4 in the ruling packet ("after the batch, as its own change"; outside the repair's read). Rests on PROME's 13:56 ET recommendation; Will can withdraw it by naming it.
**Limit:** display only. No new line, threshold, marker band or gate. Both rows are REFERENCE rows (grade nothing); a fetch or date failure is a visible ⚪ row and a counted fetch error, never hidden.

| # | Condition |
|---|---|
| F1 | A row shows the facility's last two Repo operations (NY Fed `/api/rp/results/search.json`, last 7 calendar days; reverse repo excluded), newest first: date, release time ET, total accepted and the Treasury / agency / MBS accepted split, in $B to 3 decimals. A zero-take operation is shown, not skipped. |
| F2 | The operations row grades nothing (reference); the $50B line stays on the daily RPONTTLD total in the SRF row. |
| F3 | EFFR99 (FRED) is shown with its spread to IORB on the SAME date (as the SOFR99 row does); a date mismatch prints STALE-BASIS ⚪, visible. No line is drawn. |
| F4 | Fetch failure on either source → visible ⚪ UNAVAILABLE row with the reason, ERRORS incremented. |
| F5 | Selftest: the ops formatter on a fixture (two operations on one day, one zero-take, one reverse repo excluded) gives the expected text; falsification: drop the Repo filter and the check fails. Live run: 12/02 shows the 13:30 and 08:15 operations ($0.004B and $2.600B). |

## Result (2026-12-02 14:53 EST)

| # | Result | Evidence |
|---|---|---|
| F1 | MET | live: "2026-12-02 13:30 ET $0.004B (T 0.001 / agency 0.001 / MBS 0.002) · 2026-12-02 08:15 ET $2.600B (T 2.500 / agency 0.000 / MBS 0.100)"; the two ops add to FRED's 12/02 legs (T 2.501, MBS 0.102, agency 0.001) |
| F2 | MET | the row is a reference row (ref=True, ⚪); the SRF row still grades the RPONTTLD total |
| F3 | MET | live "EFFR99-IORB +5bps · EFFR99 3.95% − IORB 3.90%, both 2026-12-01", reference; date mismatch path prints STALE-BASIS (code read) |
| F4 | MET by read | fetch failure on either source → visible ⚪ UNAVAILABLE row; the ops path increments ERRORS. The EFFR99 failure is counted inside `fred_series` |
| F5 | MET | selftest PASS; falsified: Repo filter removed → the check fails (rc 1). Live boot rc 0, 0 fetch errors; `test_alert_srf_repair` 20/20 |

**Visibility note:** both rows are reference rows, so the default collapsed view hides them (as it hides every 🟢 row); `--verbose` shows them. A failure row is always shown.
**State: IMPLEMENTED · TESTED (author's tests) · NOT INDEPENDENTLY VERIFIED, by design: Will's ruling keeps this addition outside the repair's read.**
