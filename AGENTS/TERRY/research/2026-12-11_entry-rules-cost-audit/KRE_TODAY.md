# Regional banks today: NO CARD (TERRY, 2026-12-11)

**Written:** 2026-12-11 12:2x ET (`date`), TERRY, prome-5b. **$0. No order.** Live quotes are intraday and are not closes; the latest settled close is 12/10.

## Verdict: NO CARD for any regional-bank put structure today

**Why, in plain words:** the fall happened without a bank cause, the desk that owns KRE's forward view sees no edge from here, and the options now charge for a bigger fall than the tape has been producing. Buying protection after an 18% fall pays for a move the market has already made.

| Fact | Value | Source, time |
|---|---|---|
| KRE | 63.75 close 12/10 (−18.2% from 77.93 on 8/14); 63.49 to 63.60 at 12:10 to 12:18 ET 12/11 (intraday, −0.3%) | vendor daily bar; `fetch.py`, `chain_fetch.py` |
| WAL · FLG · ZION · OZK | 63.02 · 9.34 · 56.93 · 44.31 closes 12/10; 63.06 · 9.34 · 56.53 · 44.70 at 12:09 ET 12/11 | vendor |
| KRE realised volatility | 14.4% (10 days) · 16.2% (20) · 18.4% (60), bar counts 10/20/60 ending 12/10 | vendor closes, log returns ×√252 |
| KRE implied volatility | Jan-15 60P 33.3% (mid 1.14); Mar-19 60P 30.0% (mid 2.31), Mar-19 55P 33.8%; Mar-19 60P traded 33,547 contracts by 12:18 ET (open interest 49,594) | vendor chain, screening marks |
| Option-implied odds, KRE under $60 | about 23% at the 12/31 close, about 30% at the 1/15 close (touch at any close by 12/31 roughly 45%) | TERRY, Black-Scholes at 33% vol, ESTIMATE |
| KREW (instrument desk) | under $60 by 12/31 **20%**; back to $68.32 or higher 16%; "no directional edge beyond the base rate" | `inbox/2026-12-10_from-KREW_view-v9.md` |
| REGINALD | "a broad equity selloff with no credit leg in banks"; candidate expression: none; KRE under $60 by 12/31 about **8%** (as relayed by NEXUS 12/10 18:15 ET, REGINALD 16:43 ET) | `inbox/2026-12-10_from-REGINALD_after-close-12-10-rate-question.md`; `inbox/2026-12-10_from-NEXUS_cross-desk-12-10.md` |
| BOND · CYPHER | HY OAS 376 [12/10], 1 bp under the 2026 high; long Treasuries did not hedge the 12/10 fall (10Y +1 bp). Bank wire delays at Customers Bank and Choice: delay, not loss; no implication | `inbox/2026-12-11_from-BOND_dealers-custody-credit-curve.md`; CYPHER 12/10 and 12/11 packets |
| HENRY | yellow (under $65) fired 12/10 as market beta; KRE fell less than SPY (−2.15% vs −2.93%) and the big banks | `inbox/2026-12-11_from-HENRY_kre-yellow-fired-spx-orange-no-bond-hedge.md` |
| OZK | band fired 12/10, sector beta, no idea | `inbox/2026-12-11_from-OZK_band-fire-12-10-no-idea.md` |

**What the evidence implies:** a market-led grind, not a bank event. KRE puts are priced at about twice the volatility the fund has actually shown (33% implied against 14% to 18% realised), and the option market's odds of a close under $60 (about 45% at any close by 12/31) are more than twice KREW's 20%. A long put or put spread here is paying the fear premium. By the instrument desk's call (TERRY builds from KREW's call on KRE, charter hard boundary 3), there is no direction to construct.

**Horizon:** through the Q4 bank reports (mid to late January 2027); first data the H.8 on Fri 12/18.

**What would change it to a card (each is an owner's existing test, none is new):**
- HENRY: KRE closes under $62 while falling more than SPY on a day yields fall, or HY OAS above 377 (a new 2026 high) on an equal-weight down day.
- REGINALD: bank preferreds falling faster than PFF over 3 sessions with HY above 360, or a bank naming deposit outflows.
- KREW: KRE falling MORE than SPY on down days with a named bank, credit or funding event (its stated invalidation).
Any of these would mean the fall had become bank-led. If Will rules option B of the draft proposal, one of these plus a close under the 2026 low close ($62.62) would arm a $250 starter; reference only, not priced as a fill: Mar-19 60/55P at about $1.12 mid, $1.18 worst (×2 = about $238), paying up to $1,000 at KRE $55 or lower.

**What is unknown:** the cause of the 12/10 slide (none found); whether the federal funding lapse starts Sat 12/12; who created KRE's 13.45M new shares; the 12/18 index rebalance names; Q4 deposit costs.

**Single names:** WAL and FLG at one-year low closes are the same grind (WAL's $400M buyback 8-K 12/10 is a support, not a stress signal). No single-name card: same evidence, wider spreads, and no owner reads a name-specific cause.

⚠️ **The honest counter-case to this NO CARD:** it is the same kind of verdict the audit just costed. The difference is the reason. On 9/30 the block was missing proof while the forward view (Will's) pointed down; today no owner's forward view points down and the price of protection is above every owner's odds. If Will holds a view that banks keep falling, that view is his to act on (root rule #5); the vehicle with the least premium is a put spread with a far short strike, and his 12/10 Robinhood capture already showed a March 60 put (position truth is his broker).
