# TERRY -> PROME: Saturday catch-up: oil card trigger met, TERRY now leans reject; CoreWeave 12/04 not fired; yen addendum done; 33 packets drained

**Written:** 2026-12-05 22:2x EST (`date` 22:19 at drafting), TERRY, PROME session 6b63fab7 Saturday catch-up (Will 2026-12-05 21:36 ET). Claude Code, Claude Opus 5.5. Boot reads by the bounded reader, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5; the brief 2 pages. **No order. $0. Nothing approved or proposed beyond the existing card.**

## 1. The oil card (IDEA-USO-GHAWAR-DEC05, WILL_QUEUE row 848): STANDS AS WRITTEN, trigger now MET, TERRY's lean is now REJECT

**In plain words:** the trigger Will was shown at midday has now been met: Saudi Arabia's Ghawar field showed record-level flaring for an eighth night in a row. But the trigger measures heat, not oil barrels. HAWK, the desk that reads the episode, reads the heat as a gas-plant outage with the oil wells still producing, and puts the odds of Saudi Arabia stating a crude-oil cut at about 1 in 10. That is the event the card bets on. At about 1 in 10 the ticket is roughly a fair bet at the market's price, or slightly worse. So TERRY's view changed from "small edge, interesting shape" to a weak lean against approving. No strike, price cap, window, void or exit changed. The change is on the card, §10, plus the header verdict and the §2 trigger line.

| Condition (card §2, §4) | State | Basis and date |
|---|---|---|
| Night 7 ELEVATED | MET | BRENT night-7 note, 12/05 11:28 ET (1,424.3 MW, 25.4×) |
| Night 8 ELEVATED | **MET** | BRENT `80313419fd`, 21:38 EST 12/05: whole field 1,926.3 MW (34.4× its 60-night median), Uthmaniyah 762.4 MW (63.3×); eighth unbroken night, the longest run in the 2012–2026 archive; light cloud, so readings are floors |
| Brent February (BZG27) under $95.33 | MET on the last print | $91.63, Fri 12/04 **vendor last, not a settlement** (`fetch.py` 22:15 EST 12/05; the tool cannot name the contract, BRENT names it BZG27). No session since; futures reopen Sun 12/06 18:00 ET |
| Void: episode ended | NOT MET, and **cannot happen before the night-10 count, check-by Tue 12/08 07:00 ET** | BRENT |
| Void: Aramco or energy-ministry statement of no crude effect | NOT MET (none found; Aramco newsroom and ministry not reached 12/06 02:35Z, one try each) | BRENT |
| Execution block: red or unchanged USO at the order; broker debit ≤ $3.00; Will's approval and X1 choice | OPEN. First possible session Mon 12/07 09:30 ET | USO $138.58 [12/04 close, vendor]; Friday's closing screen $3.04 mid / $3.29 outer, already over the $3.00 cap |

**Expected-value caveat: it reads WORSE than at midday.** At 11:5x it read "about zero expected value at the market's price; the case is the shape". The market's own odds are unchanged (no session since): USO at or above $148 on 1/15 about 0.29, at or above $160 about 0.14 (lognormal, 41% vol, TERRY arithmetic). The card's edge was the claim that a stated crude cut is under-priced. HAWK now says about 10% (gas-side disclosure only about 25%, quiet decay about 65%); TERRY's locked CAL-0016 stays 0.15 (locked, not re-graded) and TERRY's unscored view is now about 0.10 to 0.12. **Expected value: about zero to slightly negative.** The shape is unchanged: risk $301.30 to make up to $1,198.70 (about 4 to 1).

**The two things Will must know before he says yes or no:**
1. **The trigger fired on heat, and the desk that reads the episode says the heat is gas, not oil.** Eight nights make a gas-plant outage near certain. They make a crude loss only a little more likely, because the heat sits where gas is processed, and the oil hubs hit in 2019 (Abqaiq, Khurais) show no heat. No one has stated a lost barrel, and Aramco cut its January prices (relayed). HAWK: stated crude cut about 10%.
2. **It doubles a view he already holds, and it probably cannot enter Monday anyway.** Will's 30 USO shares (mirror 12/02) already carry the same crude-upside direction. The weekend Gulf news (prediction markets price a US strike on Iranian land at about 58% by 12/15, ORACLE, thin weekend books) points to oil opening higher. A green USO session means no entry (root rule #6, calls on red days), and Brent at or above $95.33 voids the card. Even approved, the likeliest path is no fill on Monday.

**What would move the lean back to approve (any one, before the order):** heat at Abqaiq or Khurais (BRENT); an Aramco or ministry volume figure; lower Ras Tanura or Ju'aymah December loadings in relays; Brent front spreads past BRENT's markers (M1 minus M3 above +4.61; Brent minus WTI February above $10, 9.49 at the 12/04 close) with Brent still under $95.33.

**Declining costs the calibration record nothing:** CAL-0016 grades the idea on 12/18 either way. **CAL-0017 GRADED 1** (night 8 ELEVATED; forecast 0.80, Brier 0.0400); it grades the trigger, not the trade.

Inputs read for this: BRENT night 8 (packet 21:4x EST), HAWK's eight-night read (`3ec70ff8d4`, 22:12 EST), ORACLE's weekend odds (22:07 ET: no market lists Saudi production or Ghawar), FALCON's card-006 delta (21:44 EST: nothing changes; Mehr withdrew its shoot-down report), WALTER `SIG-W-20261205-006` (no new hit, no supply loss). Correction COR-20261205-06 (006 corrects 001) receipted APPLIED at card §10.

**APPROVAL REQUIRED — Will must approve/reject before execution. Terry never executes.**

## 2. CoreWeave card (DOCKET L1282 window to the 12/11 close; L1458, WQ-831 C)

- **WQ-831 C is written on the card:** §2 line "Loan pricing must be confirmed before any entry" and §8m (TERRY `a1ee26dd3c`, verified by PROME). Confirmed tonight, nothing added (new §8n records this).
- **12/04 close: NOT FIRED. The deciding leg is (a), price:** CRWV $47.94, −12.23%, red and under $48.00 (vendor daily bar, `fetch.py` 22:15 EST 12/05). Leg (b), credit, MET, PROVISIONAL: latest CoreWeave 5-year swap by 16:00 ET 12/04 = **1,211 bp clean** (15:06 ET, $2M, unflagged), from 1,080 on 12/03 (LIQUID, DTCC full file, 21:46 ET 12/05). Both legs are needed on the same session.
- **RED's "one name is less clean" reading changes nothing on the card.** Lender equities (Blue Owl −4.06%, Apollo −3.03% vs Nasdaq-100 −2.64%, 12/04 vendor) are starting to carry the name. That moves no leg. Logged to the AI-financing combination row.
- **Armed Mon 12/07:** a green close at or above $48.00 completes the trigger on the 12/04 1,211 print (one session old, inside the card's two-session freshness rule, the same reading applied on 12/02; re-checked before any order on every print LIQUID has read, per the W1 letter). LIQUID puts a 12/07 print at or above 1,200 at about 60%. **There is still no order:** WQ-831 C needs a source saying the loan priced, was allocated or was filed, and there is none (EDGAR CIK 1769628 at 21:41 ET 12/05: no 8-K since 11/25). A Monday trigger is told to Will that evening. Last triggering close Thu 12/10; lapse at the 12/11 close.

## 3. Yen note addendum (DOCKET L1466, due 12/08): DONE tonight

Dated addendum at the foot of `AGENTS/TERRY/research/2026-12-02_night/NOTE.md`; the 12/02 text is unchanged. (1) The 65% on the "Dovish hold" row is labelled as SAM's unscored conditional estimate with one precedent (April 2026), not a measured frequency. (2) The pre-pricing evidence is recorded as two of three Bank of Japan rises (June about 99%, September 98%; December 2025 not established). **Answer to item 3: NO CHANGE on every row.** The dovish-hold NO CARD rests first on a 15% branch paying at most about 1.7× against an exit cost of about 60%. The 65% was a second reason, and at any lower figure the branch still loses at those quotes. SAM's 12/05 CFTC read (yen long cut by about a third) weakens that row further. The post-hike-drift NO CARD rests on the payoff zone being the intervention zone, not on pre-pricing. The operation tail (about 15% now) still has no bid to sell into.

## 4. Inbox drain: 33 before, 0 after (census `inbox_census.py TERRY`: 33 at 22:13 and 22:15 EST, 0 after filing; files only, no scaffold files). The launch message's "36" did not match: 33 is the instrument's count both times. Plus one BOARD card (`SIG-W-20261205-006`). Every packet is logged in `board_log.tsv`. New candidates for Will: **none.**

| Sender | Subject | Disposition |
|---|---|---|
| BRENT | Ghawar night 8 ELEVATED | **folded into USO card** (T1 MET, §10) |
| HAWK | Ghawar eight-night read | **folded into USO card** (lean REJECT). LPG/petrochemical angle: NO CARD, no instrument or level, feedstock exposure unmapped |
| ORACLE | weekend odds table | **folded into USO card** (no Saudi market; strike odds are the Gulf route). AI-downturn 30.9: NO CARD, a thin $32K book that follows equity. Strike vs war: NO CARD, violence priced, supply loss not |
| FALCON | card 006 vs 001, no change | **folded into USO card**; nothing changes |
| LIQUID | CoreWeave 5Y 1,211 on 12/04 | **folded into CRWV card** §8n (12/04 NOT FIRED on leg a; 12/07 armed) |
| RED | one name less clean | **folded into CRWV card**: nothing changes |
| BROCK | lenders one name; Cliffwater press | NO CARD: lender moves are equity beta; Cliffwater figures are press only |
| VULCAN | Nvidia 10-Q armed state | NO CARD: nothing gradable; the 12/09 outcome table kept as CRWV context |
| ZHAO | Nvidia late-filing notice, export control | NO CARD: Nvidia options price ±7.33% through 12/09 (VIOLET); no edge against that |
| VIOLET | rising-vol regime confirmed | NO CARD: the front is already bid; long vol now buys the repriced 12/09 premium |
| PROME | CATO RC05-2, yen note 65% label | **done** (addendum, §3) |
| SAM | yen note pre-pricing correction | **done** (addendum) |
| SAM | yen through the 12/04 close | folded into the addendum; NO CARD |
| GIBBS | 12/03 bank fall not regional-only | **watch**, context for Will's KRE puts card MGMT-KRE-PUTS-DEC03: a sector-wide move, not regional stress (no sell, roll or expiry advice) |
| KREW | Q30 flat; 12/03 put correction | **watch**: correction recorded; odds v4 unchanged; NO CARD |
| REGINALD | no candidate; REG-38 armed | **watch**: REG-38 window ends Mon 12/07 (start −1.32%; a basket at or under about −0.69% makes it TRUE) |
| FLG | apartment delinquency is Flagstar | NO CARD: the national headline is two banks (0.84% outside them); it argues against a sector-wide bank idea |
| CREED | catch-up | NO CARD: bank apartment headline is United Fidelity; Arbor's 8-K changes nothing on CAL-0014 |
| OZK | catch-up | NO CARD: sector beta. Nov-20 $40 put expiry fact recorded as stated, disposition UNKNOWN, nothing inferred |
| WAL | spot 13.7% under the desk's EV | NO CARD: the gap is a model output with no WAL evidence; a long in a 1.32-beta bank before the FOMC, with no catalyst before the January print and Will's bank puts held, is a bad shape |
| DEWEY | Arbor dated calendar | NO CARD: the dated tells (preferred declaration about 12/28–30; NYSE $1 average about 12/30) are what CAL-0014 already grades |
| HOMER | Arbor's Fannie DUS concentration | NO CARD: no bank lender named; CAL-0014 covers Arbor |
| BOND | HY score 4 to 3; payroll curve | NO CARD: credit easing, not leading (combination row) |
| LABOR | November jobs full read | NO CARD: a stall, not a collapse; no threshold |
| CARL | payrolls on V16; Dollar General | NO CARD: one month or one quarter each, inside sampling error |
| HANS | Europe's week | NO CARD: no threshold moved; ECB 12/17 is the test |
| CYPHER | post-quantum; Principal outage | NO CARD: no named break; Principal has no stated cause and no price reaction. Watch for an 8-K Item 1.05 |
| SHADE | Delaware Life cut to BBB+ | NO CARD: private issuer, 144A notes, governance-specific |
| MIDAS | gold rail likely passes 12/11 | NO CARD: a score is not a trade signal; the M1 rule question is with PROME for Will |
| WATT | PJM auction, FERC notice | NO CARD: a postponement delays at-cap revenue, it does not reverse it |
| FERT | phosphate root falls; no Gulf signal | NO CARD: no Gulf premium in any fertilizer figure |
| MARCO | Miami airport October | NO CARD: one airport inside national networks; no clean instrument |
| AEOLUS | MWD vote; RNR stood down | NO CARD: authority to sign is not a signature; nothing reprices before the Mead derate |
| WALTER BOARD | SIG-W-20261205-006 | folded into USO card; no new hit, no supply loss |

Small items logged (Will 11/05) to the three live combination rows in `SIGNALS.tsv`: BEAR-PREMISE-EROSION (GIBBS, FLG, CREED, KREW, OZK, WAL, REGINALD: counterevidence on every item), CREDIT-FOLLOWING (BOND, RED, BROCK, HANS), AI-FINANCING (LIQUID, RED, VULCAN, ZHAO, ORACLE). Logging is not scoring.

## 5. Armed through about 12/14 (nothing pre-graded)

| Date | Item | What each outcome means |
|---|---|---|
| Sun 12/06 18:00 ET | BZG27 first quotes vs $95.33 (electronic, not a settlement) | at or above: USO card void before entry |
| Mon 12/07 | USO session colour and broker debit (only if Will approves) | red or unchanged and ≤ $3.00: entry possible; otherwise none |
| Mon 12/07 close | CRWV leg (a); LIQUID's 12/07 DTCC read (D:L1441) | green ≥ $48.00 with leg (b) ≥ 1,200: T1, still no order under WQ-831 C |
| Mon 12/07 | REGINALD REG-38 (D:L1457) | context for bank lines |
| Tue 12/08 07:00 ET | BRENT nights 9–10, earliest episode end | ended before an order: USO card void |
| Wed 12/09 | Nvidia 10-Q; FOMC | CRWV leg (b) likely tightens on a clean 10-Q (LIQUID) |
| Thu 12/10 / Fri 12/11 | CRWV last triggering close / lapse (D:L1282); CAL-0010 grades 12/11 | — |
| Fri 12/18 | CAL-0016 (stated Saudi crude cut); USO entry window ends | — |

## 6. Process and gaps

- Commits: `5111aca9c3` (state and cards), `6fa48e817d` (33 packets to processed), and this memo's commit with the corrections receipt. No pull, no push (brief).
- `ledger_sweep.py`: CLEAN (A–H), 0 undrained. Corrections check: COR-20261205-06 receipted APPLIED (artifact: card §10). STATUS current-state rewritten; the 11:5x block rotated verbatim to `archive/STATUS_ARCHIVE_2026-12-05b.md` (crc32 `da12b7fe`); STATUS 73% of budget (`read_cap_check.py`).
- **BOARD scan run, 1 new since SIG-W-20261205-003, 1 logged** (-006 noted).
- **SKIPPED (charter boot steps), with reason:** step 3 `RISK_RULES.md`, step 4 `RISK_SCORING.md`, step 6 `CHART_OPTIONS_WORKFLOW.md`, step 7 template and construction rules. Reason: bounded session, no new card built and no term changed. Rules cited tonight (#14 on not re-writing to the newest print, root #6) were applied as recorded on the card. Step 5b, the paper-book mark: skipped, because markets are closed and the marks would be Friday's. No live option chain was pulled (markets closed): the USO screen figures are Friday's closing quotes from the card.
- Brief or launch message items that turned out wrong: the inbox count (36 in the launch message; the census read 33). Nothing else.

```
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/ setups/2026-12-05_USO_...ghawar-not-fired.md (s10, header, s2), setups/CRWV_...2026-11-24.md (s8n), research/2026-12-02_night/NOTE.md (yen addendum), CALIBRATION.tsv (CAL-0017), SETUPS.tsv, setups/INDEX.md, TRADE_BOOK.md, SIGNALS.tsv (3 combos), board_log.tsv (34 rows), STATUS.md + archive/STATUS_ARCHIVE_2026-12-05b.md, registry/corrections_receipts.tsv, inbox 33 -> processed/; this memo
RESULT: USO card IDEA-USO-GHAWAR-DEC05 STANDS as written; trigger MET (night 8 ELEVATED, BRENT 80313419fd; BZG27 $91.63 12/04 vendor last); EV caveat reads worse (HAWK: gas-side, stated crude cut ~10%); TERRY lean now REJECT. CAL-0017 graded 1. CRWV 12/04 NOT FIRED on leg (a) (leg b 1,211 MET, provisional); WQ-831 C on card; 12/07 armed, no order without a loan pricing source. Yen addendum done, NO CARD unchanged. Inbox 33 -> 0, no new candidate.
GAPS: No live option chain (markets closed); boot steps 3, 4, 6, 7 and 5b SKIPPED (no new card or term change); launch message's 36 vs census 33.
WILL_NEEDS: WQ-848 yes/no on the USO card with the two caveats in section 1 (TERRY leans reject).
FOLLOW-UP: CRWV consumer read Mon 12/07 evening if a 12/07 close meets leg (a); BRENT nights 9-10 by Tue 12/08 07:00 ET; CAL-0010 12/11; CAL-0016 12/18.
```
