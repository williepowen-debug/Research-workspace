# TERRY desk audit — 2026-12-01 16:5x EST (Will's ask in the TERRY window: "audit these in order; look for anything old, broken, stale")

Read-only pass, in the order of the key-files map given to Will. Nothing fixed yet; fixes wait for Will's go. Method: `git log` dates, path existence, `ledger_sweep.py`, `ledger_staleness.py`, `read_cap_check.py`, script selftests and compiles, decay arithmetic on `SIGNALS.tsv`.

## 1. Boot files
| Item | Finding | Severity |
|---|---|---|
| `CLAUDE.md` (23,176 B, 11/12) | Every path it names exists. Scripts `greeks.py`, `decoupling_series.py`, `inbox_paths.py` exist but are not in its KEY FILES table | low |
| `STATUS.md` (22,791 B, 70.0%) | Rotated today 77% → 69.9%; the correction edit put it 6 B over 70%. Under the 75% trigger, no action owed | ok |
| `RISK_RULES.md` / `RISK_RULES_CONSTRUCTION.md` | **Dated obligation due Thu 2026-12-03:** re-measure both halves of the 9/03 split (`read_cap_check.py`) | due |
| `RISK_SCORING.md` (7/26), `CHART_OPTIONS_WORKFLOW.md` (7/17) | Untouched 4–5 months. Method docs, not data; no defect found, but never re-read against later rules | low |
| `README.md` (7/30) | Directory map omits `charts/`, `qqq/`, `registry/`; names `RESEARCH.md` without its `options/` path | low |

## 2. Cards and their ledgers
| Item | Finding | Severity |
|---|---|---|
| `ledger_sweep.py` A–H | CLEAN: card, `SETUPS.tsv`, `INDEX.md`, `TRADE_BOOK.md` agree | ok |
| `setups/` | **63 terminal card files** (closed, dead, lapsed, shelved, declined) still sit in `setups/`; only 6 are in `setups/_archive/`. INDEX's own rule: dead cards go to `_archive/` | medium (clutter) |
| Stale "live-looking" cards | `HBAN_oct16-16P_ITM-management-card` (option expired 10/16) and `WAL65P_dec18-preprint-management` (window ended) still read CONDITIONAL in INDEX; `WAL_grind-putspread_2026-07-17` HELD DORMANT since July; `BRENT_diesel-length-scope_2026-07-26` (energy arm retired 8/7); `PRINT-TRIGGER_monoline-COF-SYF-ALLY` STAGED since July | medium |
| `setups/INDEX.md` header | "Latest bounded refresh 2026-11-02" (UNG, RSP) — a month old over a body updated today | low |
| `setups/INDEX.md` broken link | `PROME/inbox/2026-11-05_from-TERRY_UNG-dec24-call-vs-card.md` moved to `PROME/inbox/processed/` | low |
| `SETUPS.tsv` (21,453 B) | Status column correct for every row; 8 terminal rows remain (rotation not owed under 75%) | ok |

## 3. Other ledgers
| Item | Finding | Severity |
|---|---|---|
| `SIGNALS.tsv` | **9 rows LIVE past their decay bar:** 4 energy rows (COT-FUEL-35B-V2, CRACK-BASIS-ROLL, BRENT-NO-BREAK-INSTRUMENT, SIG-W-20260819-015/030; energy arm retired) and the 5 COMBO rows dated 11/06 (short bar, expired 11/27; review set 12/04). Header "last re-pull attempted 2026-10-22" | medium |
| `CARD_LEDGER.tsv` (11/27) | Will's two Robinhood QQQ 12/1 puts (658P, 655P), first seen in the 12/01 capture, have no row | low (record only) |
| `daytrading/LEDGER.tsv` | **Quiet 121 days** (`ledger_staleness.py`). `CLAUDE.md` calls the day-trade review loop STANDING, "not optional"; it is fed by `inbox/WILL/` drops and none has come (only its README) | medium (a standing duty with no input) |
| `PAPER_BOOK.tsv` | 3 OPEN rows marked 11/30: PB-0004 (KRE Dec-18 68P ×2, from TRY-FIRE-001 retired 8/21, kept open to expiry by design), PB-0010 (UNG), PB-0011 (HYG) | ok |
| `CALIBRATION.tsv` | CAL-0010 (CRWV) resolves 12/11; no overdue resolution seen in the tail | ok |
| `board_log.tsv` | `boot.py`: every action-line signal logged | ok |

## 4. Scripts
All 16 compile. Selftests pass: `ledger_sweep`, `chain_fetch`, `positions_from_forge`, `test_snapshot_coverage`, `test_spread_precision`. `risk_calc`, `grade_print`, `csv_pnl`, `decoupling_series` run. `boot.py` ran clean today. **Nothing broken.**

## 5. Folders
| Item | Finding | Severity |
|---|---|---|
| `research/` (105) | 6 entries older than 60 days; retirement-eligible by root Data Hygiene (60 days old, not boot-read, no live reference): `2026-09-25_Q1_book-exposure-map.md`, `PREREG_cre-exposure-cross-section_2026-08-20.md`, `PENDING_RISK_RULES_AMENDMENT_2026-09-14_two-pull-rule.md`. The last is a **proposed rule never adopted or declined in 11 weeks** | medium (the pending rule) |
| Top level | Retirement-eligible: `OPEN_ITEMS_2026-09-03.md` (9/08), `OPEX_2026-08-21_WRITEBACK_PREREG.md` (9/03; referenced by CALIBRATION and POSTMORTEMS, so check before moving), `PAPER_BOOK_RULING-E…2026-08-19.md` (referenced by `PAPER_BOOK_DESIGN.md`, so it stays). `LAST_COMPLETION.md` is bannered FROZEN | low |
| `grades/` | 3 JSON files from 7/21, gitignored (local only, not on GitHub) | low |
| `charts/` | Empty since 6/20 | low |
| `outbox/` | No open loops | ok |
| `inbox/` | Drained (this session) | ok |

## Proposed fixes (each waits for Will's go)
1. **Archive the 63 terminal cards** to `setups/_archive/` with `git mv`, updating INDEX paths (one commit). Retire the old cards that still look live (HBAN, WAL65P preprint, WAL grind, BRENT diesel, monoline STAGED) with a dated state line each.
2. **SIGNALS.tsv:** mark the 4 energy rows RETIRED (energy arm stand-down); re-date or retire the 5 COMBO rows at their 12/04 review.
3. **Small fixes:** INDEX header refresh and the broken UNG link; README map; add the 3 scripts to the CLAUDE.md table; CARD_LEDGER rows for the two QQQ 12/1 puts (record only).
4. **For Will:** the 9/14 two-pull rule (adopt, decline, or shelve); whether the day-trade review loop stays standing with no input.
5. **Thu 12/03:** re-measure the RISK_RULES split (dated obligation).
6. Retire the eligible research and top-level files to `archive/` (`git mv`, verbatim).
