# Does the coiled spring predict anything? Retest of the L1 table (December 22, 2026)

**Answer: no measurable edge.** VIX rises 15% or more within 60 sessions after 88% of fires, and after 85% to 91% of comparable periods with no fire.
The thesis table (92% to 94%, KB-VIO-079) was arithmetically sound but had no comparison beside it.

**Why the raw number is so high.** From a low VIX, a 15% rise at some point in 60 sessions is ordinary. And the table counts an episode as a hit if any one of its fire days works, which lifts any rate. The comparison periods get the same advantage.

**Method.** Fixed in the `retest.py` docstring before the first run. Cboe History, 2007-01-03 to 2026-12-21, 5,017 joint sessions. Each episode's pattern of fire days is moved to other dates, 4,000 times, and scored the same way.
A = any date. B = VIX within 10% and the same post-spike status. C = B, and VIX and VVIX had fallen as much but SKEW had not risen: this isolates what SKEW adds.

| Tier (episodes) | 15%+: fires v A / B / C | 30%+ | 50%+ |
|---|---|---|---|
| STRICT (19) | 89% v 84 / 89 / 90 | 74% v 66 / 70 / 63 | 53% v 43 / 47 / 44 |
| DIET (24) | 92% v 81 / 92 / 91 | 71% v 61 / 78 / 77 | 50% v 39 / 53 / 54 |
| Any fire (32) | 88% v 85 / 91 / 90 | 66% v 66 / 74 / 72 | 47% v 43 / 51 / 50 |
| Any, slow build (24) | 88% v 83 / 94 / 93 | 67% v 64 / 81 / 79 | 50% v 41 / 57 / 57 |
| Any, after a spike (8) | 88% v 87 / 82 / 81 | 62% v 69 / 55 / 52 | 38% v 45 / 33 / 30 |

Smallest one-sided p in any cell: 0.12. Full output: `out.txt`.

**Limits.** Samples are small: this is no evidence of an edge, not proof of none. STRICT at 30%+ and 50%+ sits 4 to 11 points over its comparisons, which 19 episodes cannot separate from luck.
Episode counts differ from the old table (16 and 25) because this uses Cboe's files, not Yahoo's, and adds 2026. Peaks are closes, not tradeable option returns.

**Consequence.** Thesis v4.2 withdraws the "REAL-MONEY" label and the 2% size line that rested on this rate. No position depended on it as far as this desk's records show.
