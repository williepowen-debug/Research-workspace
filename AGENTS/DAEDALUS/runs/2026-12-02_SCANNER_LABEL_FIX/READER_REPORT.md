# Independent reader — falsification_scan.py label fix (uncommitted diff, read 2026-12-02)

**Verdict: ACCEPT-WITH-RESIDUE.** On the live fleet the change is correct: 8 rows change, 6 STALE→CURRENT, and I opened every one; each date is a genuine owner freshness claim. The residue is all in the dangerous direction (false fresh), and no test guards against it. F1 should be fixed or explicitly accepted before commit; F2 is a wording fix.

## Findings, most severe first
**F1 — DANGEROUS (false fresh). OBSERVED, synthetic only; 0 live instances.** Change C runs the whole STAMP_LABEL over the rail stamp line. That regex accepts any label word followed by any date within 40 chars, and its old group has no left word boundary. So an event date on the stamp line now rescues a stale rail. status_rails, STATUS dated 2026-12-01, derived 2026-08-07, old code = STALE 116d for every line below:
- `Kill rail re-derived: 2026-08-07. K1 HY OAS curve inversion since 2026-11-20` → CURRENT 2026-11-20, 11d. ("in**version**" matches the old `version` label.)
- `… K2 rerun 11/28 pending` → CURRENT 3d ("re**run**")
- `…; reviewed vs CPI 11/13 print` → CURRENT 18d (a CPI release date)
- `… K3: Company restated Q3 on 2026-11-24` → CURRENT 7d (a corporate event)
- `… K4 fires if spread > 400 as of any close after 11/25` → CURRENT 6d (a date inside the criterion: the HENRY class this regex was built to stop)
- C×D: TODAY=2027-01-06, `… Levels refreshed for the 12/18 LEAP expiry` → CURRENT 2026-12-18, 18d.

Before this change these words in a header were a known weakness. C now brings them into STATUS lines, which are long and full of prose. Fix: on the stamp line, accept only a claim that comes directly after the stamp, in a small labelled set, with left word bounds (for example `(Levels|cells) refreshed <date>`, `Re-checked <date>`). Or require the claim to sit in the same sentence or parenthetical as the stamp.

**F2 — DANGEROUS by wording. OBSERVED.** For any later claim, the verdict text states as fact "(cells kept current, letters not re-derived)". The code cannot know that. It printed that sentence on all 6 event-date cases in F1. Suggested wording: "a later labelled date on the same line; not verified as a freshness claim".

**F3 — DANGEROUS, small. OBSERVED.** The new labels pick up event uses of the same words. Each of these returned a labelled stamp; old code returned None:
- `Company restated Q2 financials on 2026-11-14` → 11-14
- `Credit agreement amended 2026-11-20` → 11-20
- `Rating reviewed by S&P 2026-11-18` → 11-18
- `Position reconciled with broker 2026-11-30 (FORGE)` → 11-30
- `Graded 11/14 predictions HIT` → 11-14. A fraction is read as a date: `graded: 9/10 correct` → 2026-09-10.
- `reviewed. The election (November 3, 2026) changed` → 11-03. The 40-char window crosses the sentence.

Restated, amended and reviewed are ordinary credit-desk event words. Only the first 18 lines are exposed (state surfaces), which limits the risk.

**F4 — comment does not match code. OBSERVED.** "word-bounded on the left, so downgraded… not labels" is true only for glued prefixes. A hyphen passes `\b`: `de-graded 11/29` → 11-29, `self-reviewed 2026-11-25` → 11-25, `non-reconciled … 11/30` → 11-30.

**F5 — nuisance (false stale / lost claim). OBSERVED.** The month branch of `_DATE` (`(?:Jan|…|Dec)[a-z]*`) matches ordinary words, and the match consumes the real date that follows:
- `Updated per Decision 3 2026-11-30` → labelled None (old code: 2026-11-30)
- `Updated: Market 5, 2026 then 2026-11-30` → None

dates_in() then rejects the captured text, so the real date is lost. 0 live instances.

**F6 — D extends event-date reading across the year turn. OBSERVED.** In January, a forward bare M/D meant for next December becomes a recent past date. TODAY=2027-01-01: `Expiry 12/17` → 2026-12-17 (old code: dropped). It is the same class as old December behaviour, but it now reaches TSV bodies and inferred stamps (see C×D in F1). Nit: the comment says "every bare Jul-Dec date on January 1", but 7/2 and 7/3 on 2027-01-01 are still dropped (they are ≤183 days ahead).

**F7 — not covered (no claim made). OBSERVED.** `Updated 29 November 2026` (day-month order) → None. `Nov 12026` → 2026-11-01 (harmless parse oddity).

Exceptions: 80,000 random token strings across 4 TODAY values, including Feb 29 and Dec 31 / Jan 1 → 0 exceptions. Feb 29 roll-back cannot occur (date(yr-1,2,29) is unreachable).

## Live fleet: old vs new `--tsv` (41 rows each; LiveRef and LiveVer unchanged)
| Row | Change | Date taken | Genuine owner claim? |
|---|---|---|---|
| GIBBS EXIT_PROTOCOL | STALE 39 → CUR 10 | "R0 premise restated 2026-11-19 per Will's WQ-692" | Yes (R1/R2 were explicitly left unchanged) |
| HANS KILL_TREE | STALE 96 → CUR 0 | "Last re-graded: 2026-12-02" | Yes |
| HOMER THESIS | STALE 63 → CUR 11 | "Formally graded 2026-11-20 (0 of 5 killed)" | Yes |
| LIQUID KILL_MEMO_HY_OAS_260 | STALE 198 → CUR 1 | "graded 2026-12-01" | Yes; the drill-log row for 11/30 exists at :225 |
| MIDAS STATUS.md:53 | STALE 115 → CUR 0 | "Levels refreshed 2026-11-30" | Yes, a levels refresh. The owner says "the stamp is not restamped"; the verdict text discloses both dates |
| VIOLET CHANGELOG | STALE 76 → CUR 0 | "## December 2, 2026 — v4.1.13" | Yes |
| WAL STATUS.md:113 | STALE 40 → 34 | "Re-checked 10/28" | Yes |
| WATT KILL_MEMO | STALE 76 → 68 | "amended 2026-09-25" | Yes |

FALCON and VULCAN EXIT_PROTOCOL: verdict and stamp unchanged. Their INFERRED caveat is dropped because "Amended 2026-12-01" and "Newest entry: 2026-11-30" are now read as labels; both lines are genuine.

## Tests (labels 24 OK, status_rail 6 OK, cli 5 OK)
Tests that would still pass with the change reverted:
- month_and_day_without_year
- month_and_year_without_day
- future_month_name
- impossible_day
- unlabelled_event_date
- 40-char window
- line break
- future_labelled
- downgraded/upgraded (this one does guard the left `\b`)
- weeks_ahead
- explicit_future_year
- earlier_this_year
- claim_on_another_line
- older_labelled_never_moves_back

Behaviour no test exercises:
- Any negative case for event-word labels or event dates on a rail stamp line (F1, F3). This is the dangerous direction, and it is untested.
- The `_DATE` month branch swallowing a real date (F5).
- The D boundary at 183 days, mid-year behaviour, and the `year_hint` bypass.
- Any old-group label combined with a month-name date.

## Not read or run
- Other desks' rail lines beyond the 10 named rows. I did not do a fleet-wide grep for event words on stamp lines; the diff showed only MIDAS and WAL rail lines changing.
- The sweep #5/#6 run records the comments cite.
- The full test suite, by instruction.

## Follow-up read of the fix round

Read only the fix round: `_MONTH`/`_MONTH_DATE`, `_NEW_LABEL`/`_ADJACENT`, `RAIL_LINE_CLAIM` and `after`, the new verdict text, the rule-D comment, and the `IndependentReadFindings` tests. Every result below is OBSERVED (I ran it). The three test files pass (all OK).

On the live fleet nothing changed since round 1: the same 8 rows changed against HEAD, all eight are the genuine owner claims checked in round 1, and the other 33 rows are identical.

### 1. Round-1 inputs re-run
| # | Input | Now returns | Status |
|---|---|---|---|
| F1 | inversion / rerun / CPI 11/13 / restated Q3 / "as of any close after 11/25" / "refreshed for the 12/18 LEAP expiry" (Jan) | all STALE-FLAGGED 2026-08-07 | CLOSED |
| F2 | rail verdict text | "…taken as the owner's claim and NOT verified as a freshness claim" | CLOSED |
| F3 | restated on / reviewed by S&P / reconciled with broker / "reviewed. The election (Nov 3, 2026)" | None | CLOSED |
| F3 | "Credit agreement amended 2026-11-20" | 2026-11-20 | ACCEPTED-AS-STATED-LIMIT |
| F3 | "Graded 11/14 predictions HIT" | 2026-11-14 | **OPEN (false fresh)** — see N3 |
| F3 | "graded: 9/10 correct" | 2026-09-10 | **OPEN** (fraction read as a date) |
| F4 | de-graded / self-reviewed | None | CLOSED |
| F4 | non-reconciled … as of broker 11/30 | 11-30, now through the old "as of" group | CLOSED for the new words; old group unchanged by decision |
| F5 | "Decision 3 2026-11-30", "Market 5, 2026 then 2026-11-30" | 2026-11-30 | CLOSED |
| F6 | Jan 1, "Expiry 12/17" | 2026-12-17 | ACCEPTED-AS-STATED-LIMIT; not reachable on a rail line (F1 row) |
| F6 | comment nit (Jul 1–3 still dropped) | comment rewritten to "more than 183 days" | CLOSED |

### 2. New counterexamples aimed at the fix, most severe first
**N1 — DANGEROUS (false fresh): a scheduled or negated date in label form reads as a claim once that date has passed.** The adjacency rule checks only what comes AFTER the word, never what comes before it.
- Rail line, re-derived 2026-08-07, STATUS 2026-12-01 (should all stay STALE 116d):
  - "Levels to be refreshed 11/30 (owed, not done)" → **CURRENT** 2026-11-30, 1d
  - "Next reviewed: 2026-11-25 per DOCKET" → **CURRENT**, 6d
  - "Not re-checked 2026-11-20 — skipped for CPI" → **CURRENT**, 11d
- Header (labelled_stamp):
  - "Next to be reviewed 2026-11-30 (not yet done)" → 2026-11-30
  - "Due to be re-graded: 11/30" → 2026-11-30
  - "Not reviewed 2026-11-20 — skipped" → 2026-11-20

The existing test `to be reviewed 2027-02-20` passes only because that date is still in the future; the same text clears the surface the day after the due date. Not named as a stated limit. Suggested fix: refuse a label word preceded within a few characters by to be / next / not / due / owed / unless / if, and add the six strings above as tests.

**N2 — DANGEROUS: one leg's date clears the whole rail.**
- "K1 last reviewed 2026-08-07; K3 re-graded 11/28 (FIRED); K2, K4 not reviewed" → **CURRENT** 2026-11-28. One leg was graded; two legs say "not reviewed".
- "K2 fires unless FRED series refreshed 11/25 > 400" → **CURRENT** 2026-11-25. A criterion written in label form.

This is the MIDAS reading carried to its limit, and it is not named as a limit. The new verdict text does show both dates.

**N3 — DANGEROUS (fraction read as a date), and a test that substitutes for my input.**
- "reviewed: 11/12 legs intact" on a rail line → **CURRENT** 2026-11-12, 19d.
- "re-checked 3/4 legs" → 2026-03-04 (old date, so the nuisance direction).
- The F3 test uses "graded **the** 2026-11-14 predictions HIT", which passes. My actual input, "Graded 11/14 predictions HIT", still returns 2026-11-14, and no test covers it.

**N4 — nuisance (false stale; the real date is lost):**
- "Updated Nov 20 2026-11-29" → 2026-11-20 (the month-name match uses up the ISO year)
- "re-checked 30 Nov 2026" → None (day-month order not read)
- "reviewed Mon 11/30" → None
- "`reviewed` 2026-11-20" → None
- "_reviewed 2026-11-20_" → None: an underscore counts as `\w`, so the lookbehind blocks markdown italics
- "\*(Re-checked 11/28)\* Kill rail re-derived: 2026-08-07" → STALE (a claim before the stamp is ignored by design)
- A second stamp on the same line, "· Kill rail re-derived: 2026-11-29", is ignored → STALE

**N5 — held as intended:**
- pre-graded / ungraded → None
- newline between the label and the date → None
- spaces, tab and colon between the label and the date, more than 6 characters → None
- "the kill may 3 2026 fire" → None
- "Mar5,2026" and "November 30, 2026" after "refreshed" → read correctly
- C×D in January: "Re-checked 12/18" → 2026-12-18, which is correct for a past check

### 3. Comments against the code
- "not preceded by a letter, digit or hyphen": the code also refuses an underscore (`\w`), which is why markdown italics fail (N4). Minor inaccuracy.
- "only spaces, a colon, markdown marks or 'on' between": matches `_ADJACENT` (`[ \t:*_]{0,6}`, optional `on`). Backticks are not included. Accurate.
- `RAIL_LINE_CLAIM` comment ("short word set, left-bounded, date directly after"): matches the code. Neither it nor the stated limits mention N1 (scheduled or negated forms) or N2 (one-leg or criterion dates).
- status_rails comment still says "The letters were derived once and the cells are kept current" as a general premise. The verdict text no longer asserts it, so this is acceptable as an account of the MIDAS case.
- Rule-D comment: now accurate ("more than 183 days"; the known limit is stated).

**Verdict: ACCEPT-WITH-RESIDUE.** The live fleet is correct, and F1–F5 are closed or stated. The open residue is all in the dangerous direction: N1 (scheduled or negated dates clear a surface once the date passes) and N2/N3 (one-leg dates, criterion text and fractions on the rail line), with no test for any of them. N1 is cheap to close and should go in before commit; N2/N3 should be fixed or added to the stated limits.

## Final confirm, round 3

Everything below is OBSERVED. The three test files pass (all OK). Live fleet on today's tree: 41 rows, and no row differs from round 2 (verdict, stamp, reference date, age or verdict text). I did not run the 11/30 tree.

### 1. N1–N4 re-run
| Input | Now | Status |
|---|---|---|
| Rail: "Levels to be refreshed 11/30 (owed, not done)" / "Next reviewed: 2026-11-25" / "Not re-checked 2026-11-20" | STALE 2026-08-07 | CLOSED |
| Header: "Next to be reviewed 2026-11-30" / "Due to be re-graded: 11/30" / "Not reviewed 2026-11-20" | None | CLOSED |
| N2a: "K1 last reviewed 2026-08-07; K3 re-graded 11/28 (FIRED); K2, K4 not reviewed" | CURRENT 2026-11-28 | STATED-LIMIT (2) |
| N2b: "K2 fires unless FRED series refreshed 11/25 > 400" | STALE | CLOSED |
| N3: "reviewed: 11/12 legs intact" (rail), "Graded 11/14 predictions HIT", "graded: 9/10 correct", "re-checked 3/4 legs" | STALE / None | CLOSED |
| N4: "_reviewed 2026-11-20_" | 2026-11-20 | CLOSED |
| N4: "Updated Nov 20 2026-11-29" → 11-20; "re-checked 30 Nov 2026", "reviewed Mon 11/30", "\`reviewed\` 2026-11-20" → None | unchanged | OPEN, nuisance only; not stated |
| F3: "Credit agreement amended 2026-11-20" | 2026-11-20 | STATED-LIMIT (1) |

### 2. Fresh counterexamples against `_claims`, dangerous direction first
Rail line re-derived 2026-08-07, STATUS 2026-12-01; each should be STALE at 116 days.

**R1 — DANGEROUS: the guard-word list misses common scheduling and negation forms.**

| Input | Rail | Header |
|---|---|---|
| "Levels must be refreshed 11/30" | **CURRENT** 1d | 2026-11-30 |
| "Levels should be refreshed 2026-11-30" | **CURRENT** | 2026-11-30 |
| "Hasn't been reviewed 2026-11-20" | **CURRENT** 11d | 2026-11-20 |
| "Wasn't re-checked 11/20, skipped" | **CURRENT** | 2026-11-20 |
| "Planned: re-checked 2026-11-30" | **CURRENT** | 2026-11-30 |
| "Expected re-graded 2026-11-28 by RAV" | **CURRENT** | 2026-11-28 |
| "No leg re-graded 2026-11-28" | **CURRENT** | 2026-11-28 |
| "Awaiting owner, reviewed 2026-11-29 draft only" | **CURRENT** | 2026-11-29 |

**R2 — DANGEROUS: the 28-character window can be outrun.** "Levels to be, per the WQ-758 ruling of last week, refreshed 11/30" → **CURRENT** 1d.

**R3 — DANGEROUS: the count rule only fires when a letter follows.** A count followed by punctuation is still read as a date:
- "reviewed: 11/12." → **CURRENT** 2026-11-12, 19d
- "reviewed 11/12 (legs intact)" → **CURRENT** 19d
- "graded 9/10, all HIT" → header 2026-09-10

**R4 — DANGEROUS, pre-existing, and outside `_claims`: the older label group has no guard at all.** In a header, "Levels to be refreshed 11/30" → 2026-11-30, and "Levels must be refreshed 11/30" likewise. The header side of N1 is closed only for the nine new words; "refreshed", "updated" and "revised" still read a scheduled date. Not named among the stated limits.

**R5 — nuisance (fails toward STALE, which is the loud direction):**
- The count rule drops genuine claims followed by prose: "Re-checked 10/28 no carrier has landed" → STALE (WAL's real line has a colon, so it is unaffected); "re-graded 11/28 HIT" and "re-checked 11/28 closes, no fire" → STALE.
- The clause guard over-blocks: "Not fired, re-checked 2026-11-28" → STALE (a comma does not split the clause); "Kill not hit — reviewed 2026-11-28" → STALE.

**Held as intended:**
- "(not re-derived; levels refreshed 2026-11-30)" → CURRENT (the `;` split keeps it)
- "Next: K2. Levels refreshed 2026-11-30" → CURRENT (the `.` split)
- "Notably reviewed …" → CURRENT (word boundary on "not")
- "cells checked if needed — refreshed 2026-11-30" on the rail → STALE

### 3. Verdict
**ACCEPT-WITH-RESIDUE.** Record as stated limits, all false-fresh:
- (3) the guard list is a word list, so scheduling or negation outside it reads as a claim (must/should be, hasn't/wasn't, planned, expected, awaiting, no);
- (4) a guard more than 28 characters before the word is not seen;
- (5) a count followed by punctuation rather than a word reads as a date;
- (6) the older label group (refreshed/updated/revised…) carries no scheduling or negation guard in headers.

Plus the nuisance residue R5 and the N4 formats. None of these occurs on today's live fleet.
