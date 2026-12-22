# Cheap-tail alert: does it predict, and would buying have paid? (2026-12-22)

**Answer: no evidence of either.** After the alert VIX jumps about as often as on other calm days, and the modelled trade loses on average. The design was fixed in `test.py` before the first run. Cboe closes 2006-03-06 to 2026-12-21; 35 episodes (12 before 2018, 23 since). Unit: the first day of an episode.

| VIX closing peak within 60 sessions | After the alert | B: VIX within 10%, same era | C: VIX and VVIX low, SKEW under 140 |
|---|---:|---:|---:|
| 15%+ higher | 91% | 92% | 90% |
| 30%+ higher | 80% | 78% | 72% |
| 50%+ higher | 60% | 55% (p 0.35) | 51% (p 0.19) |
| 50%+ higher, since 2018 | 57% | 57% (p 0.62) | 50% (p 0.34) |

| Buying the next session, contract nearest 45 days (30 episodes, 2013 on) | After the alert | B | C |
|---|---:|---:|---:|
| VIX future held to its last settle (real settlements) | -5.0%, won 30% | -0.1% | -9.5% |
| Call spread 15% to 50% over the future, sold at 2x cost (MODELLED) | -44% of premium, won 23% | -37% | -41% |
| The same, since 2018 (20) | -62%, won 15% | -31% | -41% |

**Why both can be true (VIX often rises, the trade loses):** the future already stands above VIX, and most jumps came after a 45-day contract had expired or were too small to reach the strikes.

**What went the other way**
- Before 2018 the alert looked useful: 50%+ within 21 sessions 42% v 15% to 18% (p 0.02 to 0.05), on 12 episodes. Since 2018 it is 13% v 21% to 22%. This agrees with KB-VIO-211.
- **Longer contract (75 to 120 days), added after seeing the first results, so exploratory (`longer.py`):** the call spread still lost (-23% to -41% of premium) but less than on C days (p 0.04 to 0.05), and no better than B days (p 0.41 to 0.50). One call variant averaged +9%, no better than either group (p 0.32 and 0.57). A lead to test on new cases, not a finding.

**Limits**
- Option prices are modelled (Black-76 at that day's VVIX, 10% cost). Real quotes differ; read the gap between columns, not the level. Vol 15% lower or higher moves the average to -10% or -54%; the gap stays unremarkable.
- Five episodes have no contract in the 30-to-60-day window. Two of them (April and May 2024) are missing because our settlement history lacks the June 2024 contract.
- The event leg cannot be rebuilt, so this tests the three market legs.
- Small samples and overlapping 60-session windows: no evidence of an edge, not proof of none. Rates-volatility and S&P put vehicles were not tested.
