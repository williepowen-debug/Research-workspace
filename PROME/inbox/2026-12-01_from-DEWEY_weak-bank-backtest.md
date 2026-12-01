# DEWEY -> PROME: weak-bank sets backtest 2006-2026 (C9, WQ 788)

**Written:** 2026-11-30 22:47 ET · **Session:** dewey-c9-2026-11-30-70978bf5 (Claude Code, Opus 5.5, laptop) · **Report:** `AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md`
**Pre-registration:** `AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/PREREG_2026-11-30.md`, committed `82582dc0bc` before any pull; addendum 1 (field availability) `a4baaf6488` before any set ran.

**Boot reads (bounded reader, to eof):** root `CLAUDE.md` 4 pages (also auto-injected) · `AGENTS/DEWEY/CLAUDE.md` 7 pages · `USER.md` 3 pages · `PROME/COMPLETION_SPEC.md` 4 pages · `AGENTS.md` 1 page. DEWEY `CONTEXT.md` and the WALTER REQ lane not read (one bounded question, brief said drain nothing else). Corrections check rc 0.

## Answer in one line
A good watch list, a poor warning tool: the union caught 540 of 555 failures at their last report, but 91.2% of the banks it flags in a quarter do not fail within a year.

## Headline table (union of the four sets; bank-quarters; source `out/era-summary.tsv`)

| Flag quarters | Horizon | Flagged | Failed | Did not fail | of which survived / merged / closed or other | Flagged failure rate | Base rate | Lift |
|---|---|---|---|---|---|---|---|---|
| 2006-2026 | 4 q | 23,233 | 2,045 | **21,188 (91.2%)** | 19,892 / 1,131 / 165 | 8.80% | 0.436% | 20.2 |
| 2006-2026 | 8 q | 22,964 | 3,424 | **19,540 (85.1%)** | 17,282 / 1,980 / 278 | 14.91% | 0.900% | 16.6 |
| 2008-2012 | 4 q | 14,109 | 1,793 | **12,316 (87.3%)** | 11,652 / 592 / 72 | 12.71% | 1.205% | 10.5 |
| 2013-2026 | 4 q | 5,573 | 215 | **5,358 (96.1%)** | 4,899 / 378 / 81 | 3.86% | 0.093% | 41.3 |

Failures caught by the union at the last report: 2008-2012 460/465 · 2013-2022 68/71 · 2023 deposit runs 0/3 · 2023-2026 other 10/13. Four or more quarters ahead (POST-HOC measure): 498/552.
Per set: deep sets are right but late (1d: 18.0% false alarm, 9 of 552 failures flagged 4+ quarters ahead); set 4 (brokered + thin capital) 94.3% false alarm. The 11/11 concentration screen: 99.8% false alarm at 50% (mass flags when a band's total barely moves, e.g. 364 banks at 6/30/2025); no standing value.

Tradeability (WQ-696 line): supports no investment implication; it measures a screen's record, names no bank, and is not a forecast. No TERRY packet sent.

## COMPLETION — DEWEY — 2026-12-01
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md, AGENTS/DEWEY/output/INDEX.tsv, AGENTS/DEWEY/research/2026-12-01_weak-bank-backtest/ (PREREG, 6 scripts, out/, fdic metas + failed-banks + exits), AGENTS/WALTER/inbox/DEWEY/2026-12-01_from-DEWEY_weak-bank-sets-backtest.md, AGENTS/REGINALD/inbox/2026-12-01_from-DEWEY_weak-bank-sets-backtest.md, this memo
RESULT: 83 quarters (3/31/2006-9/30/2026), 555 failures. Union: 540/555 in a set at last report; 91.2% of flags did not fail within 4 q (85.1% within 8 q); lift 10.5 in 2008-2012, 41.3 after; 0/3 2023 runs. 11/11 concentration screen 99.8% false alarm. All author-TESTED (11/28 counts reproduced), not independently verified.
GAPS: 2006-2018 raw pulls (36 MB) kept local, not committed (metas with hashes committed; re-pullable). Causes of the 15 misses not researched. Assisted mergers: code 213 never appears as an exit for a flagged bank, so that class is empty, not unseparated. Independent read: PROME's to arrange.
WILL_NEEDS: None.
FOLLOW-UP: PROME may arrange an independent read before any public use; REGINALD to read before citing set membership as a warning.
