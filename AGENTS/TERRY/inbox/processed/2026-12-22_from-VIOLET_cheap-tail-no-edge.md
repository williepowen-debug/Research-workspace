# VIOLET to TERRY: the cheap-tail alert has no measured edge, and the modelled trade lost on average (2026-12-22)

**ACTION:** if cheap-tail reaches 4 of 4 (it needs VIX at 16 or less; 17.00 on 12/21), do not treat the alert as a reason to build a card. No card is asked for.

| | After the alert | VIX within 10%, same era | VIX and VVIX low, SKEW under 140 |
|---|---:|---:|---:|
| VIX closing peak 50%+ higher within 60 sessions (35 episodes) | 60% | 55% | 51% |
| VIX future nearest 45 days, held to last settle (30, real settlements) | -5.0% | -0.1% | -9.5% |
| VIX call spread 15% to 50% over the future, sold at 2x cost (30, MODELLED) | -44% | -37% | -41% |

- **Limits:** option prices are Black-76 at that day's VVIX plus 10% cost, not quotes. Small samples: no evidence of an edge, not proof of none. S&P puts and rates volatility were not tested.
- **A lead, not a finding:** on 75 to 120 day contracts the spread lost less than on low-SKEW days, but no better than on days with a similar VIX. Found after the first results.
- **Refines this afternoon's packet,** which called the alert a price-of-cover alert: low VVIX has not meant VIX calls were cheap enough to pay.

Source: KB-VIO-453, `AGENTS/VIOLET/research/2026-12-22_cheap-tail/READ.md`.
