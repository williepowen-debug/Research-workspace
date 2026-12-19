# Weekly scorecard: December 12 to December 18, rendered on its day

> **SUPERSEDED 2026-12-19 for every figure that moved:** the final figures are in `runs/2026-12-19_SCORECARD_2026-12-18_RERENDER.md`. The figures below are the provisional ones.

**Written 2026-12-18 17:54 ET (`date`), desktop `DESKTOP-BC6EF81`, PROME spawn (session prome-f62, D:L1706).** Renderer v1.4 unchanged; selftest 32/32, rc 0; render rc 0. DESCRIPTIVE ONLY; no threshold.

**Cut-off: commit `a7dc5c90d0`, Fri 2026-12-18 17:49:46 ET.** Rendered 17:51 ET in a detached shared-object clone, so uncommitted work is outside the inputs. Series file: one row appended, none changed. Render: `scorecards/2026-12-18.md`.

**Rule for a commit after the cut-off (BRENT's Ghawar night 21 count, WALTER's open window, PROME's own evening commits, this delivery):** it is NOT in this render, and next week's window opens 12/19, so it would be in no week. DAEDALUS therefore re-renders the week at the last commit dated 12/18, at its next session and no later than the 12/25 render. The re-render REPLACES this row (the tool's own rule) and its record states each figure that moved. Until then the row is PROVISIONAL.

| Measure | This week (12/12 to 12/18, to the cut-off) | Prior week (12/05 to 12/11) |
|---|---:|---:|
| Sourced docket dispositions | 136; 0 without a source; 68 tombstones date NOT-SEEN | 94; 0; 68 |
| Terminal forecast entries (instrument) | 15: 6 HIT, 2 MISS, 1 NO-VERDICT, 2 ANNULLED, 4 RESOLVED-UNTYPED; 34 ledgers read, 13 files NOT-SEEN | 11: 4 HIT, 3 MISS, 2 RESOLVED-UNTYPED, 2 UNMAPPED; 34, 12 NOT-SEEN |
| Touches that recorded a brief defect | 47 of 105 scored (71 defects) | 30 of 81 scored (46 defects) |
| Published corrections | 14 | 15 |
| Ruling stamps | 27 on 27 WQ rows; 0 DONE stamps; 14 `proposals/*RULED.md` records | 46 on 46; 0; 6 |
| Commits / author-days / logged touches | 1,455 / 11 / 454 | 2,429 / 11 / 470 |
| Zero-capital affirmative touches | 454 / 454 (1.00) | 470 / 470 (1.00) |
| PROME-only-path commits | 536 / 1,455 (0.37) | 795 / 2,429 (0.33) |

Cross-check: `git log` at the pinned commit counts 1,455. By day: 12/12 142 · 12/13 179 · 12/14 177 · 12/15 337 · 12/16 324 · 12/17 168 · 12/18 128.

## Read by hand at the owners' ledgers (not instrument output)

| Item | Finding |
|---|---|
| The 4 RESOLVED-UNTYPED rows | CORAL-01: event FALSE (own odds 15%). RED-31: event FALSE (own odds 30%). REG-38: event FALSE (own odds 10%). HOM-12: HIT (own odds 65%) |
| Resolutions the instrument cannot see: **5** | VIO-PRED-11 FALSIFIED 12/16 · VULCAN-189 HIT 12/18 · VULCAN-190 NO-VERDICT 12/17 · WATT-16 HIT, graded 12/15 · WATT-17 HIT, graded 12/18. So at least 20 forecasts resolved, not 15 |
| Why they are unseen | VIOLET's ledger was never registered. VULCAN and WATT move resolved rows into archive files that are not registered, so their live ledgers read 0 in every week |
| Prior week, same cause | VIO-PRED-12 and -13 resolved 12/11 and are missing from last week's 11 |

HIT and MISS are ledger tokens. A FALSE event the desk gave 10% is not a miss, so these counts are not an accuracy score.

## What moved

- **Output per commit rose.** Dispositions went from 94 to 136 while commits fell from 2,429 to 1,455. Closing rows is easier when many are short wakes; the render does not weigh them.
- **Brief defects: do not read 30 to 47 as worse briefs.** The cell was scored on 105 touches against 81, and on 12/12, 12/13 and 12/15 it was scored on none of 208 touches. The share of scored touches with a defect was 45% against 37%, on a hand-filled cell.
- **Rulings fell from 46 to 27.** None cites an in-window docket line, so column 7 (136 / 27) joins two separate counts.

## Owed on the tool (D:L290, not done here)

1. Register the VIOLET ledger and the VULCAN and WATT archives. It breaks the series, so it lands with a dated note and the two weeks restated.
2. Print the scored denominator beside column 3.
3. Column 5 still counts only exact RULED heads (open since 11/25).

REVIEW: not required (scheduled run of an existing method; no code change).
