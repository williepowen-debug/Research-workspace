# TRADE CARD — USO Jan-15-2027 145/160 call spread — Saudi crude loss from the Ghawar outage (NOT-FIRED)
**Date:** 2026-12-05 (written 11:5x EST from `date`; markets closed)
**Setup ID:** `IDEA-USO-GHAWAR-DEC05` (the card form of WORTH_A_LOOK row `LOOK-USO-GHAWAR-DEC04`; shape first written in `research/2026-12-04_ghawar/NOTE.md`, carried on D:L1446)
**Thesis owner:** BRENT (the Ghawar count and the oil read: `AGENTS/BRENT/research/2026-12-05_ghawar-night7/NOTE.md`; packet `inbox/processed/2026-12-05_from-BRENT_ghawar-night7-trigger-half-met.md`). HAWK reads the episode. FALCON owns the Gulf ladder (packet `inbox/processed/2026-12-05_from-FALCON_fujairah-anchorage-f16-tradeability.md`). TERRY owns only the construction.
**Thesis reference:** WALTER `BOARD/SIG-W-20261205-001` (IMMEDIATE); D:L1446.
> **RULING 2026-12-05, recorded 23:4x EST (TERRY terry-e705, PROME packet `inbox/processed/2026-12-05_from-PROME_RULING-wq848-B.md`; D:L1479): DECLINED by Will (WQ-848 B, 2026-12-05 23:29 ET), verbatim, the whole message: "I approve all those recs for those decisions"; the recommendation he approved on row 848 was B, decline (verified at `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 848). Never filled, $0, no order.** There is no order line on this card: the entry (§2, §4), the execution block and the management terms (§7) below are history and nothing in them is live. The idea stays on `WORTH_A_LOOK.md` as `LOOK-USO-GHAWAR-DEC04` with its odds locked (0.15 for a stated Saudi crude cut by 12/18, CAL-0016), graded on 2026-12-18 whatever happens. A revival of this card is Will's word, re-priced from scratch.
**Terry verdict:** CLOSED — WQ-848 RULED B, DECLINED (Will 2026-12-05 23:29 ET); never filled, $0, no order (was: CONDITIONAL — **TRIGGER MET, NOT approved** (re-read 2026-12-05 22:1x EST, §10). T1 met on BRENT's committed count (nights 7 and 8 both ELEVATED, BRENT `80313419fd`); terms unchanged; entry still needs Will's approval and the §4 execution block. **TERRY now leans against approving (§10):** the trigger measures heat, and the episode reader reads the outage as gas-side with crude still flowing.)
**Confidence in trade structure:** Medium-Low.
**Data freshness:** ⚠️ Markets closed. Every mark is the Fri 12/04 close or a closing vendor quote, pulled 2026-12-05 11:45 EST (`fetch.py`, `chain_fetch.py --no-cache`). Option quotes are **screening marks, not fill prices** (durable finding 5b). **Re-price on the broker chain at the order** (root rule #4). Position truth: FORGE mirror 12/02 (intraday); later changes `[POSITION_STATE_UNKNOWN]`.

## 0. Missing inputs / hard caveats
- [x] Price checked: USO **$138.58 −1.14%** [12/04 close] · Brent February (BZG27) **$91.63 −1.41%** [vendor last for 12/04, not a settlement; the vendor tool could not name the contract, BRENT names it BZG27] · WTI January (CLF27) $83.15 −1.43% · OVX 41.45 −0.74% · VIX 21.67 +17.39% [all 12/04 closes]
- [x] Option chain checked, screening only (closing quotes)
- [x] Position truth: mirror 12/02, see §6a book overlap
- [x] Catalyst dates: night 8 (UTC 12/05) countable from about 21:30 ET Sat 12/05, check-by Sun 12/06 07:00 ET (BRENT); oil futures reopen Sun 12/06 18:00 ET; equities and options Mon 12/07 09:30 ET
- [x] Thesis owners current: BRENT 12/05 11:28 ET; FALCON 12/05 11:40 ET
- ⚠️ **Three unknowns that gate this, in plain words:** (1) **heat is not barrels.** Seven nights of record flaring show a gas-side upset; nothing shows Saudi crude output or exports fell. (2) **The F-16's cause is not on the record.** CENTCOM says "emergency ejection", cause under investigation; "shot down" and "accident" (friendly fire) are both unofficial relays. Neither is a fact. (3) **UKMTO and CENTCOM are read through press relays only** (ABC, AFP, Reuters via Al-Monitor); both sites refused this machine today and are stops for good.
- **$500 default:** inside, $301.30 at the cap. **X1 sizing gate CLOSED (DON'T-SIZE): passing it for this one card is Will's choice**; ×1 and nothing larger. Nothing is pre-approved.

## 0b. Construction habits
- [x] **Checkable entry conditions:** every condition below names its source (BRENT's committed count; a timestamped USO quote; the broker chain; BRENT's read of the named Brent contract; an Aramco or ministry statement).
- [ ] **Window reaches the time stop: NOT followed, on purpose.** The entry window ends at the **12/18 close**, not at the 1/8 time stop: entering in January would leave under three weeks for a confirmation to reach the price. Will may choose otherwise.
- [x] **Cap from a priced chain:** the $3.00 cap is **deliberately below** Friday's closing screen (mid $3.04, outer $3.29). It encodes "buy only while the tape has not priced it": at Friday's implied vols $3.00 corresponds to USO about **$137 to $138** (Black-Scholes, TERRY's arithmetic; the model reads about $0.20 over the screen).
- [x] **Tight exit:** none. No price stop sits inside one day's move.

## 1. One-line setup
A capped bet that the Ghawar outage turns out to cost Saudi crude, bought only on a red or unchanged USO session while Brent still has not priced it.

## 2. Preconditions
- **Thesis precondition:** BRENT's count: whole-field Ghawar flaring ELEVATED for seven unbroken nights (night 7, UTC 12/04: 1,424.3 MW, 25.4× the 60-night median; Uthmaniyah 606.4 MW, 51.6×), level with the archive's longest run (September 2019, which came with a stated 5.7 mb/d loss). BRENT: a persisting gas-side upset, about 80% to outlast 12/08 (unscored). BG-02 NOT MET; no owner arms anything.
- **Tape precondition:** Brent February (BZG27) under $95.33, its 12/02 level (the market still not pricing a loss).
- **Trigger (T1):** nights 7 **AND** 8 both ELEVATED on BRENT's committed count (its rule: largest night pass at least 100 MW AND at least 10× the prior-60-night median). Night 7: **MET**. Night 8 (UTC 12/05): **MET** (BRENT `80313419fd`, 21:38 EST 12/05: whole Ghawar 1,926.3 MW, 34.4×; Uthmaniyah 762.4 MW, 63.3×; light cloud, readings are floors). **T1 MET; see §10.**
- **Void before entry (any one):** night 8 non-elevated under clear sky on BRENT's count; BRENT counts the episode ended (two consecutive non-elevated nights) before the order; a Saudi Aramco or Saudi energy-ministry statement (or a Reuters or Bloomberg report quoting either) that crude output or exports were not affected; a BZG27 settlement at or above $95.33 on BRENT's dated read, or a BZG27 quote at or above $95.33 at the order time. A night 8 that is non-elevated under cloud is not a trigger; it waits for BRENT's verdict, and there is no entry meanwhile.
- **What Aramco's January price list does:** Arab Light to Asia cut $1 to $8.00 under Oman/Dubai, every Asia and Europe grade cut (12/05, Reuters and Bloomberg relays, not read at Aramco). Weak evidence against a crude shortfall; it is not a statement of no effect, so it voids nothing.

## 3. Chart / tape read (vendor closes 12/04, pulled 11:45 EST 12/05)
| Item | Read |
|---|---|
| Current price | USO $138.58 −1.14% (12/04 close); $137.18 on 12/04 at 11:15 ET; $136.39 at 10:50 ET |
| Brent | BZG27 $91.63 −1.41% on Friday, a day with two anchorage hits and the F-16 loss: the market did not price them |
| Vol | USO Jan-15 IV 40.1% (145C) to 42.3% (160C), not raised; OVX 41.45 −0.74% |
| Gap risk | High: two more anchorage hits on Saturday, the IRGC drone-boat claim and the F-16 cause all land before the Sunday 18:00 ET open |
| Liquidity | Jan-15 145C 4.55/4.90 (volume 112), 160C 1.61/1.77 (volume 657); open interest not shown by this pull |

## 4. Entry
- **Trigger:** T1 (§2).
- **Order session:** the first regular session after T1, Monday 12/07 at the earliest, through the **12/18 close**.
- **Execution block, all at the order:** (1) T1 met on BRENT's committed count; (2) no void (§2); (3) USO's last regular-session trade at the order time is **at or below its prior regular-session close** (a timestamped live quote; red or unchanged); (4) the **broker** shows one complex order at a net debit of **$3.00 or less**; (5) Will's approval of this card, with his X1 choice.
- **Do not chase:** a green USO session is no entry; a debit over $3.00 is no entry; Brent at or above $95.33 is void.
- **If missed:** wait for a red or unchanged session inside the window; never re-price the cap upward.

## 5. Structure
- **Instrument:** USO Jan-15-2027 145/160 call spread, ×1, one complex order.
- **Alternatives (closing screen, 11:45 EST 12/05):** Jan 150/165C mid $2.14, outer $2.32 (cheaper; break-even about $152.30, needs about 10%); Jan 140/155C mid $4.39, outer $4.60 (over the shape's cap); Feb-19 150/165C mid $3.10, outer $3.59 (the escalation row's tenor). TERRY keeps 145/160: it was the shape on the record before night 7, and moving strikes now would be re-writing the card to the newest print (construction rule #14). A strike change is Will's choice.
- **Why this expression:** defined loss; the market's Jan implied vol is not raised, so the tail is not paid up; Jan-15 gives about six weeks for a statement to reach the price (construction rule #16).

## 6. Risk / scoring
### 6a. EFFECTIVE-N
| Field | Entry |
|---|---|
| Claimed legs | 4: Ghawar flaring (seven nights); the Fujairah and Dibba anchorage hits (four in two days, none sunk); the F-16 and escalation tail; the Houthi East-West pipeline claim |
| Shared antecedent | Barrels reaching the price: Saudi spare capacity is the cushion, and Friday's tape shows the market treating hits without lost barrels as non-supply events |
| N_eff | **About 1.** The Saudi route and the Gulf route are different causes, but they pay through the same instrument and die to the same thing. This card is underwritten on the **Saudi route only**: profit from the Gulf route would not be its mechanism (construction rule #23) |
| Sizing | ×1, a single view |

- **Book overlap, as facts and not advice (FORGE mirror 12/02, intraday, ANVIL reconcile):** Fidelity **USO 30 shares** (same direction, linear; $4,327.50 at the 12/02 intraday mark). Robinhood **USO 145C dated Dec-02-2026 ×1** and **USO 139C dated Dec-04-2026 ×1**: what happened to them is not on any capture TERRY has, and TERRY infers nothing (`[POSITION_STATE_UNKNOWN]`). This card adds up to $301.30 of defined loss to a crude-upside view the shares already carry. The two USO rows on WORTH_A_LOOK (escalation and Ghawar) are the same payoff: **one view against the $500 default.**
- **Max loss:** **$301.30** (×1 at the $3.00 cap plus $1.30 fees).
- **Max gain:** **$1,198.70** at USO at or above $160 at expiry (+15.5% vs $138.58). **Break-even** $148.00 at the cap (+6.8%).
- **Edge:** small and fragile (RISK_SCORING § 2). Options imply USO at or above $148 on 1/15 about 0.29 and at or above $160 about 0.14 (lognormal, IV 41%, no drift, TERRY's arithmetic). TERRY's locked odds of a stated crude cut by 12/18: **0.15** (CAL-0016). If that comes, Brent gaps about $8 to $15 and the spread goes to or near its maximum. TERRY's unscored view that the spread is worth more than its cost at the time stop: about 0.30. That is about zero expected value at the market's price; the case is the shape (about 4 to 1 at the cap), not a proven edge.
- **Kelly reference:** at p about 0.20 for a near-full payoff and b about 4.0, Kelly is about zero. This is a ×1 worth-a-look ticket, not a Kelly-sized trade.
- **Invalidation after a fill:** an Aramco or ministry statement of no crude effect ⇒ exit at the next session (Will sells at the bid, his hand).
- **Gap/event risk:** Saudi spare capacity and a fast restart can fade any spike before 1/15; a ceasefire or talks headline can gap crude down.
- **Liquidity:** acceptable on the screen; the broker chain decides.

## 7. Target / management (written before any fill)
- **Harvest:** a broker bid of **$9.00 or more** for the spread (60% of the width).
- **Time stop:** sell by the close of **Fri 2027-01-08**.
- **Episode end after a fill:** if BRENT counts the episode ended, TERRY reviews the same session and tells Will; not an automatic exit.
- **Roll rule:** none. No roll.
- **Review cadence:** at each BRENT night count while unfilled; at each Aramco or agency print after a fill (agency prints about 12/08 to 12/11).

## 8. Why not / counter-trade
- **Heat is not barrels.** BRENT's own gate is not met and no desk has a crude barrel lost.
- **Monday is likely green for oil** after a weekend of Gulf news, so the card most likely does not enter Monday. Waiting costs any gap if a statement comes over the weekend; the card accepts that cost rather than chase (root rule #6: calls on red days).
- **The Gulf route can price the move without the Saudi route.** If Brent reaches $95.33 on Gulf news, the card voids: the asymmetry it was built for is gone.
- **Friday's evidence leans against it:** Brent fell 1.41% on a day with the F-16 loss and two anchorage hits; Aramco cut its January prices.

## 8b. Trigger forecast (WQ-493 A)
- **Trigger event:** BRENT's committed count grades Ghawar night 8 (UTC 2026-12-05) ELEVATED under its written rule, completing T1 (night 7 already ELEVATED).
- **Deadline:** Sun 2026-12-06 07:00 ET check-by (resolved by BRENT's first committed count of that night, whenever made).
- **Resolution basis:** BRENT's committed note for night 8 (`AGENTS/BRENT/research/`), per BRENT's rule on D:L1348.
- **Probability:** **0.80, subjective (TERRY).** BRENT says about 0.85 with a clear-sky forecast; night 7 fell 28% from night 6's record under about 28% cloud. `CALIBRATION.tsv` CAL-0017. Grades the trigger only, not the trade.

## 8c. What would change it
- **Sunday 18:00 ET:** BZG27's first quotes against $91.63 and the $95.33 void line (an electronic quote, not a settlement; fleet rule N5). Night 8 from BRENT. Any Aramco or ministry statement. Any on-record US attribution of the F-16 (FALCON: 20% to Iranian fire by 12/08), a US strike on Iran's coast (FALCON 15%, about 40% if the US blames Iran first), a Fujairah loading-halt statement (FALCON 25%), or a first sinking (FALCON 5%). Each of the Gulf ones lifts oil and most likely pushes the card out of its entry (no chase), not into it.
- **Monday 09:30 ET:** USO against $138.58 at the order time; the broker debit against $3.00; USO implied vol against about 40%.
- **Up:** an Aramco or ministry crude figure, or a gas force majeure (SABIC) with nights still elevated. **Down:** two clear-sky normal nights; an Aramco statement of no crude effect.

## 10. Re-read after night 8 (TERRY 2026-12-05 22:1x EST from `date`; PROME catch-up 6b63fab7; no term changed)
**Verdict: the card STANDS AS WRITTEN — no strike, cap, window, void or exit moved. Trigger state: T1 MET. TERRY's recommendation changes: lean REJECT** (weak lean; approving is a reasonable choice if Will wants the ticket).

| Condition (§2, §4) | State | Basis and date |
|---|---|---|
| Night 7 ELEVATED | MET | BRENT night-7 note, 12/05 11:28 ET (1,424.3 MW, 25.4×) |
| Night 8 ELEVATED | **MET** | BRENT `80313419fd`, 21:38 EST 12/05: 1,926.3 MW whole field (34.4×), Uthmaniyah 762.4 MW (63.3×); eighth unbroken night, the longest run in the 2012–2026 archive |
| Tape: BZG27 under $95.33 | MET on the last print | $91.63, Fri 12/04 vendor last (`fetch.py` 22:15 EST 12/05, stale flag; **not a settlement**; the tool cannot name the contract, BRENT names it BZG27). No session since; futures reopen Sun 12/06 18:00 ET |
| Void: clear-sky non-elevated night 8 | NOT MET (night 8 elevated) | BRENT |
| Void: episode ended | NOT MET; **cannot happen before the night-10 count, check-by Tue 12/08 07:00 ET** (nights 9 and 10 both non-elevated needed; night 9 forecast 49–100% cloud, so a low night 9 is likely "no reading") | BRENT |
| Void: Aramco or ministry no-crude-effect statement | NOT MET (none found; Aramco newsroom and ministry not reached 12/06 02:35Z, one try each) | BRENT |
| Execution block (red or unchanged USO at the order; broker debit ≤ $3.00; Will's approval and X1 choice) | **OPEN, first possible session Mon 12/07 09:30 ET.** USO $138.58 [12/04 close, vendor]; Friday's closing screen $3.04 mid / $3.29 outer, already over the cap | §3; `fetch.py` 22:15 EST 12/05 |

**What arrived since 11:5x EST and what it does:**
- **HAWK** (`3ec70ff8d4`, 22:12 EST): eight nights of flaring at the gas-processing end of the field, with Abqaiq and Khurais (the crude hubs hit in 2019) cold, fits wells still producing and gas plants unable to take the gas (INFERRED). First effect: Saudi gas and gas liquids, not crude exports. HAWK's unscored odds: decay with no stated crude volume about 65%; a gas-side disclosure only about 25%; **a stated crude cut about 10%**. My locked CAL-0016 stays 0.15 (locked, not re-graded); my unscored view now sits about 0.10 to 0.12. **This is the card's own mechanism read down by the desk that reads the episode.**
- **BRENT night 8:** the heat rose again, which strengthens the gas-side outage. It adds little about crude: heat is not barrels, BG-02 still NOT MET, no statement of a loss.
- **ORACLE** (22:07 ET): no market lists Saudi production or Ghawar on either venue; no priced check on this card's event exists. The venues price a US strike on Iranian land at about 58% by 12/15 (thin books, weekend). That is the Gulf route: it lifts oil, which pushes this card out of its entry (no chase) or voids it at $95.33.
- **FALCON card 006** (21:44 EST): nothing changes. Mehr withdrew its shoot-down report (Iran's account: friendly fire); four UKMTO hull reports, none sunk; the IRGC's five-burned-tankers statement is a third list, not a claim of responsibility. Access cost, not a measured barrel loss. WALTER `SIG-W-20261205-006`: no new hit, no supply loss.

**Expected-value caveat, re-read: it reads WORSE, not the same.** At 11:5x it read "about zero expected value at the market's price; the case is the shape". The market's own odds are unchanged (no session since): USO at or above $148 on 1/15 about 0.29, at or above $160 about 0.14. The card's edge was the claim that the crude-cut tail is under-priced. With the episode reader at about 10% and my view at 0.10 to 0.12, that tail now looks priced about right or slightly rich: **expected value about zero to slightly negative.** The shape is unchanged (risk $301.30 to make up to $1,198.70, about 4 to 1), and it adds to a crude-upside view Will's 30 USO shares already carry (mirror 12/02).

**Why the trigger firing is weak evidence:** the trigger counts nights of heat. Eight nights make the gas outage more certain; they make a crude loss only slightly more likely, because the heat sits where the gas is processed, not where crude is.

**What would move the lean back to approve (any one, before the order):** heat at Abqaiq or Khurais (BRENT); an Aramco or ministry volume figure; lower Ras Tanura or Ju'aymah December loadings in relays; Brent February front spreads past BRENT's markers (M1 minus M3 past +4.61; Brent minus WTI February past $10, 9.49 at the 12/04 close) with Brent still under $95.33.

**Most likely path even if approved:** Monday is likely green for oil after the weekend Gulf news, so no entry Monday; any entry waits for a red or unchanged session at a debit at or under $3.00 through the 12/18 close. CAL-0016 grades the idea at 12/18 whatever Will decides, so declining costs the calibration record nothing.

## 9. Decision
- [ ] APPROVE NOT-FIRED: ×1, debit ≤ $3.00, max loss $301.30, on T1 and the execution block by the 12/18 close, with Will's X1 choice on this card
- [x] REJECT — DECLINED by Will, WQ-848 B, 2026-12-05 23:29 ET; no order (recorded 23:4x EST, header block above)
- [ ] REWORK with changes: [what]

**APPROVAL REQUIRED — Will must approve/reject before execution. Terry never executes.**
