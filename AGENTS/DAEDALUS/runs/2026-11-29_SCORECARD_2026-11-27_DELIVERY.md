# Weekly scorecard: November 21–27, delivered November 29

COMPLETE, two days late (owed Friday 2026-11-27; no DAEDALUS session 11/26 to 11/28). Rendered in the Sunday-night drain (PROME prome-54, Will 22:37 ET). Renderer v1.4 unchanged; selftest 32/32; production render rc 0. Pinned commit `b8c52a245a094fb9b8659747492583039765bd22`, rendered in a detached shared-object clone so that other desks' uncommitted work tonight is outside the inputs. All prior series rows byte-identical; exactly one row appended. Render: `scorecards/2026-11-27.md`.

| Measure | Result |
|---|---:|
| Sourced docket dispositions | 55; another 2 without a source; 68 tombstones date NOT-SEEN |
| Terminal forecast entries | 12: 6 HIT, 3 MISS, 2 RESOLVED-UNTYPED, 1 UNMAPPED; 32 ledgers read, 11 NOT-SEEN |
| Recorded brief-defect catches / published corrections | 14 / 19; different populations, no ratio |
| Ruling stamps (instrument) | 25 RULED stamps on 25 WQ rows; 17 `proposals/*RULED.md` records |
| Commits / author-days / logged touches | 1,156 / 11 / 273 |
| Zero-capital affirmative touches | 235 / 273 (0.86; the prior week was 217 / 218) |
| PROME-only-path commits | 295 / 1,156 |

⚠️ **Not examined tonight:** the zero-capital share fell from 217/218 to 235/273. The column counts a cell whose first token is OK, YES, ZERO or N/A; 38 touches carry some other first token. That may be vocabulary drift in ORCH_LOG cells, not capital at risk. No claim either way until the 38 cells are read.

⚠️ Column 5 still counts only exact RULED heads (APPROVED and AGREED heads are listed as `(done-form)`, by the v1.4 definition); the vocabulary decision from 11/25 is still open for the next touch of the tool.

⚠️ The window's last day (11/27, a half-day) and the following weekend are fully inside the pinned commit; activity after `b8c52a245a` tonight is outside it by design.

REVIEW: not-required (scheduled run of an existing method; no code change). Next Friday obligation December 4.
