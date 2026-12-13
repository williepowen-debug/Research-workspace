# TERRY -> PROME: row 900 (KRE Jan-15 62/58 follow-through), the alternatives priced for Will

**Written:** 2026-12-12 14:38 to 14:4x EST (from `date`), TERRY, PROME prome-ce6 wake (Tier 1, inside card `IDEA-KRE-FOLLOW-DEC11`).
**Answers:** Will in PROME's chat 14:27 ET, verbatim: "The way you phrased that makes me think perhaps we should consider other options?  What ideas do you have?"
**Prices:** KRE $62.54 = the Fri 12/11 regular-session close (Yahoo via `fetch.py`, flagged stale, read 14:29 EST Sat). Options = the vendor screen read 14:30 to 14:31 EST Sat, i.e. the **Fri 12/11 after-close screen**, no quote timestamp: **screening marks, not fill prices** (durable finding 5b). Everything is re-priced on the broker chain in the session of any order (root rule #4).
**Model:** the card's § 8c method (lognormal KRE, 23 sessions to 1/15, three views: KRE moving like its last 20 sessions at 20% volatility with no drift; the same with KREW's 30%-under-$60 drift; and the options' own pricing at 37%). Script and output: `AGENTS/TERRY/research/2026-12-12_row900-alternatives/alternatives.py` and `alternatives_OUTPUT.txt`. Fill odds come from a crude simulation (daily closes, day's high taken as close +0.6%, fill at $0.10 over the model mid); they are labelled TERRY's view, not registered.
**Nothing here is placed or executed (root rule #5). The card's cap, entry zone, size, exits and registered 0.45 fill forecast are unchanged.** No sell, roll or close advice on any held line (USER.md § No expiry nagging).

---

## The short version for Will

1. **The colour rule is not what makes the card's order unlikely to fill. The $1.05 price limit is.** A $1.05 fill needs KRE at about $63.30 to $63.65, above Friday's $62.54 close, and a session that gets there is almost always green anyway.
2. **No put purchase that obeys root rule #6 catches a straight fall to $60 with no up day.** The lines Will already holds are what catch that path. At $58 they are worth about $1,574 more than Friday's marks; at exactly $60 they gain about $75, because the Dec-18 60 puts ×5 expire worthless at $60.
3. **My recommendation changes a little.** Keep the card's order exactly as it is. Add **one** second order, ×1, that buys the same spread at **$1.45 or less** on the first up day **after** KRE closes under **$61.99** (KREW's confirmation level), while KRE is $60.00 to $61.99. Worst case for both orders together is **$250**, the same as the card's ×2 choice. In the model, the chance of getting into at least one order rises from about **49% to about 75%**.
4. **The "sell the expensive prices" idea (a bear call spread above $65) is poor for this aim.** It risks $230 to make $70, it pays nothing extra if KRE keeps falling, and its broker permissions are unknown. If Will wants a bet that "KRE just stays down", the in-the-money **65/61 put spread** gives that shape as a debit, and it is the better version (alternative 5a).

---

## (a) Which part of the WAIT is the rule and which part is my judgment

| Part of the card's WAIT | Root rule #6 or TERRY's judgment | Effect on whether the order fills |
|---|---|---|
| Buy only on a **green** KRE session (KRE above its prior close at the time of the order) | **Root rule #6** ("puts on green days") | **Small.** At $1.05 the spread's model mid needs KRE at about $63.30 to $63.65 (card § 8c caveat). From a $62.54 close, a session that reaches that level is green almost by construction. |
| Net debit **$1.05 or less** | **TERRY's judgment of price.** $1.05 is the spread's fair value on KREW's own odds at KRE's realised volatility (fair $1.06 to $1.09 in the model). | **Large.** This is the reason the order more likely than not never fills. |
| KRE between **$61.00 and $64.50**; no order under $60.00 | TERRY's judgment (under $60 is REG-T-01 territory, REGINALD's to grade) | Small. |

**If root rule #6 did not bind on Monday:** I would recommend the same order with the same $1.05 limit, valid on any session whatever the colour. That adds almost nothing, for the reason in the first row. **I would not buy at Monday's market.** At Friday's screen the spread is $1.31 at the mid and $1.71 to cross both legs. Those prices are fair only if the odds of KRE closing at or under $60.95 on 1/15 are about 38% to 42% (mid) or 48% to 53% (cross), against TERRY's 33% to 35% and KREW's equivalent of about 35%. Without the rule, the one change I would weigh is buying **at the close of the day KRE breaks under $61.99**, at about the model mid ($1.51 at KRE $61.50). That is where root rule #6 actually bites (alternative 1).

**What the break test needs and does not have** (`RISK_RULES.md` § Breaking root rule #6). It needs a **measured mark of the same spread on a green KRE session**, plus a red-day broker chain showing the spread **cheaper** than that mark. Neither exists today:
- KRE has not had a green close since **on or before 11/27**: ten straight down closes, 11/30 to 12/11 (REGINALD 12/11).
- `OPTION_MARKS.tsv` holds one row, the 12/11 red-day screen.
- **The earliest the test can exist is the session after the first green day from Mon 12/14, and only if that green day's mark is recorded**, from Will's broker screen or a TERRY pull.
- ⚠️ **Even then, on a breakdown day the test will almost always fail.** A lower KRE makes the same put spread dearer. The test can only pass if put volatility collapses, which is rare on a down day. In practice the test cannot license buying into a breakdown.

---

## (b) The alternatives, priced beside the card's order

All figures are per spread (×1). "Fair" is the model's average payoff. "Cost vs fair" is what you pay above fair value (minus means you pay more than it is worth on those odds). PROME offered alternatives 1 to 4 unpriced and holds no view on them.

| # | Structure (Jan-15-2027 unless stated) | Max loss | Max gain | Break-even | TERRY's odds it fills by 12/31 | Odds it ends at or past break-even | Cost vs fair (KRE's own 20% / options' 37%) | Rule that blocks it |
|---|---|---|---|---|---|---|---|---|
| **Card** | 62/58 put spread, ≤ $1.05, green day, KRE $61 to $64.50 | $105 | $295 | $60.95 | **0.45 registered.** Current view, labelled: about 0.45 to 0.55 (model 0.49 at Friday's volatilities, 0.64 if put volatility eases 4 points on the up day) | 0.35 / 0.43 | +$0.01 to +$0.04 / +$0.46 (bought at or under fair) | none |
| **1** | Same 62/58, ≤ **$1.45**, on the first green session **after** a KRE close under $61.99, KRE $60.00 to $61.99, through 12/31 | $145 | $255 | $60.55 | about 0.46 (model). KRE closes under $61.99 by 12/31 on 0.73 of paths | 0.40 to 0.41 / 0.46 (from KRE $61.50) | −$0.03 to −$0.06 / +$0.26 at KRE $61.50 (fair $1.39 to $1.42 / $1.71); about −$0.10 to −$0.15 if the up day lifts KRE to about $61.90 | **Root rule #6, if it is bought ON the breakdown day.** That day is red, and the break test cannot be met (above). As written here (next green session) nothing blocks it. Construction rule #23: cause still unknown, so this unit is added on price alone. Construction rule #17: card ×1 + this ×1 = $250 = 1R, the same as the card's ×2 choice and no more. |
| **2** | **Bear call spread 65/68:** sell 65C, buy 68C, credit ≥ **$0.70** | $230 | $70 | $65.70 | about 0.35 to 0.50 (wide legs: 65C 1.05/1.50, 68C 0.30/0.70; mid credit $0.77, worst $0.35) | 0.80 / 0.69 | +$0.24 to +$0.26 / −$0.12 (the risk it carries is worth $0.44 to $0.46 / $0.82 against $0.70 received) | Non-Negotiable #2 met (loss defined). Root rule #6 is written for buying; by its purpose a call seller also wants an up day, when calls are richer, so it gives no way around the wait. **Account permission: UNKNOWN.** It needs credit-spread approval and holds about $230 per spread as collateral (width minus credit), and possibly a margin account at Will's broker. I do not know Will's levels. |
| **3** | **Evidence trigger, not price:** Mar-19-2027 60/55 put spread, bought on a green day after the cause is confirmed | about $440 to $450 at ×2 (about $2.20 to $2.25 each) | about $550 to $560 at ×2 | about $57.75 to $57.80 | about 0.20, subjective (the cause confirmed by 12/31: REGINALD's REG-39, credit joins by 12/31, is 10%; plus an H.8 funding leg, unscored) | 0.37 to 0.39 / 0.46 from KRE $60; higher if the cause really is credit (subjective about 0.45) | −$0.35 to −$0.42 / about $0 (at KRE $60 with put volatility +5 points: $2.19 against fair $1.77 to $1.84 / $2.22) | It is a **new card**: the current card's do-not-trade line voids it on a named bank, credit or funding event. Root rule #6 still applies. Construction rule #23 is **satisfied**, because the driver is named. Construction rule #17: this is the legitimate size-up branch, and the new card must show the asymmetry in figures. |
| **4** | **Nothing new** (held lines, table below) | already spent | at KRE $58: about +$1,574 vs Friday marks | n/a | n/a | n/a | n/a | n/a. No advice to sell, roll or close (C5 paused). |
| **5a** | **In-the-money 65/61 put spread,** ≤ **$2.05**, green day | $205 | $195 | $62.95 | about 0.6 to 0.7, subjective (an up day makes it cheaper; legs 65P 3.75/4.25, OI 83,815; 61P 1.77/2.27, OI 16,392) | 0.56 to 0.57 / 0.55 (at $63.02; a little lower at $62.95) | **+$0.18 to +$0.21 / +$0.14** (fair $2.19 to $2.26 / $2.19; Friday mid $1.98, cross $2.48) | none beyond the card's. Root rule #6 applies as to the card. |
| **5b** | **The card with a higher limit:** ≤ $1.25 instead of $1.05 (Will's term, not proposed as a card edit) | $125 | $275 | $60.75 | about 0.78 (model) | 0.36 / 0.43 | −$0.16 / −$0.02 (fair $1.09 / $1.23) | none |

**Notes on the alternatives:**
- **Alternative 1 is the case the card misses, but only half of it.** Root rule #6 still needs an up day, so it catches "KRE breaks $61.99, bounces, then falls on". It does not catch "straight down with no up day"; nothing that obeys the rule does. On the same simulated paths, KRE closes under $60 with neither order filled on **about 15%** of all paths, against about 18% with the card alone at a $1.25 limit. Both orders fill on about 20% of paths. That is the $250 case.
- **Alternative 2: "selling instead of paying" is not cheaper by itself.** A call spread and a put spread on the same strikes are the same bet; this follows from put-call parity, the fixed price link between calls and puts. At Friday's mids the put version (68/65) was the better deal: risk $195 to make $105, against $223 to make $77. The options that are expensive here are the **puts** (39% to 43% implied volatility); the calls are about 31% to 32%. **TERRY's grade: poor for Will's stated aim.** It does not follow through (it pays the same $70 at $62 as at $55). It loses exactly when the card's $65 refuter fires. Its permissions are unknown.
- **Alternative 3: the figures are Friday's.** By the time the evidence arrives KRE will likely be lower and volatility higher. Model at KRE $60 with volatility +5 points: about $2.19 a spread. Size the rules allow: up to the **$500 card default** (1R $250 ×2), so ×2 at about $2.20 to $2.25. Going above $500 is Will's per-card choice and is never pre-approved. The book already carries about $4,500 on the same bet (card header), so **effective independence stays about 1** (N_eff about 1, `RISK_SCORING.md` § 2b) even with the cause named, and the combined figure would be about $4,950. Tenor: credit transmission is slow and KRE is on the far-expiry framework, hence March. ⚠️ **Overlap:** March is the expiry of Will's Robinhood 60P ×1. Q4 bank results from mid-January are a third evidence route, after the card's window.
- **Alternative 5a is the honest form of PROME's idea 2.** An in-the-money put spread pays fully if KRE merely stays at or under $61 (2.5% below Friday). Because the lower volatility the model assumes makes "stays down" more likely, it effectively sells volatility on the same side, which is what idea 2 was reaching for. It needs no short-call collateral beyond the spread permission the card's order already needs. **Its weakness for this aim:** it does not pay more below $61, so it is a "view holds" bet, not a follow-through bet. It risks $205 to make $195.
- **Alternative 5b** is listed because the limit is the lever. It is not offered as a card edit.
- **Huntington (CYPHER 12/11, unconfirmed breach claim):** one of the card's "something else" explanations. CYPHER says it implies nothing for KRE beyond Huntington's weight. It is not a credit or funding event named by REGINALD or LIQUID, so the card's void line has not fired.

### Item 4: what Will already holds on this bet, at KRE $60 and $58
Position truth: the card header's lines. Fidelity is as captured **12/02 intraday**, and whether the Dec-18 60P ×5 were sold after TERRY's 12/03 card is not shown: `[POSITION_STATE_INCOMPLETE]`. Robinhood is as of 12/10. Friday marks are vendor after-close mids, 12/11.

| Line | Friday mark (about) | If KRE is at $60 | If KRE is at $58 | Basis |
|---|---|---|---|---|
| Fidelity Dec-18-2026 60P ×5 | $335 | $0 | $1,000 | intrinsic at its 12/18 expiry |
| Fidelity Dec-31-2026 65P ×2 | $740 | $1,000 | $1,400 | intrinsic at its 12/31 expiry |
| Robinhood Mar-19-2027 60P ×1 | $313 | about $464 | about $563 | model value on 12/31 at 37.7% implied volatility |
| Robinhood Jan-15-2027 25P ×1 | $1 | about $0 | about $0 | far out of the money |
| **KRE lines total** | **about $1,389** | **about $1,464 (+$75)** | **about $2,963 (+$1,574)** | |
| *For comparison, the card's spread ×1 at 1/15* | *$105 debit* | *$200 (+$95)* | *$400 (+$295)* | intrinsic at expiry |

Will's WAL Dec-18 65P ×4 and 70P ×2 (12/02 capture) are the same bet but move with WAL, not KRE. They are not modelled at KRE levels; the card header gives at least $3,010 of intrinsic value at WAL $61.65 (12/11). **So what:** Will already has meaningful follow-through below about $59 and almost none at exactly $60. The gap between $60 and $62 is what the card's spread, or alternative 1, adds.

---

## (c) Recommendation

**Changed, modestly: WAIT, keep the card's order exactly as written (×1, ≤ $1.05, green day), and add alternative 1 as one more ×1 order** (the same 62/58 spread, ≤ $1.45, on the first green session after a KRE close under $61.99, KRE $60.00 to $61.99, through 12/31; exits as the card: sell after a KRE close at or above $65.00; sell when the bid is ≥ $2.50; time stop Thu 1/14 15:00 ET; void on a bank, credit or funding event named by REGINALD or LIQUID). Reasons:
- It serves Will's stated aim, acting when an earlier view is being proven right. The second unit is bought only after KREW's dated confirmation level is met.
- The model's chance of being in at least one order rises from about 0.49 to about 0.75.
- The worst case is $250, the same as the card's ×2 choice, so it adds no size beyond what the card already offers.
- **Alternative 5a** is the choice if Will would rather be paid for "KRE simply stays down" than for "KRE falls further".
- Alternatives 2 and 3 are not better for this aim today. 3 is the right card **if** the cause is confirmed, and I would bring it then.

**Strongest reason against my own recommendation:** the second unit is added on more price evidence while the cause is still unknown, and construction rule #23 says price is not cause. On the likeliest bad path (fund or tax-loss selling that reverses in January), both units die together for $250, and the breakdown order pays about $0.05 to $0.15 a spread above fair value on KRE's own movement.

**If Will approves anything:** each order is a NOT-FIRED per-card exception, and an X1 choice for this card only (`PROME/STATUS.md` § Restrictions). Each needs broker re-pricing in the session.

**APPROVAL REQUIRED — Will must approve/reject before execution.**

---

## COMPLETION — TERRY — 2026-12-12
STATUS: ✅ DONE (Task 1)
CHANGED: PROME/inbox/2026-12-12_from-TERRY_row900-alternatives.md, AGENTS/TERRY/research/2026-12-12_row900-alternatives/alternatives.py + _OUTPUT.txt, AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md (§ 8d pointer addendum, no term changed)
RESULT: Priced the card's order beside 6 alternatives on Friday's after-close screens. The colour rule barely limits the fill; the $1.05 limit does. No rule-#6-compliant put buy catches a straight fall. Held KRE lines are +$75 at $60 and +$1,574 at $58. Recommendation: keep the card and add one ×1 breakdown order at ≤ $1.45 after a KRE close under $61.99 (worst case $250 total; fill odds about 0.49 → 0.75). The bear call spread is poor for this aim; the ITM 65/61 is the "stays down" option.
GAPS: All option figures are screening marks (Fri after-close, no quote timestamp). Fill odds come from a crude model. Will's account permissions for credit spreads are UNKNOWN. Fidelity lines are as of 12/02. Construction rules 14, 19, 20, 21 and 22 were read from the index only, not in full.
WILL_NEEDS: Row 900 choice: card as is · card + breakdown order · 5a · 5b · reject.
FOLLOW-UP: Whatever he approves is re-priced on the broker chain in the session (DOCKET line 1622, Mon 12/14). Record the first green session's spread mark in OPTION_MARKS.tsv so the root-rule-#6 break test can exist.


---
**Pointer added by PROME 2026-12-12 20:27 ET (`date`), at TERRY's request:** the fill odds in this memo (about 0.46 for order 2, about 0.75 for either order) are WITHDRAWN by TERRY. Corrected figures (about 0.14 and about 0.60): `PROME/inbox/processed/2026-12-12_from-TERRY_rulings-encoded-crwv-verdict-kre-corrections.md` § 3. Nothing above this line was changed.
