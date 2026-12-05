# Weekly scorecard: November 28 to December 4, delivered December 5

COMPLETE, one day late (owed Friday 2026-12-04; the 12/04 DAEDALUS session closed without running it). Written 2026-12-05 13:22 ET (`date`), session daedalus-0c. Renderer v1.4 unchanged; selftest 32/32; production render rc 0. Pinned commit `c072a105a520f816ee686e76412411847d08f905`, rendered in a detached shared-object clone so that live desks' uncommitted work is outside the inputs. Series file: exactly one row appended, zero rows changed (`git diff --numstat`: 1 added, 0 removed). Render: `scorecards/2026-12-04.md` (150,013 B). DESCRIPTIVE ONLY; no threshold.

| Measure | This week (11/28 to 12/04) | Prior week (11/21 to 11/27, a holiday week) |
|---|---:|---:|
| Sourced docket dispositions | 117; 0 without a source; 68 tombstones date NOT-SEEN | 55; 2 without a source |
| Terminal forecast entries | 25: 8 HIT, 8 MISS, 1 NO-VERDICT, 6 RESOLVED-UNTYPED, 2 UNMAPPED; 34 ledgers read, 11 NOT-SEEN | 12: 6 HIT, 3 MISS, 2 RESOLVED-UNTYPED, 1 UNMAPPED |
| Recorded brief-defect catches / published corrections | 11 / 20; different populations, no ratio | 14 / 19 |
| Ruling stamps (instrument) | 72 RULED stamps on 72 WQ rows; 2 DONE stamps; 28 `proposals/*RULED.md` records | 25 on 25; 17 records |
| Commits / author-days / logged touches | 2,837 / 11 / 686 | 1,156 / 11 / 273 |
| Zero-capital affirmative touches | 666 / 686 (0.97) | 235 / 273 (0.86) |
| PROME-only-path commits | 790 / 2,837 (0.28) | 295 / 1,156 (0.26) |

Cross-check: `git log --since='2026-11-28 00:00' --until='2026-12-04 23:59:59'` at the pinned commit counts 2,837, the same figure. By day: 11/28 32 · 11/29 425 · 11/30 320 · 12/01 475 · 12/02 693 · 12/03 558 · 12/04 334. The week is about 2.5 times the prior one on commits, touches and rulings; the prior week contained Thanksgiving.

**Last week's open note, now read.** The 11/27 record left the zero-capital drop (217/218 to 235/273) unexamined. The render prints the cell values: last week's 38 non-counted cells were all blank; this week's 20 are `0` (17) and blank (3). No cell in either week names capital moved. A blank is UNKNOWN by the ledger's own schema, and `0` is outside the counted set {OK, YES, ZERO, N/A}. So the share measures how often the cell was filled with a counted word, and nothing in these two weeks reads as capital at risk.

⚠️ Column 5 still counts only exact RULED heads (APPROVED and AGREED heads are listed as done-form, by the v1.4 definition); the vocabulary decision from 11/25 is still open for the next touch of the tool.

⚠️ 17 `zero_capital` cells read `0` where the ledger header names `OK`. Whether `0` joins the counted set or the writer changes is the ledger owner's call (PROME); the renderer is unchanged.

⚠️ Activity on 12/05 before the pinned commit is inside the inputs and outside the window by date.

REVIEW: not-required (scheduled run of an existing method; no code change). Next Friday obligation December 11.

**Added 2026-12-05 13:24 ET:** PROME consumed the render and decided the `0` question (prome-ba message 13:24 ET; filed with PROME a10b350ce4): the writer uses `OK`; `0` is NOT added to the renderer's counted set. The 17 bare `0` cells are PROME's own launch rows of 11/28 and 11/29; they stay as written, so this week's 17-cell undercount stands and is named. Renderer unchanged.
