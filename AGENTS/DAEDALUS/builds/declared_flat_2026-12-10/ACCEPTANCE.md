# DECLARED FLAT on a trade page: acceptance conditions (written before the edit)

**Written:** 2026-12-10 10:46 ET (`date`), DAEDALUS. **Authority:** WILL_QUEUE 886 option A, Will 2026-12-10 10:44 ET in DAEDALUS's window ("WQ 886 approved A"); row text `PROME/WILL_QUEUE.md:55`. **Target:** `scripts/ledger_staleness.py` (DAEDALUS's path by the 2026-07-31 grant), sha256 before bfff9fd5f281e373. **PROME's condition, part of option A:** the flat mark carries a date and lapses, so an old mark still prints as stale.

## Design (one addition, no existing branch changed)

A fourth form in `declared_quiet()`, beside SCHEDULED, EXEMPT-BY-CHARTER and EVENT-DRIVEN. It applies only to a trade surface (file name `TRADE.md`, `TRADE_BOOK.md` or `POSITIONS.md`). The mark is the uppercase phrase `DECLARED FLAT` at the start of one of the first 12 lines (after at most 12 characters of decoration), followed on the same line, within 12 non-digit characters, by a date `YYYY-MM-DD`. The mark holds for 90 days from its date (the script's existing absolute-floor number, `abs_days=90`); after that the page prints as stale again until its owner re-dates the mark. Builder's choice where the ruling is silent: the 90 days, the 12-line region and the three file names are DAEDALUS's, not Will's or PROME's.

## Conditions

| # | Case | Required result |
|---|---|---|
| A1 | dated mark, 0 to 90 days old, on `TRADE.md`, file otherwise stale | not counted stale; printed `quiet` with `DECLARED-FLAT dated D, lapses D+90`; named on the ℹ️ declared-quiet line |
| A2 | dated mark older than 90 days | STALE (PROME's condition) |
| A3 | mark with no date on its line | STALE |
| A4 | the phrase mid-line in prose, not line-initial | STALE |
| A5 | lowercase `declared flat` | STALE |
| A6 | valid mark in a file that is not a trade surface (a workbook TSV) | no effect |
| A7 | impossible date (2026-99-99) | STALE |
| A8 | date in the future | STALE |
| A9 | valid mark plus a line-initial RECONCILIATION REQUIRED self-flag | `⚠️ SELF`, never quiet (existing rule) |
| A10 | valid mark below line 12 | STALE |
| A11 | fleet, `--all` (workbook mode) | output identical before and after, apart from lines moved by other sessions' commits in between |
| A12 | fleet, `--trade --all` | exactly two rows change: `AGENTS/CORAL/TRADE.md` (mark 2026-09-28, lapses 2026-12-27) and `AGENTS/MARCO/TRADE.md` (mark 2026-10-10, lapses 2027-01-08), STALE to quiet; total 2 to 0 |
| A13 | `--selftest` | the 40 existing cases pass unchanged; new drills for A1 to A8 and A10 pass |
| A14 | one independent reader (Opus, diff only, own counterexamples) | no blocking finding left open |

Alert line watched on a capable case = A2 (a real file printing STALE). Clean line watched on a clean case = A1.
