# TERRY: verdicts on PROME's six trade angles (WILL_QUEUE row 868), 2026-12-08

**Written:** 2026-12-08 15:56 ET (`date`). **Asked by:** `inbox/processed/2026-12-08_from-PROME_trade-angles-verdicts-asked.md` (PROME prome-92, on Will's 15:52 ET question). **No card is built** until Will picks on row 868. No sell, roll or expiry advice.

**Prices:** chain_fetch.py `--no-cache` and snapshot.py, 15:54 to 15:55 ET 12/08: intraday SCREENING marks (finding 5b), before the close. Odds for angle A are ORACLE's dated read as relayed by HENRY (12/08), not mine. "Market-implied" below = lognormal at the listed implied volatility (IV); it is a yardstick, not a forecast.

## Verdict table

| # | Angle | Verdict | Instrument and rough shape (12/08 15:55 ET) | Owner odds vs what the price already says | Needed before a card |
|---|---|---|---|---|---|
| A | No second Fed hike in January | **BUILDABLE** (the only angle with a visible edge) | Prediction-market NO on "January hike" (resolves 1/27/2027). NO costs about 44¢ (Kalshi, 1 − 0.56) to 46.5¢ (Polymarket, 1 − 0.535). About $1.15 to $1.27 back per $1 staked if no hike; the whole stake is lost on a hike. At $500: about +$575 to +$635 if right, −$500 if wrong. | HENRY HEN-66: hike 0.40 (no hike 0.60) vs crowd 0.535 to 0.56. Gross edge +13.5 to +16 points. After shrinking HENRY halfway to the crowd (n = 6 revised-data episodes, unscored, none with labor this weak): about +6 to +8 points. | (1) ORACLE's handoff (RISK_SCORING §7): exact market wording, order book, fees, whether a hike at the 12/09 meeting changes the reference level. (2) Whether Will can use either venue (Polymarket access from the US is not established here). (3) **Entry after the 12/09 14:00 ET statement, not before:** HENRY's hawkish branch (45%) pushes January odds UP first, which makes NO cheaper and lets his kill test run. The cost of waiting is a dearer NO in his pause and reserve branches (45%). Void if HENRY's kill fires (further-firming language with a 2027 dot above 4.375, then core CPI 0.4 on 12/10; January odds over 65). |
| B | The AI spending chain that has not fallen | **BUILDABLE shape, no edge yet: wait** | Puts on the AI-heaviest unmoved name. Arista (ANET $193.57, +1.24% on 12/08; IV about 60%). Mar-19 170/155 put spread costs about $460 at mid, $595 worst case, for $1,500 max. Quanta (PWR $621.61) and Equinix (EQIX $993.37) are less pure (VULCAN caveat 3). | VULCAN: 0.25 that the unmoved tiers lag the S&P by 10 points by 1/31 (a relative call, unscored, interim). The option market already prices about 36% for ANET under $165 by 3/19. VULCAN's own number is lower than the price. | VULCAN's final memo (about 16:25 ET) with a probability on an instrument, not a basket. Broadcom 12/09 after the close is the stated invalidator: an AI-revenue guide up kills it. Root rule #6: puts only on a green day. |
| C | Oracle into its 12/14 results | **NO CARD** | ORCL $97.15 (+2.48% 12/08). Dec-18 97 straddle $16.35 = ±16.8% priced to 12/18, which covers the report. | The direction is ambiguous: VULCAN gives 0.40 to Oracle cutting its spending plan, and a cut can lift the stock by easing its financing. Without direction it is a volatility bet, and ±16.8% is already priced. No desk gives a larger scenario move (same logic as the Nvidia NO CARD). | A desk scenario with direction AND a move bigger than about 17%. |
| D | Credit catches up | **NO CARD now** (a cheap shape with no edge; revisit after the 12/09 credit cell) | HYG $76.20 (IV about 6 to 7%). Jan-15 76/75 put spread about $22 mid, $28 worst, for $100 max (about 3.5 to 1). | LIQUID: about 25% for HY ≥ 400 by 12/30. The price already gives about 25% for HYG under $75 by 1/15. HY 363 → 400 is about −1.2% on HYG before rates. In HENRY's growth-scare branch (2-year yields fall first) Treasuries rally and offset about half of that (LIQUID caveat 3: HYG carries rate duration). No edge left. | The 12/08 credit cell (published 12/09): BB wider on an up day. Even then, the rate offset stays unless the widening comes with a hawkish Fed. |
| E | Banks holding stuck AI loans | **NO CARD now** | Named holders, all secondary grade: Jefferies (JEF $41.93, −8.4% over 30 days) and Santander (SAN $11.60). | Unknown: who holds the rest of the Jupiter loan, each holder's share against its equity, and whether a mark is ever disclosed. Not established (BROCK caveat 4; GIBBS reads the syndicate 12/09). | GIBBS's syndicate read showing a listed holder's share is material against its tangible equity, with a dated disclosure (Jefferies' fiscal year ends 11/30, so its report should come first in January; date not verified). |
| F | Year-end cash shortage | **NO CARD now** | AGNC $7.61 (near its range low, −11.8% over 30 days). Jan-15 8/7 put spread about $44 mid, $49 worst, for $100 max (about 1 to 1). 7P alone: $0.10/$0.13. | LIQUID: a real shortage about 20% (unscored). The price already gives about 26% for AGNC under $7 by 1/15. A 1-to-1 spread needs better than 50%. The KRE puts already carry part of this branch, indirectly (LIQUID). | 12/11 NY Fed Desk schedule shows no purchase restart, AND the 12/15–12/16 draw is ≥ $10B (LIQ-12). Then re-price. |

## Overlaps with live ideas (one line each)

| Live idea | Overlap |
|---|---|
| QQQ Jan-15 650/635 bounce-put card (row 865; NOT-FIRED, not approved; `setups/QQQ_jan15-650-635P_bounce-put_2026-12-08.md`) | A partly offsets it: on a hawkish Fed, QQQ falls (put side) while January hike odds rise (A loses); in a growth scare both win. So A is a second bet, not a duplicate. B, D and F share the card's root ("the market follows the chips"), so with it they count as one bet (N_eff = 1), not more. |
| CoreWeave card (IDEA-CRWV-AIFIN-NOV24; window to the 12/11 close) | B, C and E share its root (AI financing strain). D and F do not. Nothing in today's memos moves its legs (LIQUID: CDS 1,211 [12/04, PROVISIONAL]; CRWV $45.37 at 15:07 ET, under the $48.00 leg). |
| A vs D | Opposite on interest rates: HYG puts need the hawkish branch that A needs not to happen. |

## Today's four memos and Will's KRE puts (MGMT-KRE-PUTS-DEC03, `[POSITION_STATE_UNKNOWN]`), evidence only

| Desk | Bearing |
|---|---|
| BROCK | No support through the AI channel before year-end. No regional bank is named in the Jupiter syndicate; AI lines are under 2.4% of big business-lender funds' net assets. |
| LIQUID | No bearing this week; the funding channel is quiet. Only the shortage branch (about 20%) bears, and indirectly. |
| HENRY | Split by branch. Hawkish (45%) is on the puts' side; pause or reserve relief (45%) is against them. A hold (8%) helps only if credit widens while yields fall. |
| GIBBS | Citi-specific; no regional read-across. |
| **Net** | Today's memos add no new evidence for the puts. The first dated read is the 12/09 statement. No sell, roll or expiry advice. |

## Most important

**A**, because it is the only angle where an owner's number differs from the price by more than the noise, and because it expires with the 12/09 decision. Its gates are venue access and resolution wording (ORACLE), not construction. B, C, D, E and F: the option prices already carry the owners' odds or more. B, D and F each has a named test this week that could change that.

## Addendum 16:02 ET: Will's word, a correction, and the A card

- **Will, 12/08 15:58 ET in PROME's chat, verbatim:** "ok approved go ahead". PROME reads it as card-building for A, B and D (`inbox/processed/2026-12-08_from-PROME_will-ruling-row-868-build-A-B-D.md`). It approves no order. He said it before seeing these verdicts.
- **Correction to angle A above (my error; the figures came from HENRY's relay, not ORACLE's own row):**
  - Kalshi's January Hike 25 was 54 at ORACLE's 10:15 ET read (KB-ORC-208) and 0.55/0.56 at 15:58 ET (ORACLE handoff), not 56. NO costs 45¢ on Kalshi and 46.4¢ as a Polymarket basket (48¢ as a plain NO), not "44¢ to 46.5¢".
  - HENRY's own kill names a 2027 dot above **4.125**, not 4.375 (4.375 came from PROME's table; the owner packet governs).
  - Neither change moves the verdict.
- **A: card built.** `setups/FED_jan27-no-hike_prediction-NO_2026-12-08.md`, IDEA-FED-NOJANHIKE-DEC08, CONDITIONAL, NOT-FIRED, NOT approved; CAL-0019 0.60. New on the card: fed funds futures (ZQG27, Yahoo last trade) imply about 68% for one more 25 bp step, MORE hawkish than the venues, a third read against HENRY.
- **B and D: no card yet.** Each is revisited at its test: B after VULCAN's final memo and Broadcom (12/09 after the close); D after the 12/08 credit cell (published 12/09). Each gets a card only if the price then sits below the owner's odds; otherwise "NO CARD, and why".

## Addendum 16:06 ET: angle B after VULCAN's final memo (commit 392ab66f76; packet ee7bc639af, same text as the interim one I read)
- **Verified at the memo:** `PROME/inbox/processed/2026-12-08_from-VULCAN_forward-look-12-08.md`, line 151: VULCAN puts about **0.75** on Broadcom guiding AI revenue up on 12/09, which is VULCAN's own invalidator for B. Its other odds are unchanged: about 0.25 for the unmoved tiers lagging the S&P by 10 points by 1/31, and 0.40 for an Oracle cut. Over the last month those tiers were bought: Arista +13.2%, Cisco +24.7%, Quanta +14.8%, while Nvidia fell 30.3%. Their own reports all fall in February.
- **Verdict B: still WAIT, now leaning NO CARD.** The owner gives its own kill a 75% chance of firing tomorrow, and its odds of success (0.25) sit under what Arista's options already price (about 36% for ANET under $165 by 3/19).
  - If Broadcom guides AI revenue up: **NO CARD, closed.**
  - If Broadcom guides flat or down: re-price an Arista put spread on a green day, and ask VULCAN for odds on that instrument (not the basket) before any card.

## Addendum 19:28 ET: angles G to J (PROME 19:27 ET; Will 19:26 ET "Okay do you see other possible trades to consider?"); verdicts only, nothing built

Prices are 12/08 closing quotes, read 19:28 ET with `chain_fetch.py --no-cache` (SCREENING). "Priced" means lognormal odds at the listed implied volatility. The bar is the same as for Oracle: an owner's odds must sit clearly above the priced odds. All four share the AI-financing root with the CoreWeave card, B, C, E and the Oracle question, so together they are one bet (N_eff 1).

| # | Verdict | Why, in figures |
|---|---|---|
| G Applied Digital (APLD $12.92) | **NO CARD now; revisit when the $1.49B notes price or are pulled (about 12/11, by 12/18)** | VULCAN gives about 0.80 that the notes price (relief) and about 0.10 that they flex 150 bp or more. The Dec-18 11P is $0.33/$0.37 (implied volatility about 130%), and the market already gives about 26% for APLD under $11 by 12/18. The owner's failure odds (about 0.20) are at or under that. The $2.0B covenant floor is about 48% below the stock: not a near test. |
| H Fermi (FRMI $2.17) | **NO CARD now; revisit after the 12/18 Hillcore deadline** | The Feb-19 expiry does cover the 2/10 default date, a good fit. But no desk gives odds for either date, the 2P is $0.30/$0.45 (a 40% spread) and the 1P has no bid. The market already gives about 37% for under $1.55 by 2/19. A signed Hillcore deal is a sharp move up. Needs: DEWEY's or BROCK's odds on the 12/18 signing and the 2/10 default. |
| I Trinity Capital (TRIN $16.83) | **NO CARD** | The options are not tradeable: the last trades were 12/02 to 12/04, there is one contract of volume, the 20P has no quotes, and a third of the strip fails quality checks. The test (12/31 marks, 10-K about 2/25) is ten weeks out, and a put holder funds the large dividend. |
| J Blue Owl (OWL $9.22; OBDC $10.44) | **NO CARD** | The signal does not reach these shares. The exposed vehicles are private funds with no public marks, OBDC's named AI lines are small, and manager fees need not track borrower distress (BROCK caveat 3). OBDC's options are thin (one strike in range, two contracts traded). OWL's Feb puts trade (implied volatility about 54%), but BROCK's 25% for a Jupiter slice under 80 by 1/31 has no route into OWL's price. |

Most important: none today. G and H each has a dated test inside ten days, and each would need an owner's odds before a card.
