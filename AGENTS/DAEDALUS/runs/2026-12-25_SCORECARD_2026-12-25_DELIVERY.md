# Weekly scorecard: December 19 to December 25, rendered on its day (PROVISIONAL)

**Written 2026-12-25 11:11 ET (`date`), laptop `WilliePOwen`, Will's own window (session 5653d693), D:L1761, on PROME's doorbell of 11:09 ET.** Renderer v1.5 (changed 12/24: a `before` bound is no date; any 20xx year reads); selftest 44/44, rc 0; render rc 0. DESCRIPTIVE ONLY; no threshold.

**Cut-off: commit `47b8e8bd86`, Fri 2026-12-25 10:52:07 ET.** Rendered 11:09 ET in a detached shared-object clone, so uncommitted work (PROME's closeout was in progress) is outside the inputs. Series file: one row appended, none changed. Render: `scorecards/2026-12-25.md`.

**PROVISIONAL.** 12/25 is a market holiday and three commits were dated 12/25 at the cut-off. A commit after the cut-off is not in this render. DAEDALUS re-renders the week at the last commit dated 12/25, at its next session and no later than the 2027-01-01 render, and names each figure that moved.

**First leg of the row (week ending 12/18): no work today.** That week was made FINAL on 12/19 at `ed3b5d31aa` (`runs/2026-12-19_SCORECARD_2026-12-18_RERENDER.md`). It was not rendered again under v1.5.

| Measure | This week (12/19 to 12/25, to the cut-off) | Prior week (12/12 to 12/18, final) |
|---|---:|---:|
| Sourced docket dispositions | 78; 0 without a source; 68 tombstones date NOT-SEEN | 139; 0; 68 |
| Terminal forecast entries (instrument) | 10: 2 HIT, 4 MISS, 1 NO-VERDICT, 3 RESOLVED-UNTYPED; 34 ledgers read, 13 files NOT-SEEN | 15: 6 HIT, 2 MISS, 1 NO-VERDICT, 2 ANNULLED, 4 RESOLVED-UNTYPED; 34, 13 |
| Touches that recorded a brief defect | 9 of 63 scored (12 defects); 1 prose-only unscored | 47 of 108 scored (71 defects) |
| Published corrections | 12 | 14 |
| Ruling stamps | 42 on 42 WQ rows; 0 DONE stamps; 38 `proposals/*RULED.md` records | 27 on 27; 0; 14 |
| Commits / author-days / logged touches | 1,653 / 9 / 338 | 1,466 / 11 / 461 |
| Zero-capital affirmative touches | 294 / 338 (0.87); see the note below | 461 / 461 (1.00) |
| PROME-only-path commits | 527 / 1,653 (0.32) | 542 / 1,466 (0.37) |

Cross-check: `git log` at the pinned commit counts 1,653. By day: 12/19 142 · 12/20 169 · 12/21 209 · 12/22 411 · 12/23 386 · 12/24 333 · 12/25 3 (to the cut-off).

## Read by hand at the owners' files (not instrument output)

| Item | Finding |
|---|---|
| The 3 RESOLVED-UNTYPED rows | HOM-11: HIT (own odds 60%). HOM-13: HIT (60%). RED-25: CORRECT (70%). So of the instrument's 10: 5 hits, 4 misses, 1 no-verdict |
| The 4 MISS rows, own odds | BRT-34 45% · FERT-15 42% · MAR-31 35% · MIDAS-22 35% (from the prediction text; its `conf_tier` cell reads PROVISIONAL). Each was given under even odds |
| The 2 HIT rows and the no-verdict | OSP-10 60%, re-marked 90% on 11/20 · OSP-13 55% · HAW-22 65% UNCALIBRATED, NO-VERDICT |
| Resolutions the instrument cannot see: **2** | WATT-14 HIT (88%) and WATT-15 HIT (45%), both graded 12/22, in `AGENTS/WATT/workbook/PREDICTIONS_ARCHIVE.tsv`, which is not registered. So at least 12 forecasts resolved, not 10 |
| Other unregistered ledgers, read for the window | VIOLET: no row with Date_Resolved 12/19 to 12/25 (one row open). VULCAN's December archive: no row dated in the window. CYPHER, GIBBS, ISHM: none resolved in the window |

HIT and MISS are ledger tokens. Four misses on calls given 35% to 45% are not four errors, so these counts are not an accuracy score.

## What moved, and what is not what it looks like

- **Zero-capital 0.87 is a log-form effect, not a capital touch.** All 44 non-affirmative cells are EMPTY, all on 12/24 (28 rows of tier `helper` and 16 of tier `subagent`). The log's own header says an empty typed cell is unknown, never zero. Each of the 44 rows carries `OK` in its `delivered` cell. The file is PROME's; whether those rows should carry `OK` in `zero_capital` is PROME's to say. Nothing was changed.
- **Dispositions fell from 139 to 78 while commits rose from 1,466 to 1,653.** Three days of the week (12/22 to 12/24) carry 1,130 of the commits. The render does not weigh a disposition.
- **Brief defects fell from 47 to 9, on a smaller base.** The cell was scored on 63 of 338 touches (19%) against 108 of 461 (23%). The share of scored touches with a defect was 14% against 44%, on a hand-filled cell.
- **Rulings rose from 27 to 42.** None cites an in-window docket line, so column 7 (78 / 42) joins two separate counts.
- **Author-days 9 against 11.** 12/25 had three commits at the cut-off, so this is the figure most likely to move at the re-render.

## Owed on the tool (D:L290, not done here)

1. Register the VIOLET ledger and the VULCAN and WATT archives. It breaks the series, so it lands with a dated note and the affected weeks restated. Unseen resolutions so far: 2 (week ending 12/11), 5 (12/18), 2 (12/25).
2. Print the scored denominator beside column 3.
3. Column 5 still counts only exact RULED heads (open since 11/25).

REVIEW: not required (scheduled run of an existing method; no code change today). The v1.5 renderer had its own review on 12/24.
