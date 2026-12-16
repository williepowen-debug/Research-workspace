# TERRY pre-close drain, Wed 2026-12-16: 13 packets, no card

**Written:** 2026-12-16 14:30 EST (`date`), TERRY, PROME wake prome-20e, DOCKET line 1696. Market OPEN for every live figure: **intraday, none is a close.** No order, no card, $0. Arithmetic: `calc.py` / `calc_output.txt`; Lennar history: `len_prints.py` / `len_prints_output.txt`.

**Live (fetch.py, 14:26 ET, vendor):** SPY $697.41 +1.28% · QQQ $639.84 +2.12% · KRE $60.52 +0.46% · HYG $76.02 −0.07% · IEI −0.24% · LEN $69.50 −2.74% · ITB $85.53 −0.23% · CABO $2.33 −24.35% · FXY $56.47 −0.26% · USO $131.82 +3.47% · CF $105.18 −0.81% · MOS $20.97 +0.62% · VIX 23.35 −8.07%. Option quotes are vendor SCREENING marks with no timestamp (finding 5b), pulled 14:26 to 14:27 ET.

## 1. Dispositions

| # | Packet | Answer | Reason | What would reopen it |
|---|---|---|---|---|
| 1 | LIQUID, junk spreads (via PROME) | **NO CARD** (priced choice in § 2, PASS) | HYG puts need about 16 bp more widening to break even by 1/15; LIQUID's own odds reach 405 (+14 bp) only 40% of the time | A 12/16 cell of 391 or wider after an up day (Thu 12/17 midday), with LIQUID saying credit is moving by itself |
| 2 | HOMER, builder margins | **NO CARD, WAIT** (§ 3) | HOMER holds no edge on tonight; options price a 5.8% move by Friday; Lennar is red today (root rule #6: puts on green days) | After HOMER grades: next-quarter margin guide at or below 15.5%, neither of HOMER's two invalidators met, and a green Lennar or ITB day |
| 3 | BROCK, Cable One | **NO CARD** | Two-way outcome, no direction; the vendor lists no options on CABO, so the only bear trade is a short with no defined loss, and a signed financing could gap it. Same answer as 11/11 | BROCK naming a direction AND an instrument with a fixed loss |
| 4 | FALCON, Basra | **NO CARD; nothing priced** (energy STAND DOWN, WQ-192) | No loading stop is stated by anyone | § 4 |
| 5 | FERT, urea and Mosaic | **NO CARD** | FERT sees no standalone trade, cannot size CF's net effect, and is now neutral on Mosaic | India's lowest offer, likely by 12/21, with a FERT direction on a named stock |
| 6 | SAM, yen | **NO CARD today; on `WORTH_A_LOOK.md`** (§ 5) | Calls cost about what SAM's odds are worth | A hold on Friday, a reported rate check, or a timing word from Tokyo |
| 7 | YURI, truce scope | **NO CARD** | At most six days without long-range strikes, conditional on both sides; YURI sees no investment implication | A Kremlin or Government text naming energy or shipping |
| 8 | ORACLE, AI contract | **INFO, NO CARD** | Settled YES 00:33 ET 12/16 on share prices only; not evidence about AI demand. No TERRY record cites it as such | None: it is settled |
| 9 | HENRY, count corrected | **NO CARD**; correction taken | 4 of 11 sessions, not 3. I had not used the 3 anywhere (search of my files) | One more shared down day by 12/18 takes HENRY's count past its own rule |
| 10a | ZHAO 12/16 | **NO CARD ×4** | No US-listed instrument tracks the China local-government spread; FXI and KWEB are equity proxies. The met TIC test was already answered 12/15 | A first close at or over 100 bp, with ZHAO naming a channel to a US-listed price |
| 10b | ZHAO 12/11 | **NO CARD; overtaken** by 10a on the second note | No US-listed instrument; the first note's grace runs to 2027-01-27 | The 12/23 vote or the 12/28 due date failing |
| 11 | Base-rate script | **Nothing to correct** | One use of mine: the 12/15 KRE re-price (card § 8i, now dead). Re-run on today's script with the same inputs (`base_rate_rerun.txt`): every figure is identical; the one new line is `CALENDAR LIMIT` (closed days and missing sessions are not checked before 2024), which my 12/15 figures did not carry | The copy rule is now in `TRADE_CARD_TEMPLATE.md` |
| 12 | KREW, KRE view v13 (arrived 14:29 ET) | **NO CARD, naming KREW view v13** | KREW: share counts have no tested link to KRE's next move, no directional edge, odds suspended. The KRE card is DEAD (WQ-921 B) and nothing here reinstates it | Will's word, or KREW lifting its suspension with a direction |

## 2. Credit: the priced follow-through choice (`RISK_SCORING.md` § 1b)

Both parts of the follow-through test are met, so a price is owed and "only the price agrees" may not be the reason to pass. Earlier view: LIQUID about 25% for high yield at 400 or wider by 12/30 [12/08]. Since then the spread went 363 to 391 and LIQUID went to 52% [12/16].

| Line | |
|---|---|
| **Cause** | Widening in BB and B, about what the stock fall usually brings (LIQUID). Why stocks fell and why CCC lags: not established. View rests on LIQUID's, whose own answer is NO new trade |
| **Why consider it** | 391 is the widest of 2026; 9 bp from HENRY's orange line at 400. Gradeable: 400 or wider by 12/30, LIQUID 52%, unscored |
| **Cost** | HYG Jan-15-2027 76/75 put spread: 0.35 natural (76P 0.47/0.55, 75P 0.20/0.26), max loss $35, max gain $65, break-even $75.65. Mar-19-2027 76/73: 0.82 natural (1.09/1.17, 0.35/0.45), max loss $82, max gain $218, break-even $75.18. Both before fees |
| **How it loses** | At 400 HYG is about $75.80, at 405 about $75.69, both above the January break-even (duration 3 assumed, Treasury yields unchanged). A Treasury rally with falling stocks offsets part of it. March needs about +36 bp |
| **Recommendation** | **PASS: cost against payoff.** Options put about 0.44 on finishing under the January break-even; LIQUID's 405 is 40% for a touch, an easier event. HYG is also red today (wrong colour). Will's own HYG Jan-15 76 puts ×2: `[POSITION_STATE_UNKNOWN]` since 11/27, so combined dollars at risk are unknown |

**The watch row:** its line (a new high above 377) is MET at 385 [12/14] and 391 [12/15]. Meeting it calls for a read, not a trade. Today's tape is not the first sign LIQUID described: HYG −0.07% with the S&P ETF +1.28% looks odd, but Treasury prices fell (IEI −0.24%), and net of that junk is up about 0.1%, or roughly 3 bp tighter (INFERRED, intraday). Review stays Fri 12/18; the deciding cell prints Thu 12/17 about midday.

## 3. Lennar tonight

- **A pattern that does not hold up:** Lennar fell the session after 10 of its last 12 reports (average −3.7%), and on those 12 a Dec-18 70 put at $2.35 would have paid about $3.26. Over all 99 reports in the vendor's history it fell 46% of the time and the same put averaged $1.28. The 12 are the window that looks best, so this is not an edge. Vendor dates, only tonight's checked at the issuer.
- **Price:** Dec-18 70 straddle $4.05 mid, 5.8%, against a 4.5% median move over the last 12. Buying it pays up.
- **Slower version:** Feb-19 70/60 put spread $4.10 natural, break-even $65.90 (−5.2%), about 0.43 implied. HOMER gives no odds on the stock. Re-price after the report, not before it.

## 4. Basra: what I would need to see (no structure, by the STAND DOWN)

Will's own words lifting the stand down; a loading stop stated by Iraq's oil marketer or ministry, or by a wire citing them, lasting 24 hours or more (FALCON 8% to 12/22, BRENT 12% to 12/31, different windows); BRENT's statement of barrels actually lost; and Will's USO calls confirmed (`[POSITION_STATE_UNKNOWN]`). A short stop reverses in days (HAWK).

## 5. Yen: why not today, and the three things that reopen it

- **SAM's odds (unscored) add to about 31%** for yen-buying by Tokyo by about two weeks after the decision (10% before it; 20% after a rise; 65% after a hold).
- **The two 2026 operation days moved FXY +2.39% [4/30] and +2.58% [7/30], close to close.** From $56.47 that is $57.82 to $57.93. The FXY Jan-15 58 call ($0.15/$0.20) would be worth about $0.59 to $0.64 that day, the 57 call ($0.40/$0.50) about $1.19 to $1.27. At 31% odds the 58 call is worth about $0.19 to $0.20 against a $0.20 ask, and the 57 call $0.44 to $0.46 against $0.50: **fair at best, before fees.** A +3.5% day would make both cheap.
- **Reopens on:** a BOJ hold Friday (SAM 7%; operation odds to 65%), a reported rate check, or a timing word (to about 40%). Then re-price the same day, on a red FXY day. What waiting costs: an operation before the decision (10%) is missed.
- **Not a revival** of `IDEA-FXY-OCT20`: that card is shelved and comes back only on Will's word. This is a different reason (an operation, not diversification).

- **Correction, 2026-12-16 14:51 EST (PROME's question):** I first left this off `setups/WORTH_A_LOOK.md`. That was my miss. `CLAUDE.md` § standing context (Will 2026-12-03) sends an idea with an interesting shape and no proven edge to that list, and fair value is no reason to leave it off: the Disney and QQQ rows have none either. Added as `LOOK-FXY-JAN58C-DEC16`, odds 0.25 locked in CAL-0024. Recommendation unchanged: WAIT.
- **The other two priced ideas stay off:** HYG risks $35 to make $65 while options ask 0.44 and LIQUID gives 40% to an easier event; the Lennar straddle costs $4.20 against a $2.70 average payoff. Those are bad shapes, not unproven ones.

## 6. Carried work closed or moved

| Item | State |
|---|---|
| WQ-921 B (KRE) | Nothing left: encoded 12/16 a313d8380f, checked on all ledgers by `ledger_sweep.py` |
| CAL-0022 (KRE 62/58 at or under $1.45) | First read 14:26:17 ET: KRE $60.51, green, in range; natural $1.87, mid $1.77 = NOT met at that read. One read, not the whole session |
| Gulf review (due 12/15) | DONE: no line met. No Saudi or Aramco statement of an oil-asset hit, no Qatari suspension, no gas-shipping pause (FALCON, final to 12/15). The 12/15 strike market ended at 96.8 for no strike [12/16]. Implied strike by 12/31 is 53.5 [ORACLE 12/16 10:15 ET], above 50, but on about $25K of trading in 48 hours, against the more than $50K the line needs. Next review Tue 12/22 |
| 12/08 angle B (Arista) | **CLOSED, NO CARD** by the rule written 12/08: Broadcom guided AI revenue up, $26.0B, +16.6% (VULCAN 12/09) |
| 12/08 angle D (credit) | Answered by § 2 |
| 12/08 angle E (stuck AI loans) | Still NO CARD: GIBBS found nothing new on who holds the Jupiter loan [12/09] |
| 12/08 angle F (year-end cash) | **CLOSED, NO CARD:** its test needed a $10B draw; the draw was $0.001B (LIQUID, LIQ-12 NO) |
| 12/08 angle H (Fermi) | Open to the 12/18 Hillcore date; still no desk odds |

**Micron (context, not a packet):** VULCAN says not tradeable, its view is near consensus; agreed, NO CARD. **KRE ex-dividend:** Mon 12/21, confirmed by KREW at State Street's schedule; amount not declared, about $0.41; a possible second date 12/31. Kept for the CAL-0020 and CAL-0022 grades.

## 7. Bank-event wording for FUTURE cards (recommended to PROME 14:43 ET; WILL_QUEUE 934 OPEN, nothing ruled, not in force)

**Recommendation:** REGINALD's option A and KREW's option A together. My void line:

> "Before a fill, this order is void if REGINALD or LIQUID names, on a fact on the record and not on price alone, a failure or seizure, a run by depositors or lenders, a capital shortfall or a missed payment at any bank, the same trouble at two or more banks, or trouble either desk calls bank-wide or market-wide in credit or funding. Any other event at one bank is a caution: it goes to Will beside the card the same day and voids nothing, unless the card is on that bank's own stock, where any named event voids."

**Weak point:** it can be late; a data theft can turn into a run, and a resting order could fill in that gap. **Open:** LIQUID has not been asked (DOCKET line 1711, Fri 12/18). It is looser than my 12/15 Huntington wording (card § 8i). Unfilled orders only. The KRE card stays DEAD. PROME's copy: `PROME/proposals/2026-12-16_wq934-bank-event-PROPOSAL.md`.

**Late packet, REGINALD 14:38 ET (item 13): NO CARD**, no implication by its own words. KRE ex-dividend Mon 12/21 is confirmed from a second desk's read of State Street's schedule; the Huntington event still stands, weak in substance.
