# Weekly scorecard: December 5 to December 11, delivered December 12

COMPLETE, one day late (owed Friday 2026-12-11; the 12/11 DAEDALUS session ended without running it and without a closeout). Written 2026-12-12 17:16 ET (`date`), session daedalus-7f (7f31a23f), desktop `DESKTOP-BC6EF81`. Renderer v1.4 unchanged; selftest 32/32, rc 0; production render rc 0. Pinned commit `3a91703dac4a5e54832967871b6726546b4d4202` (the last commit of Friday 12/11, 23:22 ET), rendered in a detached shared-object clone so that live desks' uncommitted work and all of Saturday's activity are outside the inputs. Series file: exactly one row appended, zero rows changed (`git diff --numstat`: 1 added, 0 removed; the live file equalled the pinned copy before the append, `cmp` rc 0). Render: `scorecards/2026-12-11.md` (157,655 B). DESCRIPTIVE ONLY; no threshold.

| Measure | This week (12/05 to 12/11) | Prior week (11/28 to 12/04) |
|---|---:|---:|
| Sourced docket dispositions | 94; 0 without a source; 68 tombstones date NOT-SEEN | 117; 0 without a source |
| Terminal forecast entries | 11: 4 HIT, 3 MISS, 2 RESOLVED-UNTYPED, 2 UNMAPPED; 34 ledgers read, 12 NOT-SEEN | 25: 8 HIT, 8 MISS, 1 NO-VERDICT, 6 RESOLVED-UNTYPED, 2 UNMAPPED |
| Recorded brief-defect catches / published corrections | 30 / 15; different populations, no ratio | 11 / 20 |
| Ruling stamps (instrument) | 46 RULED stamps on 46 WQ rows; 0 DONE stamps; 6 `proposals/*RULED.md` records | 72 on 72; 2 DONE; 28 records |
| Commits / author-days / logged touches | 2,429 / 11 / 470 | 2,837 / 11 / 686 |
| Zero-capital affirmative touches | 470 / 470 (1.00) | 666 / 686 (0.97) |
| PROME-only-path commits | 795 / 2,429 (0.33) | 790 / 2,837 (0.28) |

Cross-check: `git log --since='2026-12-05 00:00' --until='2026-12-11 23:59:59'` at the pinned commit counts 2,429, the same figure. By day: 12/05 416 · 12/06 10 · 12/07 185 · 12/08 523 · 12/09 489 · 12/10 502 · 12/11 304.

**What moved, read at the render.**

- Zero-capital share is 470 of 470. PROME's 12/05 decision (the writer uses `OK`) holds for a full week: no cell this week is blank or `0`. The share still measures whether the cell was filled with a counted word, not whether capital was at risk.
- Recorded brief-defect catches rose from 11 to 30 while logged touches fell from 686 to 470 (46 defects summed; 51 touches scored 0). This count is how often a touch recorded a defect in its brief; the render cannot tell more defects from more careful recording. Not read further here.
- Terminal forecast entries fell from 25 to 11. Twelve registered ledgers are NOT-SEEN (11 last week); the count covers the 34 ledgers read.
- 0 of the 46 rulings cite an in-window docket line, so column 7 (94 / 46 = 2.04) stays a ratio of two separate counts, not a linked yield.

⚠️ Column 5 still counts only exact RULED heads (APPROVED and AGREED heads are listed as done-form, by the v1.4 definition); the vocabulary decision from 11/25 is still open for the next touch of the tool (D:L290).

⚠️ The same 68 tombstone rows carry no readable date in both weeks; they are outside the 94.

REVIEW: not-required (scheduled run of an existing method; no code change). Next Friday obligation December 18.
