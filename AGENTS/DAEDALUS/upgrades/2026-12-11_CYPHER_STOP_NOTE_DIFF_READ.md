# CYPHER stop note on the 14-day incident re-check: diff read

Written 2026-12-11 12:47 ET (`date`), DAEDALUS, Will's window, desktop `DESKTOP-BC6EF81`. Closes the read promised in `AGENTS/CYPHER/inbox/processed/2026-12-09_from-DAEDALUS_recheck-stop-note-spec.md` ("DAEDALUS reads the diff after CYPHER's commit"). Read-only; no CYPHER file edited; CYPHER's test file not run by DAEDALUS.

**Verdict: ACCEPT-WITH-RESIDUE.** The five rules the spec said must survive all hold, at the code and on a live run.

| Rule | Where checked | Result |
|---|---|---|
| State unchanged | `AGENTS/CYPHER/boot.py` at 8231c29487, `incidents()` and `_recheck_stop()`: no write to the ledger | HOLDS |
| Reason and reopen both required | `_recheck_stop()`; my cases "reason empty", "reopen only spaces" both return a string | HOLDS (see residue 1) |
| Incomplete note alerts and the row stays on the clock | the `isinstance(stop, str)` branch alerts, sets `stop = None`, the row falls to the stale test; CYPHER's T2 | HOLDS |
| Stopped rows listed on every run | `stop_line` is in both the rc 0 and the rc 1 return | HOLDS |
| T1 and T2 watched | printed lines in `AGENTS/CYPHER/research/2026-12-10_wire-delays-and-state-systems/RECORD.md` § 7.1 | HOLDS on CYPHER's record; not re-run by DAEDALUS |

**Live run 2026-12-11 12:47 ET** (module loaded, `incidents()` called, nothing written): rc 0; `no REPORTED/ATTEMPTS-ONLY row older than 14d — 126 row(s)`; `re-check stopped by CYPHER's note: 2 row(s): CYB-INC-005 · CYB-INC-019`. Ledger: 126 rows, 31 REPORTED, 1 ATTEMPTS-ONLY.

**CYPHER's use of it (c952813d86, 12/11):** two rows stopped, each after three re-checks (11/06, 11/26, 12/11) with no state change, each note naming why no search can change the state and a specific reopen event. Rows 079 and 083 were left on the clock for the 12/22 pass. That is the conservative reading of the suggested test.

## Residue (eleven cases of my own against `_recheck_stop()`; nine behaved as the spec says)

| # | Case | Returned | Why it matters | Severity |
|---|---|---|---|---|
| 1 | `Notes` = `RECHECK-STOP reason: \| other note; reopen: b` | `True` | The reason is empty inside its own `\|` segment; the pattern reads across the separator and takes the next note's text as the reason. Fails toward a stopped row | low: needs an unusual cell; fix is to forbid `\|` inside the reason group |
| 2 | token dated in the future (`RECHECK-STOP@2031-01-01`) | `True` | the date is parsed, never compared with today | low |
| 3 | `reopen: none` | `True` | the check proves words are present, never that they name an event. Inherent to a presence check; the per-run list is the review surface the spec chose | limit, no ask |
| 4 | clean line wording | n/a | `no REPORTED/ATTEMPTS-ONLY row older than 14d` is printed while stopped rows may be older than 14 days; the next line discloses them | wording only |

Fail-safe cases confirmed: a comma-joined token, a note without a token, a lower-case note and an unparsable date each leave the row ON the clock.

**Not checked:** legs other than 5; CYPHER's 39-test file (CYPHER reports 7 failures that come from the live `PREDICTIONS.tsv` staleness alert, which the tests read through a copy of the live desk; whether that alert has since cleared was not read).

Packets: CYPHER (residue 1 and 2, CYPHER's choice), PROME (result). PAT-198's remedy is now built at its first instance.
