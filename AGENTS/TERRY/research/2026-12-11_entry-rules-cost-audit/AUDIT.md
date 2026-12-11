# Entry-rules cost audit: TERRY's cards and NO CARD verdicts, 2026-09-01 to 2026-12-11

**Written:** 2026-12-11, from 12:15 ET (`date`), TERRY, PROME spawn prome-5b (C9 commission from Will's 12/11 words). Claude Code, Claude Opus 5.5. **$0 moved. No rule, card or threshold changed.**
**Question:** when TERRY waited (a card condition, a standing rule, a cap), did waiting save or cost money? Measured, not defended.

## Basis (read this before any number)

- **Underlying closes:** vendor daily bars (yfinance, unadjusted), pulled 12/11 12:1x ET by `closes.py` here; they match PROME's lookback (KRE 63.75, CRWV 43.93, QQQ 632.60 on 12/10). **Latest settled close = 12/10.** The 12/11 bar is intraday and is not used as a close.
- **Option values:** `marks.py` here, vendor chain pulled **12/11 12:13:54 ET** (screening marks, RISK_RULES durable finding 5b: not broker marks, bid/ask age unknown). For each card: what its exact structure would be worth now at the screen **mid** and at the **exit side** (sell long at bid, buy short at ask), minus the card's own limit, times its size. ⚠️ **This assumes a fill at the card's limit on its first eligible day and a plain hold to now; it ignores each card's harvest, kill and time-stop lines** (those are noted where they would have mattered). It is an intraday number and will move by the close.
- **Expired structures** (MRNA Oct-30, OKTA Nov-20): value from the underlying at expiry or at the card's time stop, labelled.
- **Direction verdict:** COST = the card's direction was right and waiting/declining forfeited a gain; SAVED = the direction was wrong and waiting avoided a loss; FLAT = within about $25 either way.
- **Who blocked it** is kept apart from **what blocked it**: several cards were declined by Will (root rule #5, his call) or lapsed with no ruling; those are counted, but they are not a TERRY rule.

## ⚠️ CORRECTIONS 2026-12-11 12:43 EST (TERRY, after CATO's review `AGENTS/CATO/runs/2026-12-11_1216_uncertainty-and-trade-proposals.md` UT2 and UT4; detail in `PROPOSAL_DRAFT_v2.md` § 9). The tables below are kept as written; read every dollar figure through these.

1. **Every card dollar figure is a hold-to-today comparison at an assumed fill**, not what the card's own rules would have done. On the cards' own lines: QQQ-DATED about +$490 at its harvest (not +$1,496 held); ORCL about +$560 at its harvest line (not +$618); **KREADD a stopped-out loss**, because its refuter (KRE close ≥ $72.74) fired at the 10/29 close ($72.86) and the card sells the next session: roughly −$225 to −$330 at ×3 (MODEL ESTIMATE; the 10/1 entry and 10/30 exit quotes are UNAVAILABLE), not +$172. The headline "proof-of-cause conditions about $2,440 forfeited vs about $1,525 avoided" becomes roughly +$870 to +$980 forfeited on the cards' own exits, against an avoided side that would also shrink under the losing ideas' stops. **The sign of the net is not established; "waiting broke about even" carries the same qualification.**
2. **QQQ-BOUNCEPUT (row 27):** the best screen read was a midpoint of $4.89 with an outer debit of $5.09 against the $4.85 cap (09:52 ET 12/10, screen marks). No broker price was established; "a fill at the cap was possible" and "missed by four cents" are not supported by the record.
3. **CRWV-AIFIN (row 25):** the card was built 11/24 after CRWV had already fallen sharply, to enter on a rebound (close ≥ $48), with X1 overridden by Will for it. It is not a plain proof-blocked miss; its value is a 12/02-closing-screen entry held to the 12/11 screen.

## Table 1. Every new-trade card since 2026-09-01 (28 cards)

Blocking class key: **PROOF** = a condition demanding evidence of the cause (bank credit, HY spread, CDS level, X1, "name the driver", loan pricing) · **FIRED-TRIGGER** = the 2026-06-26 standing rule "fresh capital deploys ONLY on a fired trigger" · **PRICE** = a price or date condition only (a close level, a rally to enter into, a band) · **COLOUR** = root rule #6 · **CAP** = the card's debit cap · **X1** = the conjunctive sizing gate (itself a PROOF-class gate: HY level plus BROCK's wrapper read) · **WILL** = Will declined or let it lapse · **NO-EDGE** = TERRY judged no edge over the market's price.

| # | Card (date) | Instrument, direction | Outcome | What blocked or delayed entry | Underlying then → 12/10 close | Value now vs limit (mid / exit side) | Waiting |
|---|---|---|---|---|---|---|---|
| 1 | TRY-WAL-ROLL70 (9/01) | WAL Dec-18 70P ×1, bearish | **approved, FILLED** 9/02 @ $2.20 | none | WAL 77.26 → 63.02 | intrinsic 6.98 vs 2.20 (whether still held: UNKNOWN) | n/a, entered |
| 2 | TRY-COND-KREADD (9/30, Will's ask) | KRE Dec-18 65P ×3 (ref ask 1.34 = $402), bearish | not armed, no fill; graded NOT ARMED 11/18 | **PROOF** (A1 bank-credit evidence) + **FIRED-TRIGGER** (REG-T-01 KRE < 60 unfired) + **X1** + construction rule #23 (PROOF) | KRE 69.44 → 63.75 (−8.2%) | **+$172 / +$141** | **COST** |
| 3 | TRY-COND-QQQ-DATED-DOWNSIDE (10/02, Will's commission, "weeks or months") | QQQ Dec-18 730/710P ×1 ≤ $4.90, bearish | TERRY lean LAPSE; Will declined 10/15 | **PROOF** (HY OAS ≥ 321 on two cells) + PRICE (failed breakout under 748.65) | QQQ 749.58 → 632.60 (−15.6%) | **+$1,496 / +$1,152** (its own harvest at $9.80 would have taken about +$490 near QQQ −5%, INFERRED from the card's model) | **COST** |
| 4 | TRY-NOTRADE-WQ409-SPY (10/11) | SPY Dec-18 770/760P ×1 $2.62, bearish | TERRY rec PASS; Will passed (WQ-418) | **FIRED-TRIGGER** ("the alert is OPEN, not a capital trigger") + **NO-EDGE** ("cheap volatility does not establish mispricing") | SPY 778.57 → 703.50 (−9.6%) | **+$764 / +$554** | **COST** |
| 5 | TRY-COND-TLTPUT-WQ339 (10/01) | TLT Dec-18 77P ×2 ≤ $2.45, bearish | lapsed unapproved 10/14 (WQ-360) | **WILL** (no ruling in window) | TLT 77.71 → 81.55 (+4.9%) | **−$489 / −$490** | **SAVED** |
| 6 | TRY-COND-CRWV-RALLYFADE (10/15) | CRWV Jan-15 65/60P ×1 ≤ $2.00 (10/20 terms), bearish | void by its own term 10/22 (close < 58 before the trigger) | **PRICE** (rally to ≥ $70 to sell into) + **PROOF** (CDS ≥ 1,000) | CRWV 69.69 → 43.93 (−37%) | **+$270 / +$165** | **COST** |
| 7 | IDEA-VST-OCT20 | VST 2 shares ≤ 149.70, bullish | shelved by Will 10/29 | PRICE (pullback zone) + COLOUR + X1 | VST 150.32 → 131.62 | about −$25 avoided (stop 137.94) | **SAVED** (small) |
| 8 | IDEA-IEF-OCT20 | IEF Jan-15 90/92C ×3 ≤ $0.85, bullish | shelved 10/29 | PRICE (10Y ≤ 5.00%) + COLOUR + X1 | IEF 90.25 → 91.52 | +$156 / +$144 (at its own 12/04 time stop, IEF 90.88: about +$9) | **FLAT** on its own time stop; COST if held |
| 9 | IDEA-FXY-OCT20 | FXY Jan-15 58/60C ×1 ≤ $0.90, bullish | shelved 10/29 | PRICE (close > 58.30) + X1 | FXY 57.91 → 56.63 | −$73 / −$80 | **SAVED** |
| 10 | IDEA-RSP-OCT20 | RSP Jan-15 215/225C ×1 ≤ $4.90, bullish | approved (WQ-591 A), trigger met 10/30, **CAP** blocked, Will declined 11/06 | **CAP** (screen outer $9.10 vs $4.90) | RSP 215.86 → 212.25 | −$192 / −$275 | **SAVED** |
| 11 | TRY-NOTRADE-MRNA-ESMO (10/22) | MRNA Oct-30 200/220C, bullish binary | lapsed at its needed-by date, no ruling; TERRY rec decline | **NO-EDGE** + catalyst date unverified | MRNA 202.63 → 198.85 at its 10/26 time stop | mark not retained; below the long strike at the time stop | **SAVED** (size UNKNOWN, up to $421 to $771) |
| 12 | IDEA-OKTA-SECWAVE-OCT22 | OKTA Nov-20 220/230C ×1, bullish | parked, shelved 10/29 | **PROOF** (an 8-K or a victim count above 173) | OKTA 201.33 → 191.46 at the 11/20 expiry | −$341 (expired worthless) | **SAVED** |
| 13 | IDEA-USO-POSTELECTION-OCT22 | USO Jan-15 170/185C ×1 (max loss $461.30), bullish | not taken (Will 10/29) | PRICE (FALCON strike row) + COLOUR + X1 | USO 162.51 → 136.33 | −$449 / −$454 | **SAVED** |
| 14 | IDEA-QQQ-PUTWALL-OCT22 | QQQ Nov-20 690/670P, bearish | **Will placed by hand ×2 on 10/23** before a ruling | none (his hand) | QQQ 704.40 → 608.45 at the 11/20 expiry | **+$1,683.92 known**, one leg UNKNOWN (CARD_LEDGER) | n/a, entered |
| 15 | IDEA-CREDIT-HYG-BDC-OCT23 | HYG Jan-15 77/74P ×4 ≤ $1.00, bearish | approved conditional (WQ-513 A); lapsed unfired 11/13 | **PROOF** (REG-T-04: HY OAS > 350 on 3 closes) | HYG 77.05 → 75.95 | +$14 / −$28 | **FLAT** |
| 16 | IDEA-ORCL-PUTSPREAD-OCT23 | ORCL Dec-18 115/100P ×1 ≤ $4.40, bearish | approved conditional (WQ-514 A); lapsed unfired 11/20 | **PROOF** (ORCL 5Y CDS ≥ 350 bp; also an IR-verified date) | ORCL 126.16 → 97.52 at its 12/04 time stop (96.76 12/10) | **+$618 / +$555** (its own $10.00 harvest line: about +$560) | **COST** |
| 17 | IDEA-UNG-SSW-OCT31 | UNG Jan-15 10/12C ×5 ≤ $0.50, bullish | approved (WQ-573), fired 11/05, order presented, not placed; Will ended it 11/07 ("I did a UNG call already") | none on the card; Will expressed it his own way | UNG 9.27 (11/05) → 11.31 | +$168 / +$130 on the card's terms (Will's own call: amount UNKNOWN) | COST on the card; **filled differently** |
| 18 | IDEA-TLT-QRA-NOV02 | TLT Jan-15 82/78P ×2 ≤ $1.45, bearish | declined by Will (WQ-592 B) | **PROOF** (supply-raising refunding plus BOND posture) + COLOUR | TLT 81.73 → 81.55 | −$88 / −$92 | **SAVED** |
| 19 | IDEA-CF-Q3-NOV02 | CF Dec-18 125/135C ×1 ≤ $3.30, bullish | declined by Will (WQ-593 B) | **PROOF** (FERT supply confirmation) + PRICE (close ≥ 125) | CF 120.33 → 115.57 | −$318 / −$340 | **SAVED** |
| 20 | IDEA-HYG-FOLLOW-NOV05 | HYG Jan-15 76/73P ×5 ≤ $0.60, bearish | approved (WQ-615 A), **fired 11/06**, spread never placed (reason UNRESOLVED); Will bought HYG 76P ×2 @ $0.76 on 11/25 | none recorded; unplaced | HYG 77.23 (11/06) → 75.95 | −$105 / −$130 | **SAVED** (small); filled differently |
| 21 | IDEA-RSP-DEC-NOV05 | RSP Dec-18 220/230C ×1 ≤ $3.75, bullish | passed by Will (WQ-616 B) | COLOUR (red RSP, that session only) | RSP 216.87 → 212.25 | −$350 / −$360 | **SAVED** |
| 22 | IDEA-QQQ-200D-NOV05 | QQQ Dec-18 670/680C ×1 ≤ $4.90, bullish | not approved (WQ-617 C, decide at a fire); lapsed unfired 11/20 | PRICE (VIX3M/VIX ≥ 1.00) + **PROOF** (HY ≤ 344) + X1 | QQQ 647.05 → 632.60 | −$378 / −$380 | **SAVED** |
| 23 | IDEA-NVDA-CEOGAP-NOV12 | NVDA Jan-15 call spread ≤ $4.00, bullish | void 11/17, T1 failed | **PROOF** (VULCAN read of demand after the print) | NVDA 166.19 → 125.57 | strikes set at fire, never set; about −$400 avoided (ESTIMATE: spread near worthless) | **SAVED** |
| 24 | IDEA-QQQ-CAPIT-NOV20 | QQQ Dec-18 640/650C ×1 ≤ $4.50, bullish | declined by Will (WQ-724); TERRY lean decline | **NO-EDGE** (tape base rate only, no owner view) | QQQ 608.45 → 632.60 (+4.0%) | +$82 / +$74 (it was in the money 11/27 to 12/09) | **COST** (small) |
| 25 | IDEA-CRWV-AIFIN-NOV24 | CRWV Feb-19 40/30P ×1 ≤ $3.25, bearish | approved NOT-FIRED (WQ-745 A); lapses at the 12/11 close | **PROOF** (CoreWeave 5Y CDS ≥ 1,200 clean: missed by **4 bp** on 12/01 and **16 bp** on 12/02, both above it on the dirty column) + TERRY's own WAIT lean for the loan pricing; from 12/04 Will's WQ-831 C (loan pricing confirmed, PROOF) | CRWV 52.11 (12/02 order day) → 43.93 (−15.7%) | at the 12/02 closing screen (mid $2.12, outer $2.35, research/2026-12-02_night/NOTE.md): **+$153 / +$117** | **COST** |
| 26 | IDEA-USO-GHAWAR-DEC05 | USO Jan-15 145/160C ×1 ≤ $3.00, bullish | trigger MET; declined by Will (WQ-848 B); TERRY lean reject | **WILL** + NO-EDGE (TERRY lean) | USO 138.58 → 136.33 (128.95 intraday 12/11) | −$202 / −$208 | **SAVED** |
| 27 | IDEA-QQQ-BOUNCEPUT-DEC08 | QQQ Jan-15 650/635P ×1 ≤ $4.85, bearish | approved; **trigger fired 12/09**; no order on 12/10 | **CAP** (best screen mid $4.89, worst $5.09 at 09:52 ET vs $4.85) then COLOUR (red from 14:12 ET); no order was resting at the cap | QQQ 653.69 → 632.60 (−3.2%) | **+$143 / +$127** | **COST** |
| 28 | IDEA-FED-NOJANHIKE-DEC08 | Kalshi NO on a January hike, about 1,004 contracts ≤ 48¢, dovish | void by its own cancel line (odds above 65); not approved | **NO-EDGE** (cancel line) | hike odds 54 (12/08) → 66 to 67.5 (ORACLE 12/11 10:15 ET) | about −$140 avoided (NO from ≤ 48¢ to about 34¢; DERIVED) | **SAVED** |

### Card counts (Table 1)

| Count | n |
|---|---|
| New-trade cards written or sent to Will since 9/01 | **28** |
| Approved by Will (incl. conditional and NOT-FIRED approvals) | **8** (WAL-ROLL70, RSP-OCT20, HYG-BDC, ORCL, UNG, HYG-FOLLOW, CRWV-AIFIN, QQQ-BOUNCEPUT) |
| Of the approved, trigger fired | **5** (WAL-ROLL70, RSP-OCT20, UNG, HYG-FOLLOW, QQQ-BOUNCEPUT) |
| Filled on the card's own terms | **1** (WAL-ROLL70, $220) |
| Expressed by Will his own way (by hand or a different structure) | **4** (QQQ-PUTWALL ×2 by hand, +$1,683.92 known · UNG own call · HYG 76P ×2 · on KREADD's day, the KRE Dec-31 65P ×2 roll) |
| How the other 26 ended | declined or passed by Will 9 · shelved by Will 4 (VST, IEF, FXY, OKTA) · ended by Will 1 (UNG) · lapsed with no ruling 2 (TLTPUT, MRNA) · never armed, void or lapsed by their own terms 8 (KREADD, CRWV-RALLYFADE, HYG-BDC, ORCL, QQQ-200D, NVDA, FED-NO, CRWV-AIFIN) · fired and unplaced 2 (HYG-FOLLOW; QQQ-BOUNCEPUT, live to 12/31) |

### Card totals, waiting vs entering at the limit (12/11 12:13 ET screen; ignores harvest and kill lines)

| Verdict | Cards | Dollars at the screen mid (exit side) |
|---|---|---|
| **Waiting COST** (direction right, no entry) | **9**: KREADD, QQQ-DATED, SPY-WQ409, CRWV-RALLYFADE, ORCL, UNG, QQQ-CAPIT, CRWV-AIFIN, QQQ-BOUNCEPUT | **+$3,866** forgone at the mid (+$3,015 exit side); UNG's +$168 was partly captured by Will's own call |
| **Waiting SAVED** (direction wrong, no entry) | **15**: TLTPUT, VST, FXY, RSP-OCT20, MRNA, OKTA, USO-POST, TLT-QRA, CF, HYG-FOLLOW, RSP-DEC, QQQ-200D, NVDA, USO-GHAWAR, FED-NO | **$3,150** avoided at the mid and known expiries ($3,315 exit side), **plus** NVDA about $400 (ESTIMATE) and MRNA UNKNOWN (up to $771) ⇒ about **$3,550 to $4,320** |
| FLAT | 2: IEF (on its own time stop; +$156 if held past it), HYG-BDC | about +$20 |
| Entered | 2: WAL-ROLL70 (card), QQQ-PUTWALL (Will's hand) | QQQ-PUTWALL +$1,683.92 known |

**On cards, waiting roughly broke even in dollars: about $3,870 forgone against about $3,550 to $4,320 avoided.** That headline hides the pattern that matters, in the next table.

### The pattern: which kind of condition did the costing and which did the saving

| Blocking class (primary) | COST cases, $ forgone (mid) | SAVED cases, $ avoided |
|---|---|---|
| **PROOF of cause** (credit, CDS, bank-credit, X1, driver named, demand read) | **KREADD +172 · QQQ-DATED +1,496 · ORCL +618 · CRWV-AIFIN +153 = +$2,439** (CRWV-RALLYFADE +270 shared with PRICE) | OKTA 341 · TLT-QRA 88 · CF 318 · QQQ-200D 378 · NVDA ~400 = about **$1,525** |
| **FIRED-TRIGGER / NO-EDGE** (TERRY's judgement, no proof leg) | SPY-WQ409 +764 · QQQ-CAPIT +82 = +$846 | MRNA (UNKNOWN) · USO-GHAWAR 202 · FED-NO ~140 = about $342+ |
| **PRICE** (a level or rally to enter into) | CRWV-RALLYFADE +270 | VST ~25 · FXY 73 · USO-POST 449 = $547 |
| **CAP** (debit cap) | QQQ-BOUNCEPUT +143 | RSP-OCT20 192 |
| **COLOUR** (root rule #6) | none primary | RSP-DEC 350 |
| **WILL** (no ruling / declined, no TERRY block) | none | TLTPUT 489 |
| unplaced after firing | UNG +168 (Will's own call instead) | HYG-FOLLOW 105 |

**Reading it:** the proof-of-cause conditions cost about $2,440 on four bearish cards and saved about $1,525 on five cards (four of them bullish). Every large single miss (QQQ-DATED $1,496, SPY $764, ORCL $618) was a **bearish equity** card blocked by a proof or fired-trigger condition in a market that fell first and showed its cause late (HY OAS 265 [9/11] → 376 [12/10]; equities fell from 10/06). The saves were mostly **bullish** ideas in that same falling market, and most of them were stopped by Will's decline or by a price or colour condition, not by a proof leg. ⚠️ **One regime, small sample:** these are 28 cards over 14 weeks of a falling market; the bearish cards share one falsifier (N_eff about 2: equities down, credit down). In a rising market the same proof legs would likely have saved on the bearish cards. The audit measures this stretch; it does not prove the conditions are wrong in general.

## Table 2. Every idea TERRY judged, and the NO CARD verdicts with a direction

**Source:** `NOCARD_CENSUS_RAW.tsv` (one row per distinct idea, verdict date, the decisive blocking reason quoted, file:line of the verdict; built 12/11 by a read-only helper over `research/`, `setups/`, the ledgers and every TERRY memo to PROME since 9/01; 65 repeats merged to the earliest date; 10 random citations spot-checked by the helper, 3 more by TERRY at the files, all matched). `NOCARD_CENSUS_PRICED.tsv` adds the underlying's vendor close on the verdict date and on 12/10 (`nocard_px.py`). Notes and exclusions: `NOCARD_CENSUS_NOTES.md` (about 62 management verdicts and 4 of Will's own trades excluded from rows).

| Count, 2026-09-01 to 2026-12-11 | n |
|---|---|
| Distinct entry ideas that reached TERRY or that TERRY judged | **315** |
| Ended NO CARD | **279** (169 with a direction: 125 bearish, 44 bullish; 110 with none) |
| Written as cards | 26 in the helper's count (28 in Table 1, which adds three cards the helper filed as other classes) |
| WORTH_A_LOOK (named, odds locked, graded later) | 4 |

**What stopped the 169 directional NO CARDs (the decisive reason, in TERRY's words):** no edge over the market's price 68 · the owner desk's view against 23 · no usable instrument 18 · other, mostly "duplicates book exposure" 17 · **credit or cause evidence absent 17** · the fired-trigger rule 15 · day colour 5 (usually the second reason, so under-counted) · bad shape 4 · debit cap 1 · liquidity 1.

**Waiting, in direction terms (underlying move from the verdict date to the 12/10 close; ±2% = FLAT; no option values retrievable for NO CARD ideas, so this is the underlying's move only, labelled as such):**

| | Waiting COST (direction was right) | Waiting SAVED | FLAT | No price / too recent |
|---|---|---|---|---|
| All 169 directional NO CARDs | **85** | **34** | 24 | 26 |
| Bearish (125) | 80 | 11 | 15 | 19 |
| Bullish (44) | 5 | 23 | 9 | 7 |
| Credit or cause evidence absent (17) | 13 | 0 | 3 | 1 |
| No edge over the market (68) | 38 | 13 | 10 | 7 |
| Fired-trigger rule (15) | 5 | 4 | 4 | 2 |
| Owner desk's view against (23) | 9 | 5 | 3 | 6 |

⚠️ **How much this table can carry:** very little per row. A NO CARD idea has no structure, size or horizon, so "the underlying fell 8% by 12/10" says the market fell, not that the idea would have paid: the median move behind a COST row is 8.4% and behind a SAVED row 10.1%, over horizons the ideas never named. The direction is the helper's reading of what the trade would have been (INFERRED; TERRY's spot-check found one row mapped loosely, the 12/01 "rates-led break without credit"). Bearish ideas in a market where SPY fell 9.7% from its 10/06 high come out COST almost by construction. **What the table does carry:** the 17 NO CARDs that waited for credit or cause evidence never once came out SAVED (13 COST, 3 FLAT).

## The two honest totals

1. **Cards (28), in dollars at the 12/11 12:13 ET screen, entry at each card's limit, plain hold:** waiting **forfeited about $3,870 on 9 cards** and **avoided about $3,550 to $4,320 on 15 cards**; 2 flat; 2 entered (one on card terms, $220; one by Will's hand, +$1,683.92 known). **About even.** The proof-of-cause conditions alone: about **$2,440 forfeited** (4 cards) against about **$1,525 avoided** (5 cards).
2. **NO CARD verdicts with a direction (169), by the underlying's move only:** waiting was **wrong 85 times and right 34 times** (24 flat, 26 unpriced). Almost all of the wrong ones were bearish ideas in a falling market (80 of 85); almost all of the right ones were bullish ideas in the same market (23 of 34).
