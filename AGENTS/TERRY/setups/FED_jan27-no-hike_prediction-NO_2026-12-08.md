# TRADE CARD — Fed January 2027 decision — buy NO on "25 bp hike at the January 26–27 meeting" (prediction market)

**Date:** 2026-12-08 (written 16:01 EST, `date`)
**Setup ID:** IDEA-FED-NOJANHIKE-DEC08
**State:** SHELVED 2026-12-24: never approved, no order. The paper grade after the 1/27 Fed statement (DOCKET 1590) still happens. Will 2026-12-24 16:38 ET, TERRY window, verbatim "You may close the cards but I do not want to lose them for research/self reflection purposes.". *Prior state, history:* **CONDITIONAL, in REWORK (WQ-870 RULED REWORK, Will 2026-12-09 11:09 ET, verbatim "870: Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy."; verified at WILL_QUEUE row 870). NOT approved, no order.** **VOID by its own cancel line on every reading** (ORACLE 10:15 ET 12/10: Kalshi 72, Polymarket 72.5, both above 65; core CPI 0.2 did not fire HENRY's kill; part 2 delivered 12/10, §8d). First void 12/09 14:02 ET on the fail-safe reading of its odds line (Kalshi 69) (§8c). Venue: none confirmed; Will's Robinhood event-contract access unchecked (row 869 as corrected by PROME 11:25 ET). The contract is NO on exactly +25 bp: it wins on a hold, a cut or a +50 move, so "no hike" in the file name is inaccurate. Rework part 1: `research/2026-12-09_fed-card-rework/NOTE.md`; part 2 after the 12/10 CPI. Earlier state: NOT-FIRED, NOT approved, CONDITIONAL on three inputs not yet in (§0). Built on Will's word "ok approved go ahead", 12/08 15:58 ET in PROME's chat, which PROME reads as card-building for angles A, B and D of WILL_QUEUE row 868 (`inbox/processed/2026-12-08_from-PROME_will-ruling-row-868-build-A-B-D.md`). That word asks for the card; it approves no order, venue, size or entry.
**Thesis owner:** HENRY (HEN-66, registered 12/08: a January hike 0.40). The odds are ORACLE's.
**Thesis reference:** `inbox/processed/2026-12-08_from-HENRY_fed-hiking-into-weakness-forward-look.md`; memo `PROME/inbox/2026-12-08_from-HENRY_forward-look-12-08.md` § 3; `AGENTS/HENRY/workbook/PREDICTIONS.tsv` HEN-66; KB ML-HEN-305/306.
**Terry verdict:** SHELVED. *Prior verdict, history:* CONDITIONAL. The only angle of the six where the owner's number sits clear of the price. The edge rests on one desk's unscored history (n = 6).
**Confidence in trade structure:** Medium (the structure is simple; the venue and settlement wording are not yet confirmed)
**Data freshness:** market prices are ORACLE's dated read KB-ORC-208, 12/08 15:15Z (10:15 ET): Polymarket "+25 after January" 53.5 (hold 43.5); Kalshi `KXFEDDECISION-27JAN` H25 54; fed funds futures ZQG27 95.685 ⇒ +17.1 bp after December (Yahoo last trade, not a settlement). Books, depth, rules and fees: ORACLE handoff `inbox/processed/2026-12-08_from-ORACLE_jan27-fed-decision-markets-handoff.md` (books 12/08 15:58 ET; raw `AGENTS/ORACLE/domain/sources/2026-12-08_jan27-fed-decision-books-and-rules.txt`): Kalshi H25 0.55/0.56, NO 0.45 at the touch; Polymarket Hike 25 0.52/0.53. No position in this market is known; `[POSITION_STATE_UNKNOWN]` for the book generally (last reconcile 12/02).

## 0. Missing inputs / hard caveats
- [x] Live price checked: ORACLE's 10:15 ET read only. Re-read at entry.
- [x] **ORACLE handoff (RISK_SCORING §7), in 16:01 ET:** both venues measure only the change AT the January meeting (Polymarket: the upper bound vs its level just before the meeting; Kalshi: the action "taken at" the meeting), so a 12/09 hike is in the base. Kalshi trading closes 1/27 13:59 ET, before the statement. No statement or a cancelled meeting resolves "no change" on both (NO on Hike 25 wins). Kalshi's C26 rules text is missing a ">" (display defect; title governs). ⚠️ Kalshi's fee formula is NOT verified (its fee-schedule PDF refused, HTTP 429): cost it from the schedule before sizing. Polymarket fee: 0.01 × C × p × (1 − p), taker only.
- [ ] **Will names a venue he can use** (WILL_QUEUE row 869). Whether Polymarket is usable from the US is not established here.
- [ ] Existing position truth: `[POSITION_STATE_UNKNOWN]`.
- [x] Catalyst dates: FOMC statement Wed 12/09 14:00 ET; November CPI Thu 12/10 08:30 ET; January FOMC statement Wed 1/27/2027 14:00 ET; a funding lapse from 12/12 could delay the 1/08 payrolls (HENRY unknown 4).
- [x] Thesis owner current: HENRY 12/08 15:40 ET.

## 0b. Construction habits
- [x] Checkable entry conditions only: the statement text, the dot plot, the CPI print and the venue price are all public and timestamped.
- [x] The window reaches the time stop: entry 12/10 08:30 ET to 1/26/2027 16:00 ET; the approval, if given, stays open that long.
- [ ] Cap from a priced book: **not possible yet** (no book read). The 48¢ cap is set from the owner's shrunk probability (§6), not from the book; re-check at order time.
- [x] Tight exit: none; the position is held to resolution (no sell plan, per USER.md).

## 1. One-line setup
Buy NO on "the Fed raises 25 bp at the January 26–27 meeting" at 48¢ or less, after the 12/09 statement and the 12/10 CPI have not killed HENRY's case: about $1.08 back per $1 staked if there is no 25 bp hike, the stake lost if there is.

## 2. Preconditions
- **Thesis precondition:** HENRY's case holds: no hike since 1982 with the latest payroll print negative (one 1983 fine-tuning step; revised data; six thin comparisons); November payrolls −6K (BLS 12/04).
- **Tape precondition:** NO on the January +25 leg at **≤ 48¢** on the named venue at the time of the order.
- **Catalyst precondition:** both the 12/09 statement and the 12/10 CPI have printed.
- **Do NOT trade if:** HENRY's kill has fired: the 12/09 statement keeps "further firming" language with a 2027 median dot above 4.125 (his hawkish branch A), AND core CPI on 12/10 is 0.4% or more month on month; or the January hike odds read above 65 on ORACLE's dated read. Also not if ORACLE's handoff shows the market measures "hike" against a level other than the rate after 12/09.

## 3. Chart / tape read
| Item | Read |
|---|---|
| Current price | January +25: Polymarket 53.5, Kalshi 54 (ORACLE KB-ORC-208, 12/08 10:15 ET). NO ≈ 46 to 46.5¢ before spread. |
| December (for context) | +25 priced 97 to 97.75 (same read): a 12/09 hike is near certain, so the January leg is the live question. |
| Futures cross-check | ZQG27 (February, wholly after the 1/27 meeting) ⇒ +17.1 bp expected after December: about 68% of a 25 bp step (17.1 / 25) if no cut is priced. That is MORE hawkish than the venues' 54 (expected size, not odds; Yahoo last trade, not a settlement; the funds rate can sit off the middle of the range). A third read on the other side of HENRY. |
| Branches into entry (HENRY) | A hawkish hike 45% (January odds up first; NO cheaper); B pause signal 33%; C reserves relief 12%; hold 8% (B, C and hold push NO dearer). |
| Liquidity (ORACLE, 12/08 15:58 ET) | Kalshi NO on Hike 25: 6,075 contracts at 0.45, 7,621 at 0.46, 6,354 at 0.47: a $500 ticket fills at the touch. Polymarket NO on Hike 25: 1,788 at 0.48. A $10K ticket walks 2 to 3¢ on either venue. |
| Spread | Kalshi Hike 25 0.55/0.56 (1¢); Polymarket 0.52/0.53 (1¢). Kalshi's mid is 3 points above Polymarket's, so NO is cheaper on Kalshi. |

## 4. Entry
- **Trigger:** from 12/10 08:30 ET, after the CPI print, with HENRY's kill not fired.
- **Preferred entry zone:** NO at 48¢ or less (YES 52 or more).
- **Do not chase:** above 48¢. At 49¢ or more the shrunk edge falls under 4 points, about the size of the spread and fees.
- **If missed:** wait; the window runs to 1/26/2027 16:00 ET. If NO never trades at 48¢ or less, the card lapses unfilled.

## 5. Structure
- **Instrument:** a binary event contract, NO side (pays $1 if the January decision is not a 25 bp hike).
- **Expiry / tenor:** resolves on the 1/27/2027 FOMC statement.
- **Contract, by venue (whichever Will can use, row 869):**
  - **Kalshi:** buy NO on `KXFEDDECISION-27JAN` Hike 25 (0.45 at the touch 12/08). It is cheaper than the pure no-hike basket (0.47) and broader.
  - **Polymarket** ("Fed Decision in January?", neg-risk): buy the YES basket of no change, cut 25, cut 50+ and hike 50+ (0.42 + 0.021 + 0.011 + 0.012 = 0.464). It gives the same payoff as NO on Hike 25 (0.48), about 1.6¢ cheaper. The cut legs are thin (about $147 and $93 within 2¢). The 48¢ cap applies to the basket's total.
- **Alternatives considered:**
  - *YES on "hold"* (about 43.5¢): pays only on an exact hold. It loses on a cut (HENRY about 2.5%) and costs about the same, so it is worse.
  - *Fed funds or SOFR futures:* a linear bet, CME data blocked from this box, and Will is not set up for futures here.
  - *Two-year Treasury calls or an ETF:* a growth scare moves a two-year ETF well under 1%, so the payoff is too small.
- **Why this expression:** it pays on exactly the owner's call, and the loss is the stake and nothing else.
- **Mismatch to note:** HEN-66 counts a 50 bp hike as a hike. NO on the +25 leg would WIN on a 50 bp move. ORACLE's December read put +50 under 1%, so this is small, but the card's p differs from HEN-66 by that amount.

## 6. Risk / scoring

### 6a. EFFECTIVE-N
| Field | Entry |
|---|---|
| **Claimed corroborating legs (N_claimed)** | 3: HENRY's 1982–2026 history; negative November payrolls; the chip crash as a growth-scare channel |
| **Shared antecedent(s)** | Labor weakness that the Fed itself reads as real. If the Fed treats −6K as noise (revisions, a shutdown base), all three legs fail together. |
| **EFFECTIVE N (N_eff)** | **1.** The three legs all read the same weak-labor tape. |
| **Sizing reference** | Size as a single view. |

Book independence:
- **KRE puts (MGMT-KRE-PUTS-DEC03, `[POSITION_STATE_UNKNOWN]`):** HENRY's hawkish branch helps the puts and hurts this card. A partial offset, not a duplicate.
- **QQQ bounce-put card (IDEA-QQQ-BOUNCEPUT-DEC08, not fired):** both win in a growth scare. A hawkish Fed pays the put and costs this card.
- **CoreWeave card:** no shared falsifier found.

- **Risk unit / max loss budget:** $500 per card, fees included. X1 is CLOSED, so a fill would be Will's choice on this card only.
- **Edge estimate:**

  | Input | Figure |
  |---|---|
  | p_model, NO on +25 | 0.60, HENRY (plus about 1 point for a +50 move, which NO wins) |
  | p_market | 0.45 (Kalshi NO at the touch) to 0.464 (Polymarket basket), ORACLE 12/08 15:58 ET |
  | Gross edge | about +14 to +15 points |
  | Shrunk p | 0.53, halfway to the crowd, because n = 6 revised-data episodes, unscored, none with labor this weak |
  | Tradeable edge at the 48¢ cap | about +5 points, less spread and fees (not yet known) |

  If ORACLE's book shows a spread of 2¢ or more, the edge at the cap is about +3 and the card says so.
- **Kelly reference:** at p 0.53 and 48¢, f* ≈ 0.10; the 0.25× cap gives about 2.4% of the bankroll. The $500 card cap binds.
- **Sizing proposal:** at 48¢, about **1,004 contracts**:

  | | Amount |
  |---|---|
  | Cost | $481.92 |
  | Fee (Kalshi's published fee formula, an estimate until ORACLE confirms) | about $17.54 |
  | **Max loss** | **about $499.46** |
  | Max gain if no 25 bp hike | about **$504.54** |

  At Kalshi's 12/08 touch of 45¢: about 1,069 contracts, max loss about $499.56 (fee estimate $18.51), max gain about $569.44. All fee figures use Kalshi's published quadratic formula 0.07 × C × p × (1 − p), which ORACLE could not verify today.
- **Invalidation:** a 25 bp hike at the January meeting (the position is lost); before entry, HENRY's kill (§2).
- **Stop / hedge / exit rule:** none. The position is held to resolution; no sell plan (USER.md).
- **Gap/event risk:**
  - The January CPI (mid-January) and December payrolls (1/08, may slip with a funding lapse) can move the price hard before resolution.
  - A statement that guides explicitly toward January makes the loss close to certain weeks early.
- **Liquidity / spread check:** acceptable at $500 (ORACLE 12/08 15:58 ET: about $2.7K at Kalshi's 0.45 NO; 1¢ spreads). Re-read after the statement.
- **Execution block:**
  1. ORACLE's handoff in ✅ (16:01 ET); Kalshi fee formula still to verify.
  2. Will names a venue.
  3. 12/09 statement and 12/10 CPI printed with the kill not fired.
  4. NO ≤ 48¢ on a live read at order time.
  5. Will's [Approve].

## 7. Target / management
- **Target:** resolution at $1 per contract on 1/27/2027 if there is no 25 bp hike.
- **Partial exits / roll:** none pre-defined; no sell or roll plan (USER.md).
- **Time stop:** entry window closes 1/26/2027 16:00 ET; the contract resolves 1/27.
- **Review cadence:**
  - Event-driven: 12/09 statement, 12/10 CPI, 1/08 payrolls, January CPI.
  - ORACLE's dated read on each of those days.

## 8. Why not / counter-trade
- The crowd's 54 is a market with real money behind it, and HENRY's 0.40 rests on revised data. In real time, the Fed has hiked through soft single months before, when revisions later turned them negative.
- The Fed has hiked into this tape already: a 12/09 hike is priced near 97. A committee willing to hike on 12/09 after a −6K print may simply go again.
- Fed funds futures (ZQG27, Yahoo last trade) imply about 68% for one more 25 bp step by February, more than the venues' 54. If the futures are right, NO at 46¢ is already too dear, and HENRY's 0.40 sits further from the consensus than the venues alone show.
- The shrunk edge (+5 at the cap) is close to the friction.
- **One of HENRY's legs is weaker than presented (NEXUS 12/08, `PROME/inbox/processed/2026-12-08_from-NEXUS_whole-picture-12-08.md` § 4 J2, commit 5154b933bb; relayed by PROME 16:18 ET; not a grade).** HENRY cites the 11/30 standing-repo draw ($41.67B) as stress. LIQUID, which owns that figure, grades it a calendar jam (about 80%). The other legs stand: payrolls −6K, chips about −40%, financial conditions (NFCI) tighter for four weeks. HENRY weighs it at his 12/09 session (DOCKET line 1063). If he lowers HEN-66's no-hike side, the shrunk edge at the 48¢ cap could reach zero. The cap and the terms are unchanged until he does. A restart of Fed reserve purchases (the 12/11 schedule) would side with HENRY's reading.
- **NO TRADE** if the January book is thin, or the spread is 3¢ or more.

## 8b. Trigger forecast (WQ-493 A)
- **Trigger event:** after the 12/10 08:30 ET CPI print, and with HENRY's kill not fired, the NO side of the January +25 leg trades at or below 48¢ on Kalshi or Polymarket at some point.
- **Deadline:** 2027-01-26 16:00 ET.
- **Resolution basis:**
  - ORACLE's dated reads (`AGENTS/ORACLE/workbook/KB.tsv`, Fed rows): January +25 YES at 52 or more, NO at 48 or less.
  - HENRY's kill legs from the 12/09 statement text, the dot plot and the BLS CPI release.
- **Probability:** **0.60, subjective TERRY.**
  - NO sits at about 46 to 46.5 now.
  - The hawkish branch (45%) pushes NO cheaper. HENRY's kill needs that branch AND core CPI 0.4% or more, perhaps 0.10 to 0.15 in total.
  - The pause and reserve branches (45%) push NO above 48, perhaps for good.
  - Row CAL-0019.

## 8c. After the 12/09 statement (TERRY 2026-12-09 15:5x ET from `date`; WQ-870 REWORK; no term changed on this card)
- **The kill line (line 33) has two wordings.** The card says the statement must keep further-firming language WITH a dot above 4.125; HENRY, who owns the test, grades leg 1 on the dot alone (4.625, MET) and names one kill figure, a 2027 dot above 4.125 (HENRY packet 12/09 14:1x ET). The CPI leg prints 12/10. Not fired today under either reading.
- **The odds line names no venue and no read time.** Kalshi 69 is above 65 (since 14:02 ET); Polymarket 64.5 is not; ORACLE's 10:15 ET daily read (54.5 / 58) is not. TERRY reads an ambiguous guard the way that blocks: VOID as built on Kalshi. On the narrow reading ORACLE's 12/10 10:15 ET read decides.
- **No term on this card is changed here.** The one reconciled cancellation rule, the re-priced payoff, the costs and the futures-against-venues explanation go to Will through PROME as the rework (DOCKET line 1560), after the CPI. Draft: `research/2026-12-09_fed-card-rework/NOTE.md`.
- **CAL-0019 (0.60) is unchanged** and grades at its own date and wording.

## 8d. Rework part 2, after the 12/10 CPI (TERRY 2026-12-10 10:2x ET from `date`; WQ-870 REWORK, DOCKET line 1560; no term changed on this card)
- **The CPI did not kill the card; the odds line did, on every reading.** Core +0.245% (0.2) is under HENRY's 0.4, so leg (a) is NOT MET. At ORACLE's 10:15 ET read Kalshi was 72 and Polymarket 72.5, both above 65, and both were above it before the print. The venue and read-time question left open in part 1 decides nothing today.
- **Updated probability:** venues 72 / 72.5; futures about 76 (HENRY, corrected) to 78 (ORACLE); HENRY 0.42 discretionary (HEN-66 0.40 scored). **Payoff at NO 0.28:** 1,699 contracts, max loss $499.70, max gain $1,199.30, break-even 29.41%; at the crowd's odds it loses the fee.
- **TERRY's recommendation:** record VOID (held, not re-litigated, durable finding 12); no order; a paper record frozen at ORACLE's 10:15 ET read, graded at 1/27/2027. Will's only choice: a NEW card without the 65 line, which TERRY does not recommend. Full part 2: `research/2026-12-10_fed-card-rework-part2/NOTE.md`; packet `PROME/inbox/2026-12-10_from-TERRY_fed-card-part2-wq870.md`.
- **CAL-0019 graded 1 (Brier 0.1600):** its event omits the odds line, so it "fired" on price while the card is void on that line. It grades the trigger only, never the trade.

## 9. Trigger log
| Date / time | Statement read | CPI read | January +25 YES (ORACLE) | Kill fired? | Result |
|---|---|---|---|---|---|
| 12/09 14:00–14:08 ET | +25 bp to 4.00–4.25, 12-0; no further-firming sentence; 2027 median dot 4.625 (HENRY, ORACLE, PROME reads) | pending 12/10 08:30 ET | Kalshi 69 (above 65 since 14:02 ET); Polymarket 64.5; ORACLE's 10:15 ET daily read 54.5 / 58 | HENRY's kill: NOT fired (CPI leg pending; HENRY grades the dot leg MET, the card's wording leg is not met by its letter). Odds line: MET on Kalshi on the fail-safe reading; not on Polymarket nor on the 10:15 ET read | VOID as built on the fail-safe reading; no order exists; the card is in REWORK (§8c) |
| 12/10 08:30–10:16 ET | (as 12/09) | Core CPI +0.245% m/m SA (0.2), api.bls.gov 09:05 ET; headline −0.083% | Kalshi 67 before the print, 72 at ORACLE's 10:15 ET read (0.72/0.74); Polymarket 66.5, then 72.5 (ORACLE KB-ORC-221) | HENRY's kill (leg (a)): NOT fired (core under 0.4). Odds line / leg (b): MET on every reading, both venues | **VOID by its own cancel line on every reading**; no order exists; part 2 delivered (§8d); CAL-0019 graded 1 |

## 10. Decision
- [ ] APPROVE: buy NO on the January 26–27 +25 bp leg on [venue], about 1,000 contracts at 48¢ or less, total cost and fees ≤ $500, entry from 12/10 08:30 ET to 1/26/2027 16:00 ET only with HENRY's kill not fired. Held to resolution. Fresh capital against X1, by Will's choice on this card only.
- [ ] REJECT
- [ ] REWORK with changes: [e.g. a smaller stake; a lower cap]

**APPROVAL REQUIRED — Will must approve/reject before execution. Terry never executes.**
