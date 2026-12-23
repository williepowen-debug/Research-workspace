# Fleet Staleness Sweep, run #9 (2026-12-23, laptop, Claude Code, Opus 5.6)

**State:** COMPLETE. Written 2026-12-23 16:59 ET (`date`). On its due day. Raw outputs: `runs/2026-12-23_STALENESS_09/`.

## 1. Detection (`scripts/ledger_staleness.py`)

| Mode | Flags | Run 8 (12/02) |
|---|---|---|
| default `--all` | 38 ledgers at 12 desks: CARL 23, MARCO 3, GIBBS 2, WAL 2, and 1 each at AEOLUS, CORAL, HENRY, ISHM, LABOR, OSPREY, OTTO, SAM | 34 |
| `--trade --all` | 0; 28 desks graded, 17 matched no trade surface and are NOT certified | 2 (CORAL and MARCO, cleared by the DECLARED FLAT recogniser of 12/10) |
| `--strict` only | 29: 24 `SCHEMA.tsv`, 4 archives or histories (BROCK, SAM x2, VIOLET), FERT `OPERATING_HISTORY.tsv` | 29 |
| `--writes` | run, not routed (root session-end step 1c-bis owns it) | same |
| `--abs-floor` | identical to default | identical |

## 2. Classification (every flagged file's header read; bodies where the header did not settle it)

| Class | Count | Files |
|---|---|---|
| REAL | 1 | LABOR `PAYROLL_VINTAGES.tsv`: vintage 11/06; the BLS release of 12/04 (November -6K, September to +3K, October to +144K) is in STATUS and not in the ledger. `NEXUS_BRIEF.md:46` publishes the bias figures from the old vintage, dated |
| DATE PASSED, outcome not stated | 1 | OTTO `HOLMAN_MONTHLY.tsv`: next row was due about 12/07 to 12/10; `STATUS.md:60` still says "due ~12/10; Will pulls the PDF". Verita blocks automation, so the source is Will |
| HELD, explained in STATUS but not on the file | 1 | HENRY `PUBLISHED.tsv`: last rows 11/19. `STATUS.md:56` says the published map is UNAVAILABLE since 11/30 (Cboe refuses automation). The file has no header saying so |
| DECLARED IN THE WRONG FORM | 2 | WAL `PREDICTIONS.tsv` (three data clocks on line 1, repeat of run 8). CARL POP `PREDICTIONS.tsv`: banner says "refresh at Jul-24 spawn; do not cite", yet the rows were graded later (P01 to P04 MISSED) and P06 closes 12/31 |
| UNDECLARED QUIET | 4 | CORAL `FL_ENROLLMENT.tsv` (third repeat), GIBBS `PERIMETER.tsv` and `READS.tsv`, SAM `GPIF_FLOWS.tsv`: slow series with no `# Cadence:` line |
| HELD, honest header | 29 | CARL 22, MARCO 3, AEOLUS `FLOW`, ISHM `FLOW`, OSPREY `FLOW`, WAL `MI3_SERIES` |

Total 38. Freezes: 0. No desk's file was edited.

Notes inside HELD:
- CARL's 22 are the 10/28 refresh cohort. The repairs of run 8 are on the files (fb9e5cad61). `STUE/TIMELINE.tsv` rows 57 and 58 now say "date passed", but line 1 still lists both dates as "Next", and the FSA figures of 9/30 (posted 12/02) are at the parent, not in STUE. `POLLY/CARRIER.tsv` says openly that Allstate's Q3 is unread, with no date.
- MARCO `MIGRATION_PROXIES.tsv` header still gives the canonical level as +22,517 with "next print ~Dec 2026". That print came 12/17 (+63,565; 2025 revised to +29,444, `MARCO/STATUS.md:38`).

## 3. Other legs

| Leg | Result |
|---|---|
| Class 10 (standing-state rows, cell-anchored) | 15 true rows and 1 false match in 147 coordination ledgers: WALTER `DOORBELL_LOG` 8 (September), LABOR `WARN_COHORT` 4 (each with a date and a source: conforming), REGINALD `BOARD_LOG` 3 (May backfill). Count equal to run 8 (15) |
| Month containers | 81 named files; 30 last committed after their month. Listed by name only, not opened; most are archives rotated at month end |
| Self | own map row 12/21; no loose dead file added to `outbox/` since 12/02 |
| Read by a second reader | NO. Run 8 had one and it corrected 5 of 27 claims; treat single-file classes here as one reader's |

## 4. Routing

Packets: LABOR, OTTO, and one PROME rollup with the header one-liners (CARL, CORAL, GIBBS, HENRY, MARCO, SAM, WAL).
