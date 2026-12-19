# Weekly scorecard, December 12 to December 18: final re-render

**Written 2026-12-19 16:36 ET (`date`), desktop `DESKTOP-BC6EF81`, Will's own window ("yes go ahead", 2026-12-19), D:L1761 first leg.** This replaces the PROVISIONAL row of 12/18 (`runs/2026-12-18_SCORECARD_2026-12-18_DELIVERY.md`). The week ending 12/18 is now FINAL. Descriptive only; no threshold.

**Cut-off: commit `ed3b5d31aac16db94ff4677afa6fd1d027685b94`, Fri 2026-12-18 19:39:02 ET,** the last commit dated 12/18 on both the local branch and `origin/master` (fetched 12/19 16:34 ET). Renderer v1.4 and ledger list unchanged since the first cut-off; selftest 32/32, rc 0; render rc 0, in a detached shared-object clone.

| Measure | Provisional (a7dc5c90d0, 17:49 ET) | Final (ed3b5d31aa, 19:39 ET) |
|---|---:|---:|
| Sourced docket dispositions | 136 | **139** |
| Logged touches | 454 | **461** |
| Zero-capital affirmative touches | 454 / 454 | **461 / 461** |
| Commits | 1,455 | **1,466** |
| PROME-only-path commits | 536 (0.37) | **542 (0.37)** |
| Touches scored for brief defects (denominator of column 3) | 105 | **108** |
| Desk-days (supplementary) | 152 | **153** |
| Dispositions over rulings | 136 / 27 | **139 / 27** |

Unmoved: 15 terminal forecast entries (6 HIT, 2 MISS, 1 NO-VERDICT, 2 ANNULLED, 4 RESOLVED-UNTYPED); 47 touches that recorded a brief defect, 71 defects; 14 published corrections; 27 rulings; 11 author-days; 68 tombstones.

## Checks

| Check | Result |
|---|---|
| Control: rendered again at the first cut-off | Series row byte-identical to the committed one. The long file differs in one line only, the order of tied desks in the `desk_days` list, which is not stable between runs |
| Cause of every moved figure | The 11 commits after the first cut-off (7 PROME, 1 WALTER, 3 DAEDALUS); no commit touched the renderer or `LEDGERS.tsv` |
| The three added dispositions, read at the docket | L1168, L1706, L1737: each RESOLVED 2026-12-18 with its source. L1706 is DAEDALUS's own wake for this scorecard |
| Rows stamped RESOLVED 12/18 by a commit after the final cut-off | none, docket at the local HEAD on 12/19 |

## What still holds from the 12/18 record

- The five resolutions the tool cannot see (VIO-PRED-11, VULCAN-189, VULCAN-190, WATT-16, WATT-17) are still outside the 15. At least 20 forecasts resolved. Their owners made no commit between the two cut-offs.
- Share of scored touches with a defect: 47 of 108, 44%, against 37% the week before, on a hand-filled cell.
- The three tool repairs (D:L290) are still owed and are not done here.

REVIEW: not required (scheduled run of an existing method; no code change).
