# Funding stress and KRE: what happened in late 2025, and does stress lead KRE lower?

**Written:** 2026-12-03 19:15 ET (`date`), PROME prome-58 (context c2692a8f), on Will's 19:13 ET word. Rules committed before the pull: `RULES.md` (974512f5f5, 19:13:58 ET). Script `run.py`, full output `RESULT.txt`. A reader's descriptive check; KREW owns KRE's record (its Q24, df50f3b63f, asks the same question with LIQUID's alarm) and LIQUID owns funding.

## 1. Will's recollection checks out as a COINCIDENCE in time (measured)
FRED SOFR minus IORB (bp), the standing repo facility's Treasury operations (FRED RPONTSYD, $B; the widely quoted $50.35B for 10/31/2025 includes mortgage collateral, which this series omits) and KRE (Yahoo adjusted close):

| Date | SOFR over IORB | Facility, Treasuries | KRE that day |
|---|---:|---:|---|
| 2025-10-15 | +14 bp | $4.75B | −2.3%, the day before the Zions and Western Alliance fall |
| 2025-10-16 | +15 bp | $1.75B | **−6.2%** (Zions, Western Alliance) |
| 2025-10-27 to 10-30 | +12 to +16 bp | up to $5.0B | flat to −1.8% |
| 2025-10-31 | **+32 bp** | **$29.4B** | flat |
| 2025-11-03 | +23 bp | $7.75B | flat |
| 2025-11-13 | +10 bp | $2.25B | −1.2% |
| 2025-11-17 | +10 bp | $4.76B | **−3.8%** (broad sell-off: Dow −557, Russell 2000 −1.96%, Blue Owl −6%; S, search summaries) |
| 2025-11-28 and 12-01 | +22 bp | $11.25B, $13.5B | −0.28%, then +1.10% |
| 2025-12-04 | +2 bp | 0 | new high for the stretch |

Funding ran tight from mid-October to early December 2025, and both of KRE's sharp falls in that stretch landed on days when it was tight. No source found says funding CAUSED either fall: the 10/16 cause on the record is two loan frauds, and 11/17 was a broad risk-off day with private credit in the news. Coverage of the funding squeeze (Wolf Street 11/04/2025, read by a fetch helper) blames month-end plus the government shutdown swelling the Treasury's cash balance (about $1 trillion on 10/30/2025), and says the facility's users are big banks and dealers, not regionals.

## 2. Does funding stress LEAD KRE lower? TOO FEW TO SAY, and what there is leans the other way
Sample 2021-07-29 to 2026-12-03 (1,344 sessions). Entry at the close of the day after the signal (when the figure is public).

| Signal | Episodes | KRE minus SPY, 5 sessions BEFORE | KRE minus SPY, next 5 | next 20 | KRE alone, next 20 |
|---|---:|---|---|---|---|
| SOFR at least 10 bp over IORB | 5 (4 with outcomes) | −2.30 mean, negative 5 of 5 | +0.94 mean, positive 4 of 4 | +3.47 mean, positive 3 of 4 | +4.83 mean, positive 4 of 4 |
| Facility at least $5B | 6 (5 with outcomes) | −0.64 mean, negative 5 of 6 | +0.63 mean | −2.35 mean, negative 3 of 5 | −1.76 mean |
| Every session (baseline) | 1,324 | 0.00 | −0.07 | −0.28 | +0.69 |

Bar set in advance: at least 8 episodes and |t| at least 3. **Neither signal has 8 episodes: TOO FEW.** Read descriptively: stress has arrived WITH or AFTER bank weakness (KRE lagged in the five sessions before every spread episode), and after the spread signal KRE more often recovered than fell. KREW's Q24 (same FRED source, a different measure and a longer period: agreement, not an independent validation) on LIQUID's stricter alarm (30 bp, two consecutive non-calendar days): 6 fires since 2018, KRE fell a further 3% within 19 sessions in 4, against a 56% base rate (p 0.47): also TOO FEW.

## 3. The one case that looks different
2026-02-17: $18.5B of facility use on a day NOT near a month-end, spread only +6 bp. KRE then fell 12.3% over the 20 sessions from the 2/18 close (this check's entry rule: the day the figure is public), or 11.3% counted from the 2/17 close itself (KRE's 2/23 and 2/27 falls of 4.4% and 5.1% are inside it). KREW's Q24 holds the same case on its own measure: 2/18/2026, SOFR's 99th percentile 20 bp over IORB, then KRE −11.1% over 19 sessions. One case. PROME has not established what happened in February 2026; LIQUID's record should say. If non-calendar facility use is the informative form, late November 2026 does not show it: $22.75B on 11/27 and $8.2B on 11/30 were month-end, and LIQUID read 12/01 to 12/03 ($22.35B, $2.5B, $0.003B) as month-end plumbing draining away.

## Limits
Thresholds were fixed before the pull but not blind: PROME had already read the size of the October 2025 spike. Five and six episodes. FRED latest-revised; Yahoo adjusted closes (they differ from the unadjusted closes on the levels page); the facility series omits mortgage collateral; the 10-session rule merges mid-October to mid-November 2025 into one episode. The 11/17/2025 cause is from search summaries; MarketScreener's page returned no text and Seeking Alpha refused (403, not retried).

## Corrections, 2026-12-03 19:20 ET (`date`), from KREW's check of this note (OBS-KRW-065, ab15c2b3bd), each confirmed by PROME at the price data
1. The table said KRE was up on 2025-11-28 and 12-01: it was −0.28% and +1.10%. Fixed above.
2. The February 2026 fall is 12.3% from the 2/18 close (the rule's entry) and 11.3% from the 2/17 close; PROME's chat line gave 12% beside the 2/17 date without the basis. Both are now stated.
3. PROME told Will that KREW reached the same answer independently. Same data source, so it is agreement between two measures, not independent validation. Reworded above.

## Addendum, 2026-12-03 19:30 ET (`date`): right now is tighter than this note said (KREW OBS-KRW-066, f4fdc49c32; each figure confirmed by PROME at FRED)

| Date (2026) | SOFR over IORB | SOFR 99th percentile over IORB | Facility, Treasuries | Facility, mortgage | Facility, total |
|---|---:|---:|---:|---:|---:|
| 11/25 | +5 bp | +13 bp | 0 | 0 | 0 |
| 11/27 | +8 | +18 | $22.75B | $0.40B | $23.15B |
| 11/30 (month-end) | +13 | +20 | $8.22B | $33.45B | **$41.67B** |
| 12/01 | +12 | +19 | $22.35B | $11.65B | **$34.01B** |
| 12/02 (an ordinary day) | +9 | **+17** | $2.50B | $0.10B | $2.60B |
| 12/03 | not yet posted | not yet posted | $0.003B | $1.005B | $1.01B |

- This note's § 3 called late November 2026 the harmless form on the Treasury-only facility series. The total, with mortgage collateral, was $41.7B on 11/30 and $34.0B on 12/01: by KREW's count the third and fourth largest days since 2021. The facility use did drain by 12/02.
- What did NOT fully drain is the rate: on 12/02, an ordinary day, the 99th percentile of repo trades was still 17 bp over the Fed's floor (KREW: 96th percentile of days since 2022). The median rate was +9.
- Still under LIQUID's alarm (+30 bp on two consecutive non-calendar days). KREW's milder tier (+15) fires if the 12/03 figure, posted the morning of 12/04, is +15 or more; that tier has shown no edge historically.
- § 2's facility signal was run on the Treasury-only series; on totals the episode list would differ. Not re-run tonight: the verdict there is TOO FEW either way, and the measure is LIQUID's to choose.
