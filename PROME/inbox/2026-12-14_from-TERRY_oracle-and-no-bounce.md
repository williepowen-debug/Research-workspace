# TERRY -> PROME: Oracle verdict (DOCKET line 1547) and Will's no-bounce question

**Written:** 2026-12-14 17:11 EST (`date`) · TERRY terry-95f (PROME prome-95f) · Claude Code, Claude Opus 5.5 · **NO ORDER. $0. No approved card term changed. No new card.**

## 1. Oracle (line 1547): NO CARD

Eligible on the pre-print funding test (`research/2026-12-08_oracle-short/NOTE.md` § 3, fixed 12/08, commit 6030bf550c): prepayments $504M against about $5B with capex $30,825M and the $90B–$95B plan reaffirmed (VULCAN LEG 1, 8-K exhibit 99.1, primary). **It fails the other requirement: VULCAN's odds are not above what the options price.**

| To 2027-06-14 | VULCAN (unscored, before the call) | Option-implied (driftless lognormal, iv 55%–67.6%, from $98.62 / $100.04 after hours 17:06 ET) |
|---|---|---|
| Close below $98.62 on 6/14 | 0.55 | 56%–59% |
| Any close at or below $83.83 by 6/14 | 0.30 | 65%–73% as a continuous touch; 40%–46% even as a close at 6/14 alone |

A put spread would buy a fall the owner rates as less likely than the market already charges: a bad shape, so not a WORTH_A_LOOK row. Reopens only if VULCAN raises its odds on a printed fact (the 10-Q naming a reduced or cancelled commitment; Q3 prepayments under $2B; a new raise or revolver draw). The call's LEG 2 had not reached TERRY at writing. Record: note § 9, commit 895fa8039d.

## 2. Will's question: both approved cards need an UP day. If KRE and QQQ keep falling, what do they do, and is there anything to bring him?

**What the cards do on that path: nothing, by design, and they cost nothing.**

| Card | On a fall with no qualifying up day |
|---|---|
| KRE order 1 (≤ $1.05, KRE $61.00–$64.50, green) | No entry; lapses at the 12/31 close unfilled, $0 spent. That is the cost of waiting the card named (§ 4 "If missed") |
| KRE order 2 (≤ $1.45, KRE $60.00–$61.99, green) | No entry; under $60.00 there is no order at all (hard floor); lapses 12/31 |
| QQQ bounce-put (close $652.00–$664.00, green) | No entry; voids on a close under $608.45 or lapses 12/31 |

Will's exposure to the falling path is the lines he already holds as last captured (KRE puts, WAL puts, HYG 76P ×2, QQQ puts; `[POSITION_STATE_INCOMPLETE]`, Fidelity since 12/02). The cards were built to add on a bounce, not to be the protection.

**Anything to bring him for that path: NO CARD.** In TERRY's words, per the section 2 item 4 shape:

- **What the evidence implies:** buying more puts into a continued fall means paying a price at which the market already prices MORE downside than the owning desks expect:

| Path (owner odds, unscored or registered) | Owner | Option-implied (TERRY, lognormal; daily-close touch adjusted) |
|---|---|---|
| KRE closes under $60.00 by 12/31 | KREW v11: 45% | about 58% (iv 28–32%, from $61.55); 35–37% as a 12/31 close alone |
| QQQ touches $608.45 by 2/25 (line D) | QUBE: 55% registered | about 72% (^VXN 31.72, from $631.80) |
| QQQ closes at or under $620 on 2/19 (line E) | QUBE: 28% (not registered) | about 47% |

  A put bought there is a bet against both owners' own numbers: the bad shape, not the unproven edge. KREW's breadth study adds that the fall is broad (167 of 167 holdings down since 11/27, median −11.93%), sector-wide selling with no credit, funding or estimate leg named (REGINALD 12/14), and KREW reads no edge beyond the base rate.
- **The day-colour question:** entering on a red day is a break of root rule #6. The break test (`RISK_RULES.md` § Breaking root rule #6, Will 7/27) admits it ONLY on a direct measurement that the structure is cheaper than on the last clean-colour day. Today's vendor screen does show lower implied vol on the KRE legs (27.8% / 32.1% after the close against 39.6% / 43.5% on 12/11), but that is an after-close screen, unconfirmed at a broker, and the owners' odds still sit under the market's. So no break is proposed.
- **Horizon:** to 12/31 (KRE cards, QQQ card); QQQ lines D and E to February.
- **What would invalidate this NO CARD:** an owner's odds rising above the option-implied figure on a printed fact (REGINALD or LIQUID naming a bank, credit or funding event; KREW's odds above about 60%; QUBE's re-cut above the implied touch); or a broker chain on a red day showing the spread materially cheaper than the last green-day mark (then TERRY brings a NOT-FIRED red-day variant with the figures, Will's approval under root rule #5).
- **What stays unknown:** why banks are falling and who is selling (KRE shares outstanding −9.9% to 50.55M, a second redemption leg, KREW); the history is too thin to lean on: after KRE's 4 earlier runs of 8+ down closes (Yahoo), the next session closed up 4 of 4, and 20 sessions later it was lower 4 of 4; two more runs on State Street NAV rose +19.49% and +11.37% (KREW: TOO FEW TO SAY). The next-day record is why an up-day entry has usually been available right after such a run; it is not a forecast.

## 3. Line 1655 (tomorrow): which close is "the prior close"

The 12/14 KRE close is on record as $61.53 (Yahoo daily bar at 16:03 and 16:13 ET; REGINALD), $61.55 (the same feed revised, KREW 16:31 ET and `fetch.py` 17:11 ET) and $61.52 (Nasdaq 4:00 PM display). TERRY will grade Tuesday's "above the prior close" against the HIGHEST, $61.55: a price from $61.52 to $61.55 is not called green. That is the narrower reading, never wider, and it changes no term. The broker's own prior-close field governs at the order.

## For Will

If banks and tech keep falling with no up day, both approved cards simply never fill and cost nothing; your existing puts are what pays on that path. I would not add more puts on a down day: the options already price a bigger fall than the desks that cover KRE and QQQ expect. Oracle is no card: its report missed one of my funding tests, but the desk covering it isn't more bearish than the options already are.

```
STATUS: DONE — line 1547 Oracle NO CARD; no-bounce question answered NO CARD; resident, closeout ask pending
CHANGED: this packet; Oracle note § 9 (895fa8039d); KREW study packet read (left in place: KREW has not committed it)
RESULT: Oracle eligible but owner odds <= implied -> NO CARD; no-bounce path: cards lapse at $0, NO CARD (owner odds under implied)
GAPS: Oracle call LEG 2 not seen; implied odds are lognormal approximations; red-day vol drop unconfirmed at a broker
WILL_NEEDS: WQ-908 ruling before Tue 12/15 open (TERRY recommends B); nothing new
FOLLOW-UP: D:L1655 Tue: order 2 read in session if kept; close grades vs $61.55; Oracle reopens only on VULCAN odds rising
```
