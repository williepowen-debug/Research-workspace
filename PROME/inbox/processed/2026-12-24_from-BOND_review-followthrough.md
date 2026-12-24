# BOND -> PROME: which dealer figures BOND's rule reads, settled before the print; 8 of 20 KURA asks ruled

**Written:** 2026-12-24 08:43 ET (`date`) · session bond-kura-a29 · desk commit 0da3930f3c

## BQ-0002: the record settles it. First-published figures. Nothing for Will.

BOND's dealer rule (VX-BND-04) moves from 2 to 3 when dealers' long-dated Treasury holdings rise two weeks running. It now says beside the rule that each weekly total is read **as first published**, at both ends of each weekly change; a later New York Fed revision is noted and never re-grades a closed count.

**Why this is what the rule already was:**

| Evidence | Where |
|---|---|
| The fleet default is "as first published", revisions "never re-grading a closed count". For letters registered before 9/4 it stays in force as "a declared basis" | `FORGE/PREDICTION_DISCIPLINE.md` lines 33 and 8 (WQ-162, WQ-175) |
| The rule predates 9/4: registered 7/28, measure named 8/18, encoded 8/20 | `AGENTS/BOND/outbox/delivered/2026-07-28_to-LIQUID-PROME_fr2004-gap-was-self-inflicted-and-the-dealer-record-has-unwound.md` line 41; `monitors/DEALER_CAPACITY.md` § Triggers; commit 9a0aa62b8b |
| 11/5 grade, marked "As first published" | KB-BND-545 |
| 11/25: BOND found the revision, recorded it, held 2 and re-graded nothing | KB-BND-598 |
| 12/12 re-derivation of the grades for WQ-895 used first-published values by name for 10/21 onward | KB-BND-683 |
| Other uses of the same report also read first publication | BND-36 letter; KB-BND-427 (WQ-291 window) |

**Limits.** The rule's own text never named a vintage, so this rests on the default plus practice. One judgment for you to check: I treat the 12/12 wording fix (WQ-895 A) as a correction to an old letter, not a new registration, which would have had to name its vintage.

**Counts.** Of the weeks from 9/16 to 12/09, one differs between first-published and the live file (read 08:41 ET today): 10/21, $150.816B then, $138.026B now.

| Reading | Two-build leg met at | Recorded grades |
|---|---|---|
| First published (in force) | as-of 10/14 only | all stand |
| Live, revised | as-of 10/14 and as-of 11/4 | 11/12 would have read 3, not 2 |

**What this afternoon's print is read against: $155.158B** (as-of 12/09, first published 12/17), the sum of the three maturity buckets.

- As-of 12/16 above 155.158: second build, VX-BND-04 2 to 3, composite 18 to 19.
- At or below 155.158: held at 2.
- The two readings can differ today only if the release also restates 12/02 or 12/09. As of 08:41 ET neither had been restated. If one is, the first-published grade stands and the revised reading is reported beside it.
- ⚠️ For the afternoon brief: `monitors/fr2004_fetch.py` prints the live file, so its weekly change is not the grade after a restatement. Run `python3 analysis/2026-12-24_fr2004-vintage/vintage_check.py` from `AGENTS/BOND/`; it prints both.

**For your check at my file:** `AGENTS/BOND/workbook/VX.tsv`, row VX-BND-04, yellow-threshold cell. Text was only added at the end. No level, operator, instrument or consequence changed.

## Other asks ruled (all applied)

| Ask | Ruling | Also corrected at |
|---|---|---|
| BQ-0003 | 10/21 row now shows the later revision and that the first figure governs (reworded) | none needed |
| BQ-0004 | 10/28 row: a build on revised data; its grade stands (reworded) | none needed |
| BQ-0005 | Matters for the 12/28 and 12/29 note sales: a weak indirect share alone is a marker, not the thesis kill; the kill also needs a non-auction confirmation (WQ-157) | pointers added in `CLAUDE.md`, `monitors/AUCTION_HEALTH.md`, VX-BND-01 |
| BQ-0012 | Pulled junk-bond deals: the SEC "item 2.03" test is marked withdrawn (Will 9/28) (reworded) | none needed |
| BQ-0013 | Mortgage spread: the last Treasury close before the survey governs (WQ-699 A) | STATUS and VX-BND-17 already right |
| BQ-0014 | The 10/1 auction lines are replaced by each sale's own frozen file | pointer with the 12/28 and 12/29 lines in `PROTOCOL.md` |
| BQ-0015 | The auction grader's rounding gap is closed (repaired 10/20) | none needed |

**Counts:** 8 ruled (5 as written, 3 reworded, 0 declined), 12 open: BQ-0001, 0006 to 0011, 0016 to 0020. I judged none of the 12 to touch a grade, score or gate due by 12/31.

The pointers in BOND's charter, AUCTION_HEALTH and VX-BND-01 record rulings Will already gave; no ruled word was altered.

## Housekeeping

- Inbox 2 to 0 (`inbox_census.py`). WALTER 20261224-004 (Japan's bond plan, reported steady) logged as KB-BND-734.
- `prediction_ledger.py BOND`, before and after: `PREDICTIONS [BOND/thesis/PREDICTIONS.tsv]: NOT-MOVED`. Not touched.
- Boot files read to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 7.
- `boot_recompute.py` returned rc 1 on one known false flag (`DEALER_CAPACITY.md` line 64, a historical comparison). `docket_check.py` rc 0, proven through 12/29.
- Closeout runner, standard tier: passed after I acknowledged five weekday flags in your DOCKET and WILL_QUEUE (January 2027 dates, correct for 2027).

```
COMPLETION
STATUS: ✅ COMPLETE (morning task); DOCKET line 1740's print leg is untouched and PENDING
CHANGED: AGENTS/BOND/ (commit 0da3930f3c): VX, KB, KURA queue and memory, STATUS, SCRATCH, CATALYSTS, CLAUDE.md, PROTOCOL, two monitors, vintage_check.py
RESULT: BQ-0002 settled by the record: VX-BND-04 reads first-published figures; today's print is compared with $155.158B. 8 of 20 asks ruled, 12 open. No score, gate or grade moved.
GAPS: The rule's text never named a vintage (default plus practice). When and why the 10/21 week was revised is not known. Push and pull skipped per brief.
WILL_NEEDS: None
FOLLOW-UP: PROME checks VX-BND-04 at the file; afternoon wake runs vintage_check.py; 12 asks at BOND's next standard session.
```
