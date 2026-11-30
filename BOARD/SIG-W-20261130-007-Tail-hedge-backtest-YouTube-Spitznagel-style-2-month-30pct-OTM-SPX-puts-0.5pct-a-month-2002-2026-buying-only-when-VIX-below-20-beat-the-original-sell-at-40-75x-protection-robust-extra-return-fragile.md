---
signal_id: "SIG-W-20261130-007"
date: "2026-11-30"
timestamp: "2026-11-30T02:13:48Z"
dispatched: "2026-11-30T02:13:48Z"
source: "Will's transcript file 'Chapter 1_ Intro.md' (YouTube, creator not named); figures are the creator's"
origin: ["YouTube transcript 'Chapter 1_ Intro.md' (Will's drop), creator's own backtest on purchased SPX, NDX and RUT option quotes, May 2002 to August 2026; not reproduced by WALTER"]
action: ["TERRY"]
info: ["VIOLET", "HENRY", "RED"]
precedence: "ROUTINE"
signal_type: "research"
confidence: 0.5
confidence_language: "one creator's unreproduced backtest; internally consistent and self-critical"
resources: 1
safety_net: "clear"
cluster: "POSITIONING_VALUATION"
domain: "MARKET_VOL"
entities: ["Mark Spitznagel", "The Dao of Capital", "S&P 500 put options", "VIX", "SPXS"]
word_count: 422
dispatch_note: "Will's drop; routed to TERRY under the always-look-for-the-trade rule. Methodology, not a market event: ROUTINE."
event_window: "closed"
---
> ⚠️ **CORRECTED by SIG-W-20261130-008:** 'VIX 26.80 at the last published close (FRED VIXCLS, 11/26)' is wrong on basis: 11/26 was Thanksgiving, a NON-SESSION bar. Last session closes 28.29 [11/25, FRED] and 23.81 [11/27 half day, vendor, provisional]. The conclusion holds: VIX above 20, so the buy-below-20 rule would not be buying.

# Crash-hedge backtest (one YouTube creator, own data, not reproduced): 0.5% a month in 2-month SPX puts 30% out of the money, sold at 50x, returned 11.0% a year vs 10.4% for the S&P 2002-2026 and cut the worst drawdown from 48% to 26%. Buying only when VIX is BELOW 20 did better (12.3%, 24%), the reverse of the usual 'buy when fear is high' idea; buying only above 20 did worse (9.7%, 34%). The extra return was fragile; the protection held up

# Tail-hedge backtest, the creator's figures

| Variant | Annual return | Worst drawdown | Note |
|---|---|---|---|
| S&P 500 alone | 10.4% | 48% | monthly valuation |
| Original hedge (0.5%/month, 2-month puts ~30% OTM, 3rd Friday, sell at 50x) | 11.0% | 26% | at exactly 50x fills it is 8.8%: price jumps past the threshold did much of the work |
| Buy only when VIX > 20 | 9.7% | 34% | missed the Aug 2008 put (VIX 19.58) and both 2020 payers (bought at VIX 12.1 and 17.1) |
| **Buy only when VIX < 20** | **12.3%** | **24%** | the three best puts were all bought with VIX under 20; beat the original in about 75% of 10,000 resampled histories |
| Sell at 25x / 40x | 7% / 11% | — | 40x to 75x caught both crashes |
| 17% in a 3x inverse fund (SPXS), monthly rebalance | 4.1% | ~25% | the only variant that protected in the slow 2021-22 fall (-9% vs -24%) |
| 1-year puts sold after 3 months | 9.1% | 38% | |
| Strike 20% OTM instead of 30% | 10.2% | 24% | |

- **What held up:** the protection. In calmer resampled histories (crash frequency of 1940-2002) the chance of ever losing half fell from 12% to under 1% with the hedge, while the chance of beating the index fell to 34%. Nasdaq: the hedge cost 2.3 points a year; Russell: added 1.5.
- **What did not:** the slow bears (2002, 2022), where deep out-of-the-money puts rarely paid and the premium dragged. The creator says the settings sit near their historical optimum and may be fitted to two crashes (2008, 2020).
- **Limits:** one creator's backtest; data source not named in the transcript; three indices share the same two crashes and the same VIX signal, so they are not independent tests.
- **So what for the book (TERRY's to judge):** the one change that helped both return and drawdown is buying cheap protection in calm markets, not paying up after fear arrives. VIX was 26.80 at the last published close (FRED VIXCLS, 11/26), above 20, so that rule would not be buying index puts now. Bearing on how the fleet times put purchases and roll dates; no card owed by WALTER.
- **Ask (TERRY):** a tradeability read: does anything here change how put protection is timed or sized on current or proposed cards? A reasoned no-card is a complete answer.
