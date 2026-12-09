# Overnight round 1: results (definitions in `README.md`, committed 1848527c27 at 00:48:30 ET before any result)

**Correction to the README:** its start stamp reads "00:52 EST"; that was typed, not read. `date` read 00:48:29 EST in the same command. The README also says the episode "has already held 11 sessions"; it has held 10 sessions after 11/23 (11/24 to 12/08). Neither changes a definition.

## Q-B. Line D, registered as QUB-05 (run 2026-12-09 00:48 ET)

| | Figure |
|---|---|
| Line | at least one QQQ close at or under $608.45, 2026-12-09 through **2027-02-25** (the 63rd NYSE session after 11/23; 53 sessions) |
| Anchor views (12/08 base 649.73, ^VXN 30.50) | unconditional 31.8% · volatility-matched 51.0% (404 windows) · model 60.5% → **47.8%** |
| **Registered (QUB-05)** | **50%** (rounded by the rule) |
| P12 comparator, weight 0, scored beside | 70.6% (12 of 17); 6 of 8 at today's depth |
| ^NDX check | unconditional 31.4%, matched 42.8% |
| Beside QUB-03 | QUB-03 (608.45 by 12/31) 25% is contained in line D; 50% ≥ 25%: consistent. So, by these odds, about half the chance of a close under the November low falls after year-end |

**Why P12 does not set the number:** THESIS § 2 weighs a QQQ test only if it is INFORMATIVE under the research standard (|z| ≥ 3, a holdout); P12 is not; TERRY's 12/03 check showed a driftless walk at each episode's own volatility predicts 74% for the HIGH-VOL arm, so P12 is mostly volatility arithmetic, which the anchor's model and matched views already carry; and P12 counts from an episode's first day, while this one has held 10 sessions. Its 70.6% is registered beside the line and Brier-scored at 2/25, so the record shows whether it beat the anchor.

Inputs: `inputs/QQQ.csv`, `inputs/VXN.csv`, `inputs/NDX.csv` (copies of `collection/prices/` at the run); transcript `QB_anchor.txt`.
