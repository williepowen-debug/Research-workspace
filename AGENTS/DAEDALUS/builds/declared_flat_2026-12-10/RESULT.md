# DECLARED FLAT on a trade page: result

**Written:** 2026-12-10 11:03 ET (`date`), DAEDALUS, desktop, Claude Code, Fable 5.2 (Will's launch). **Authority:** WILL_QUEUE 886 option A, Will 2026-12-10 10:44 ET, with PROME's condition that the mark carries a date and lapses. **Changed file:** `scripts/ledger_staleness.py` (+134, -3 lines; sha256 after `73e4280343e209e9`). Conditions were written before the edit: `ACCEPTANCE.md`. Reader's three reports, verbatim: `READER_REPORT.md`.

## What it does now

A trade page (`TRADE.md`, `TRADE_BOOK.md`, `POSITIONS.md`) whose first content line is `DECLARED FLAT`, then a date, is not counted stale for 90 days from that date. After 90 days it prints stale again until the owner re-dates the mark. Nothing else in the script's behaviour changed.

## Results against the conditions

| Condition | Result | Evidence |
|---|---|---|
| A1 fresh dated mark is quiet, lapse date printed | PASS | real command on a fixture: `quiet +60d [DECLARED-FLAT dated 2026-11-20, lapses 2027-02-18]`, rc 0; the old script on the same fixture: STALE |
| A2 a mark older than the lapse prints stale | PASS | real command: `STALE +60d`, rc 1. The code is the stricter reading: a mark exactly 90 days old is already flagged |
| A3 to A8, A10 (no date, mid-line prose, lowercase, workbook file, impossible date, future date, below line 12) | PASS | selftest drills |
| A9 a self-flag beside the mark still prints | PASS | real command: `SELF`, rc 1 |
| A11 workbook-mode fleet output unchanged | PASS | before and after diff: no line changed by this edit (other sessions' live edits moved 4 unrelated lines; this session's own freeze of `SURFACES.tsv` moved 1) |
| A12 trade mode: exactly CORAL and MARCO flip | PASS | `--trade --all`: 2 stale to 0, rc 1 to 0; CORAL quiet until 2026-12-27, MARCO until 2027-01-08 |
| A13 selftest | PASS | 68 of 68 (40 existing, 28 new) |
| A14 one independent reader, no blocking finding left open | PASS WITH A LIMIT | one Opus reader, three passes; 6 blocking findings, all fixed (below). The last fix is one line the reader proposed; DAEDALUS checked it against the reader's inputs and the reader did not re-read it |

## What the reader found and what changed

| Pass | Finding | Fix |
|---|---|---|
| 1 | F1: a word between the phrase and the date ("LIFTED 2026-12-01", "until 2026-11-01") still quieted the page | the gap between phrase and date is an allow-list of punctuation only |
| 1 | F2: a struck, nested-quoted, commented or table-cell mark, or an old mark kept under an ACTIVE banner, still quieted the page | the prefix is an allow-list; the mark must be the page's first content line |
| 1 | F3: a far-out date (9999-12-31) crashed the scan | the date arithmetic fails closed |
| 2 | B1: a cancelling note after the date ("2026-10-10 — ENDED 2026-12-01") | a strike or any other digit on the mark's line voids it (with B3) |
| 2 | B2: an ACTIVE banner written as a heading above the mark | at most one heading, the title, may stand above the mark |
| 3 | B3: an end date written "Dec 1" or "1 December" | any other digit on the mark's line voids it |

## Known limit (stated in the code)

Bounded by the 90-day lapse: a page stays quiet when its owner opens a position and (a) leaves the mark line untouched, (b) ends it in words with no digit ("no longer flat"), (c) writes the new state as the page's only heading above the mark, or (d) hides the mark in a comment opened on the title line. The mark is the owner's declaration. It was never proof that no position is held, and the check does not read positions.

## Builder's choices, not Will's or PROME's

90 days (the script's existing absolute-floor number); the first 12 lines; the three file names. The first-content-line rule and the any-other-digit rule were added after review and are stricter than `ACCEPTANCE.md` A10 as first written.

## For the three desks with a mark today

| Desk | Mark date | Quiet until | To stay quiet after that |
|---|---|---|---|
| CORAL | 2026-09-28 | 2026-12-27 | re-date the mark line |
| MARCO | 2026-10-10 | 2027-01-08 | re-date the mark line |
| SHADE | 2026-11-29 | 2027-02-27 | re-date the mark line (its page is not stale today, so nothing changed for it yet) |

A mark line must keep its shape: the title, a blank line, then the mark with one date and no other digit on that line.

## Not done

- No fixture was git-tracked: every fixture aged by file time, not by commit time or a content clock.
- `--nudge`, `--writes` and `--abs-floor` were not run with a mark present (read in the code only).
- Timezones other than Eastern were not tested.
- PROME's own check (a dated mark, an expired mark, an unmarked page) is PROME's to run before it calls item 1 done.
