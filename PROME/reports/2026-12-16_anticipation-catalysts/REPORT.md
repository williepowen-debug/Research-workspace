**Filed 2026-12-16 15:45 ET (`date`) by PROME session prome-20e.** A read-only researcher on Opus (label catalyst-sample-20e), commissioned on Will's pasted request of 15:29 ET 12/16 (prompt clock) to review how research desks and TERRY handle the gap between when a problem materializes and when investors may begin to price it. Its text follows unedited. PROME read sections 1 to F whole and did not re-code the 253-row table; the yes/no coding is one reader's judgment, as the report says. PROME's recommendation built on it: `PROME/proposals/2026-12-16_wq935-anticipation-catalysts-PROPOSAL.md`.

---

# Do desk hand-offs to TERRY separate "when the problem materializes" from "when the market may start pricing it"?

Read-only sample, written 2026-12-16 15:43 EST. Labels: **VERIFIED** = read at the file; **INFERRED**; **UNKNOWN**. No recommendations.

## Answer
- **Dates: yes, mostly.** 123 of the 148 findings that name an endpoint (83%) also name a dated event or window other than the report where the endpoint prints. For 67 of the 148 (45%) it is specific to a company or borrower; for the rest it is a public calendar date (Fed, CPI, auctions, OPEC) or an undated window.
- **The distinction itself: rarely.** 20 of 148 (13.5%) say explicitly that prices could move at a different time from the reported numbers. GIBBS wrote 6 of those 20.
- **TERRY's side: it answers almost everything, and seldom uses such a date.** An answer was located for 252 of 253 packets. A catalyst date chose or priced a horizon or expiry for 33 of 253 (13%), and those 33 cover about 12 separate ideas. Only three of those ideas (Disney, Fermi, Arbor) priced a company's path ahead of its endpoint; the rest key to public events or scheduled reports.
- **No rule today requires it.** The hand-off rule asks for a horizon, not for intermediate catalysts. TERRY's card gate asks "What forces repricing before time stop?", but only for a proposed card.

## How the sample was built
- `AGENTS/TERRY/inbox/processed/` holds 426 files dated 12/01 to 12/16, far above the 60 to 100 expected. I excluded images, rulings, DAEDALUS tooling, QUBE chart captures and PROME administrative packets (a filename filter), leaving 366.
- As instructed: every packet from 12/08 on (196), plus every third one before it (57 of 170). **Total 253.**
- Class: F = research finding (188); V = instrument or market view (41); X = correction or admin (16); G = card-trigger read (8). The question concerns F rows that name an endpoint (148), so read that column first.
- Column A: **C** = company- or borrower-specific dated event; **S** = scheduled public data, policy or auction date; **W** = undated-event window. These count as yes. **R** = the only date is the report where the endpoint itself prints; **N** = no date. These count as no.
- Separates: **Y** = explicit; **P** = says priced or not priced, without timing; **N** = neither.
- **Limits.** One reader, no second rater. Ids 83 to 253 were read in trimmed text, so a date or sentence in a cut passage may be missed. I did not test that every C, S or W date falls before the endpoint; some payment and court dates are the endpoint or follow it. Read 83% and 45% as upper figures. The PROME filter removed at least one mixed packet, the 12/12 one that carried the Flagstar options lead (section F). Some answers are recorded only in a TERRY status block or the commit that filed the packet.

## A. Counts (VERIFIED from the table at the end, subject to the limits above)
| Column | All 253 | Findings only (188) | Findings naming an endpoint (148) |
|---|---|---|---|
| Names the endpoint M | 151 of 253 (59.7%) | 148 of 188 (78.7%) | 148 of 148 (100.0%) |
| Names a dated or windowed event other than the report where the endpoint prints (C, S or W) | 188 of 253 (74.3%) | 158 of 188 (84.0%) | 123 of 148 (83.1%) |
| of which: a company- or borrower-specific one (C) | 79 of 253 (31.2%) | 75 of 188 (39.9%) | 67 of 148 (45.3%) |
| Separates "when it shows up" from "when the market may price it", explicit | 22 of 253 (8.7%) | 22 of 188 (11.7%) | 20 of 148 (13.5%) |
| same, counting partial statements ("priced / not priced", no timing) | 68 of 253 (26.9%) | 67 of 188 (35.6%) | 65 of 148 (43.9%) |
| Both a company-specific dated event and an explicit separation | 14 of 253 (5.5%) | 14 of 188 (7.4%) | 12 of 148 (8.1%) |
| TERRY's answer used a catalyst date to choose or price a horizon or expiry | 33 of 253 (13.0%) | 26 of 188 (13.8%) | 16 of 148 (10.8%) |
| TERRY's answer cited any dated event (floor; includes the row above) | 82 of 253 (32.4%) | 68 of 188 (36.2%) | 54 of 148 (36.5%) |

| Answer | All 253 | 148 findings naming an endpoint |
|---|---|---|
| NO CARD with a reason | 189 of 253 (74.7%) | 131 of 148 (88.5%) |
| Built or folded into a card (all not-fired, conditional, approved-unfilled or void) | 44 of 253 (17.4%) | 10 of 148 (6.8%) |
| Worth-a-look row | 10 of 253 (4.0%) | 6 of 148 (4.1%) |
| Noted or recorded, no card decision | 9 of 253 (3.6%) | 1 of 148 (0.7%) |
| None found | 1 of 253 (0.4%) | 0 of 148 (0.0%) |

Every one of the 33 "used a date" rows maps to one of about 12 ideas: the January Fed contract (11 packets), Disney (6), Nvidia's 10-Q (4: ids 53, 57, 97, 126), the KRE follow-through card (2), Arbor (2), and one packet each for the QQQ card, Oracle, Fermi/Applied Digital, the yen into the BOJ, the yen after the BOJ, Fed-day straddles (two packets, ids 16 and 36) and the CoreWeave card.

## B. Best examples (all VERIFIED)
1. **Disney, 12/15 to 12/16: the only full case.** PROME's packet states the request: "He is asking for an anticipatory position, not confirmation in reported numbers" (`AGENTS/TERRY/inbox/processed/2026-12-15_from-PROME_disney-idea-correction-and-wills-framing.md:9`). TERRY separates the endpoint ("First report likely to show damage: about May 2027", `AGENTS/TERRY/research/2026-12-16_disney-assessment/NOTE.md:40`) from earlier triggers: deeper 2027 park offers, "a named ESPN distributor and its expiry date", or estimates under $7.62 (line 45). It then prices being early at the film, the February report and May ("time costs about $24", lines 64 to 66). It rejects February as "Keyed to an estimated report date and the quarter least likely to show damage: PASS" (line 80). Result: `LOOK-DIS-SEP27-PS-DEC16`, WAIT.
2. **Fermi, 12/08.** DEWEY gave "12/18/2026 (Hillcore documents), 12/31/2026 … and 2/10/2027 (turbine-loan default …)" (`…/2026-12-08_from-DEWEY_ai-debt-marks-tradeability.md:6`). TERRY: "The Feb-19 expiry does cover the 2/10 default date, a good fit. But no desk gives odds for either date" (`AGENTS/TERRY/research/2026-12-08_trade-angles/NOTE.md`, angle H). NO CARD until after 12/18.
3. **Arbor Realty, 12/03.** DEWEY: "the next declaration is due around Dec 28–30 (inferred); a missed declaration then would be the first sign of deferral" (`…/2026-12-03_from-DEWEY_arbor-addendum-preferred-maturities.md:5`). TERRY locked 0.55 on that event (CAL-0014, declared by 12/31) and priced the preferred on both outcomes (`AGENTS/TERRY/setups/WORTH_A_LOOK.md`, "Considered and left off"). No card.
4. **CoreWeave's loan, 12/01.** The loan pricing date set the entry timing: "do not order on 12/02; wait for the loan to price (12/03–12/04)" (`AGENTS/TERRY/research/2026-12-01_morning/NOTE.md:23`). The card never fired.
5. **Eagle Bancorp and rates, 12/10: separated by the desk, not used by TERRY.** REGINALD: "Channel order: deposit cost first in reported numbers (Q4 margins), CRE refinancing first in prices …, securities marks last" (`…/2026-12-10_from-REGINALD_after-close-12-10-rate-question.md:10`). TERRY's NO CARD (12/11 drain, row 3) does not mention it.

## C. Clearest misses
| Finding | What the hand-off gave | Earlier catalyst in the next 60 days, and where the repo showed it |
|---|---|---|
| **AI lending at regional banks** (REGINALD, 12/08 16:45; DEWEY, 12/08 16:38) | REGINALD: "a data-center nonaccrual or criticized line at a Q4 release (about 1/15 to 1/23/2027 …)" (line 9). DEWEY: a covenant waiver, undated, or Q4 releases (line 8) | **VERIFIED, two.** (1) Applied Digital's $1.49B notes pricing, "about 12/11", in VULCAN's 12/08 packet (line 7); Applied Digital is one of DEWEY's borrowers. (2) The Goldman conference 12/8–9, where Truist and Fifth Third were due to present, in GIBBS's 12/05 packet (line 20). It is peer read-across only: neither is in REGINALD's six names |
| **Blackstone's BCRED fund, third prorated quarter** (BROCK, 12/04) | "the Q1-2027 tender cycle (offers about early February, letters about early March)" (line 3) | **VERIFIED.** BCRED's monthly net asset value, about 12/21, in BROCK's own 12/08 packet (line 6), which adds that it carries "totals only" |
| **Huntington breach claim, bank read** (REGINALD, 12/12) | "to Huntington's Q4 release (~mid-January 2027)"; an 8-K named, undated | **VERIFIED.** CYPHER's 12/11 packet gave "to 12/18 for the first filing window" (line 13). Both packets reached TERRY; the bank read does not carry the date |
| **Flagstar apartment delinquency** (FLG, 12/05; outside the every-third sample) | "next read is the 12/31 Call Report (public about 2/14/27) and the Q4 release (about 1/29/27)" (line 24) | **VERIFIED, weak.** JPMorgan and Citi 1/14 and U.S. Bancorp 1/15 were "CONFIRMED" in KREW's 12/03 packet (line 14), two weeks before Flagstar. The packet also omits FLG's own fact that guidance implies a $66–76M Q4 provision. It lists the rent-freeze appeal window (12/26 to 12/31) only under unknowns |
| **Popular's condo-association loans** (CORAL, 12/10) | Only Popular's Q4 release, late January. TERRY: "no dated test before Popular's Q4" | **UNKNOWN.** I found no earlier company event in what I read |

**Related pattern (VERIFIED): an earlier event without a date is dropped at TERRY's end.** SHADE wrote on 12/09 that "a rating action on xAI/SpaceX or CoreWeave would come earlier and is undated" (line 26). TERRY answered "No dated catalyst before 3/1/2027 … an APO or CRBG put held to March pays the time cost of an undated event" (12/10 drain, row 6).

**Checked and not counted as a miss:** Western Alliance (12/08, 12/12). Its only horizon is the undated Q4 print, but both packets name the near court dates and say why they carry no implication (line 21 of each).

## D. Governing sentences (VERIFIED)
**What a desk must put in a hand-off.** `PROME/COMPLETION_SPEC.md:14` (WQ-696): "a finding a desk sends for a trade assessment says, in the sender's own words, what the evidence implies, over what horizon, what would invalidate that reading, and what remains unknown; or that it supports no investment implication, and why. No ticker and no forced direction is required." The ruling record adds nothing on catalysts.

**How TERRY picks expiry or horizon**
- `AGENTS/TERRY/RISK_RULES.md:82`: "Match expiry to catalyst + confirmation lag; avoid buying too little time for slow-moving credit theses."
- `:83`: "dateable single-name catalysts (PC names: APO, ARES, ARCC) → near expiry keyed to the catalyst …; macro/index (HYG, KRE, IWM) → the Hamilton demand-destruction clock → far expiry"
- `:137` (rule 16): "Match the expiry to the view's horizon"
- `:139` (rule 18): "match the strike to the event's **measured** envelope … or take the tenor past the print."

**Catalysts and "the event the trade needs"**
- `AGENTS/TERRY/RISK_SCORING.md:26`: "Catalyst | What forces repricing before time stop? | date/event/threshold". Line 46: the Catalyst gate may not be answered "unproven".
- `RISK_RULES.md:20` (Non-Negotiable 7): "option trades need a time stop and catalyst map." Line 84: event dates come "from company IR or the 8-K, never from an agent's memory".
- `AGENTS/TERRY/TRADE_CARD_TEMPLATE.md:27, :42`: "Catalyst dates checked"; "Catalyst precondition: [event/date/confirmation requirement]". `POSITION_INTAKE.md:19`: "Upcoming catalyst(s)".
- `FORGE/PREDICTION_DISCIPLINE.md:30`: "Probability-shaped signals derived from catalyst probabilities silently inflate when transcribed as consequence probabilities". This separates a catalyst from its consequence for forecasts, not for hand-offs. Line 21 says to anchor to "the SURPRISE-vs-pricing".

**Does any rule require it?**
- **A desk naming intermediate catalysts: no.** WQ-696 requires only a horizon.
- **TERRY naming a catalyst: yes, for a proposed card only** (`RISK_SCORING.md:26`, `RISK_RULES.md:20`, the template). A NO CARD answer carries no such duty.
- **Anyone distinguishing A from M: no rule found.** `RISK_SCORING.md:26` comes closest, because "forces repricing" is a pricing question, but it does not ask for the endpoint separately. A search of TERRY's charter, risk files, card template, the prediction canon and `_NETWORK.md` for "anticipat", "before it is obvious" and "lead time" returned nothing.

## E. Calendars (classification is my judgement; entries VERIFIED)
| Calendar | Rows | Scheduled data, earnings, filings | Company-specific type A | Court, regulatory, policy | Desk's own readings or admin |
|---|---:|---:|---:|---:|---:|
| `AGENTS/REGINALD/CALENDAR.md` | 46 | 25 | 4 | 3 | 14 |
| `AGENTS/OTTO/docket/CATALYSTS.tsv` | 58 | 12 | 7 | 33 | 6 |
| `AGENTS/VULCAN/docket/CATALYSTS.tsv` | 41 | 7 | 3 | 8 | 23 |
| `AGENTS/FLG/CALENDAR.md` | 15 | 10 | 1 | 4 | 0 |
| **Total** | **160** | **54 (34%)** | **15 (9%)** | **48 (30%)** | **43 (27%)** |

- **The 15:** REGINALD: the Huntington 8-K watch, Optimum's coupon grace periods, the Valley–Bluevine deposit exit, Eagle Bancorp's dated maturity wall. OTTO: four Car-Mart relief-expiry rows, Hertz's December maturities, two auto-ABS deal windows. VULCAN: IREN's undrawn financing, Fermi's tenant deadlines, Nscale's financing close. FLG: the 2027 repricing wall, dated only "2027 (full year)".
- All of OTTO's but one are dated before 12/16. The one ahead is the January Bridgecrest deal window.
- **None of the four has a row for a rating review, an expected reserve build, a guidance reset or an insider window.** Covenant relief appears only in OTTO's Car-Mart rows.

## F. Flagstar (FLG) timeline
| Date | What was known, sent or traded (VERIFIED unless marked) |
|---|---|
| 10/23 | Q3 print. FY2026 provision guide raised from $90–140M to $160–170M (Q4 implied $66–76M); FY2027 from $100–150M to $175–225M; fourth straight EPS cut. FLG sent TERRY a NOT-FIRED packet with all of this at 08:45 ET. It states no horizon and no view on when the market would price it |
| 10/23 | TERRY: no card (red day, thin chain), but its option menu lists the dated events each expiry covers ("10-Q, Q4 print, 10-K if filed by 3/19"). Stock $10.93 at 09:55 ET. Will bought one Mar-19-2027 $10 put himself |
| 10/27 to 11/20 | Insiders buy: a director at $10.14, the CEO 47,324 shares at $10.49 (11/10), the CFO at $9.93 (11/20) |
| 11/05 | REGINALD sends the late-loan rise (multifamily 30–89 days, $233M to $392M); its decider is the 10-Q. TERRY: NO CARD |
| 11/25 to 11/29 | Rent freeze upheld. FLG's horizon is "Long": the Q2-2028 review, with the Q4 release about 1/29 as a nearer read. **It does name a near event, an appeal or stay** (re-check 1/08). TERRY, $10.75: NO CARD, "already priced since 10/1 and adds no near-term catalyst" |
| 12/05 | FLG's delinquency packet, $10.11: next reads 1/29 and 2/14; damage "shows mainly at the 2027-28 rent-roll reviews". TERRY: NO CARD |
| 12/04 to 12/11 | Stock $10.11 to $9.13, −9.6% on the week against KRE −6.3%. Cause not established |
| 12/12 | FLG to **PROME**: "The market knows something early: a Q4 reserve build, a buyback stop, or a sale of loans at a loss announced in January. FLG has no evidence of that." Same memo: "**No packet sent**" to TERRY (`AGENTS/FLG/outbox/2026-12-12_to-PROME_banking-signals-read.md:40, :46`) |
| 12/12 | PROME to TERRY, inside a packet about a script: the stock's fall, an unreadable headline about unusual option volume, a request to read the chain, and a path to FLG's memo. The reserve-build possibility is not in the packet's own text |
| 12/14 | TERRY: "Nothing bank-specific seen. 12/11: 9,523 Jan-15 $12 puts at about intrinsic …, likely a block" |
| 12/11 to 12/15 | Liberty (Mnuchin) buys 5,450,000 shares at $9.15 to $9.21, about $50.1M. Stock $9.16 on 12/15 |
| 12/16 | REGINALD reads that filing at 14:27 ET and tells FLG: "mild evidence against a near-term loss or capital surprise … It says nothing about 2027 credit". **No packet on it to TERRY found** |

- **Intermediate catalysts on the record beforehand:** the implied Q4 provision and any January guidance change (from 10/23), the rent-freeze appeal window, and large-bank prints on 1/14 to 1/15. FLG's calendar holds only the appeal window and the 1/29 release.
- **Did any hand-off to TERRY say when the market might start pricing the problem, as distinct from when it shows in reported numbers? No,** in the Flagstar packets to TERRY read for this report (10/23, 11/05, 11/07, 11/29, 12/05, 12/12). The 10/23 packet was read whole; the others at their horizon and implication sections or by search, so a stray sentence could be missed. The nearest statement, FLG's 12/12 "knows something early" line, went to PROME.
- The stock went from $10.93 (10/23, 09:55 ET) to $9.13 (12/11) while FLG's calendar summary described timing only in fundamentals: 2026-10, 2027 and 2028-Q2 (`AGENTS/FLG/CALENDAR.md:31-35`). Whether the market was pricing this problem is **UNKNOWN**; KRE fell too.

## Full table (253 rows)
Quotes are the date or phrase from the packet; unquoted text is my shorthand.

| id | Date | Sender | Subject | Class | M | A, dated | Quote or date named | Separates | TERRY's answer | Used a catalyst date for horizon or expiry |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-01 | BOND | long end move 1201 path plus overnight leg | F | Y | Y (S) | 12/4 jobs report, the 12/8 10Y-R and 12/10 30Y-R auctions | N | NO CARD | N |
| 2 | 2026-12-01 | BRENT | ghawar heat baseline no card | F | Y | N | horizon only: "this week" | N | NO CARD | N |
| 3 | 2026-12-01 | CARL | eart october tradeability | F | Y | Y (C) | no rating action is visible (KBRA page 11/29 …; re-check 12/16); Exeter files ~12/30 | N | NO CARD | N |
| 4 | 2026-12-01 | FALCON | irgc mine claim tradeability | F | Y | Y (W) | named, neutral hull record appears in the next one to three days | P | NO CARD | N |
| 5 | 2026-12-01 | HENRY | close view move repair | V | N | Y (S) | range to hold into payrolls 12/4 and the FOMC 12/9 | N | NO CARD | N |
| 6 | 2026-12-01 | HOMER | trepp mf november and fmhpi tradeability | F | N | Y (S) | Multifamily special servicing for November comes ~12/08-14 | N | NO CARD | N |
| 7 | 2026-12-01 | LIQUID | crwv 5y 1130 full file | G | N | Y (C) | Commitments due Thu 12/03 (loan pricing) | N | folded into card: CoreWeave | N |
| 8 | 2026-12-01 | OSPREY | tradeability no card | X | N | N |  | N | NO CARD | N |
| 9 | 2026-12-01 | REGINALD | bank read no candidate | F | Y | Y (C) | CSC skipped coupons: grace about 12/16 and 12/31; SOFR prints 12/02-12/04 | N | NO CARD | N |
| 10 | 2026-12-01 | VULCAN | crwv defenders tradeability | F | N | Y (C) | 12/03 17:00 ET loan commitments; about 12/11 Nasdaq-100 announcement | N | folded into card: CoreWeave | N |
| 11 | 2026-12-01 | VULCAN | openai round downsized | F | Y | Y (C) | Oracle's 10-Q (~12/15) for any change in OpenAI-linked commitments | N | folded into card: CoreWeave | N |
| 12 | 2026-12-02 | BOND | acm credit follow up no card stands | F | N | Y (S) | 12/8 10Y-R or the 12/10 30Y-R | N | NO CARD | N |
| 13 | 2026-12-02 | DEWEY | loan level test result | X | N | N |  | N | NO CARD | N |
| 14 | 2026-12-02 | FALCON | saudi hodeidah red sea retaliation tradeability | F | Y | Y (W) | 3 to 7 days for retaliation, 12/03 to 12/09 | N | NO CARD | N |
| 15 | 2026-12-02 | HENRY | close cell A view 50 5 10 35 | V | N | Y (S) | payrolls on Fri 12/4 | N | NO CARD | N |
| 16 | 2026-12-02 | KREW | SET3 findings tradeability read | F | N | Y (S) | Wed 12/09 Fed; JPMorgan EXPECTED 2027-01-12 to 01-15 | N | NO CARD | Y: "a straddle into 12/09 is paying up" |
| 17 | 2026-12-02 | LIQUID | crwv 5y 1201 full file | G | N | N |  | N | folded into card: CoreWeave | N |
| 18 | 2026-12-02 | OSPREY | tradeability november runs collapse | F | Y | N | horizon only: "December" | N | conditional NOT-FIRED terms written (Russian fuel) | N |
| 19 | 2026-12-02 | QUBE | set2 findings for tradeability | F | N | N |  | N | NO CARD | N |
| 20 | 2026-12-02 | SAM | yen 161 katayama boj 95 | F | Y | Y (S) | BOJ to 12/18; "a Nikkei/Jiji pre-meeting leak (hike odds ~95%, removing the hold tail)" | Y | NO CARD | Y: Dec-18 and Jan-15 FXY strikes priced on BOJ 12/18 |
| 21 | 2026-12-02 | WATT | bra delay complaint el27 21 no card | F | Y | Y (S) | bidding December 9 to 15, results December 22 | N | NO CARD | N |
| 22 | 2026-12-03 | DEWEY | arbor addendum preferred maturities | F | Y | Y (C) | next declaration is due around Dec 28-30 (inferred); a missed declaration then would be the first sign of deferral | N | NO CARD | Y: preferred priced on the "late-December declaration"; CAL-0014 to 12/31 |
| 23 | 2026-12-03 | DEWEY | kre published technical views | X | N | N |  | N | none found (filed in commit 1b8f5a24f8) | N |
| 24 | 2026-12-03 | KREW | CORRECTION 68.32 reclaim figure | X | N | N |  | N | folded into card: KRE held puts | N |
| 25 | 2026-12-03 | KREW | SET5 and intraday break | V | N | Y (S) | JPMorgan and Citi Thu 1/14 and U.S. Bancorp Fri 1/15 CONFIRMED | N | folded into card: KRE held puts | N |
| 26 | 2026-12-03 | KREW | history figures for KRE puts card rules | V | N | N |  | N | folded into card: KRE held puts | N |
| 27 | 2026-12-03 | KREW | view changed after 12 03 close | V | N | Y (S) | Payrolls Fri 12/04 | N | folded into card: KRE held puts | N |
| 28 | 2026-12-03 | LIQUID | crwv loan terms sofr300 9875 | G | N | Y (C) | A primary confirmation, or a final print different from these (loan pricing, same day) | N | folded into card: CoreWeave | N |
| 29 | 2026-12-03 | PROME | dewey arbor reader note | F | Y | Y (C) | next declaration due about December 28 to 30 by the pattern | N | NO CARD | Y: preferred priced on the "late-December declaration"; CAL-0014 to 12/31 |
| 30 | 2026-12-03 | QUBE | Q14 high vol rebound retests low | F | N | N |  | N | worth-a-look row (existing): QQQ re-test | N |
| 31 | 2026-12-03 | QUBE | reconstitution preview info | F | N | Y (S) | 12/11 announcement, 12/21 effective | N | NO CARD | N |
| 32 | 2026-12-03 | REGINALD | 1630 reads no invalidator REG 38 | F | Y | Y (S) | 12/04 payrolls and the 12/09 FOMC; 12/04 H.8 | P | folded into card: KRE held puts | N |
| 33 | 2026-12-03 | VIOLET | vix second leg odds | F | N | Y (S) | payrolls 12/04, FOMC 12/09, CPI 12/10 | N | worth-a-look row: VIX Feb call spread | N |
| 34 | 2026-12-03 | VULCAN | who pays map v1 tradeability | F | Y | Y (C) | The first test is CoreWeave's Meta-backed loan print, today or tomorrow; "refinances wider before the payers feel anything" | Y | NO CARD | N |
| 35 | 2026-12-04 | BROCK | bcred q4 r2 fired tradeability | F | Y | N (R) | Q1-2027 tender cycle (offers about early February, letters about early March) | N | NO CARD | N |
| 36 | 2026-12-04 | HENRY | ai led close cell c view remark | V | Y | Y (C) | 10-Q by Wed 12/9, the FOMC day | N | NO CARD | Y: "the long-premium answer to two same-day binaries is an event straddle" |
| 37 | 2026-12-04 | KREW | put positions Q28 Q30 context | V | N | N |  | N | NO CARD | N |
| 38 | 2026-12-04 | MARCO | november cps no candidate | F | N | Y (S) | December (2027-01-08) or Jan-Feb 2027 prints | N | NO CARD | N |
| 39 | 2026-12-04 | PROME | krew short interest context tradeability | V | N | N |  | N | NO CARD | N |
| 40 | 2026-12-04 | RED | net bear 69 to 68 payrolls | V | N | Y (S) | the 12/10 CPI | N | noted, no card decision owed | N |
| 41 | 2026-12-04 | REGINALD | day2 no bank credit payroll rates | F | Y | Y (S) | 12/09 FOMC; tonight's H.8 | P | NO CARD | N |
| 42 | 2026-12-05 | AEOLUS | mwd conditional authority and rnr stood down | F | Y | Y (C) | 12/08 vote; January 2027 board terms; mid-December 24-Month Study; "no contract that reprices before the derate" | Y | NO CARD | N |
| 43 | 2026-12-05 | BRENT | ghawar night8 elevated | G | Y | Y (W) | night-10 count, check-by Tue 12/08 07:00 ET | N | folded into card: USO Ghawar | N |
| 44 | 2026-12-05 | CYPHER | pqc followups and principal outage tradeability | F | Y | Y (S) | 12/10 post-quantum look and the reported 12/10 Treasury regulator meeting | N | NO CARD | N |
| 45 | 2026-12-05 | FALCON | fujairah anchorage f16 tradeability | F | Y | Y (W) | event odds to 12/08; Sun 12/06 18:00 ET futures reopen; 12/07 fleet tracker | N | NO CARD | N |
| 46 | 2026-12-05 | GIBBS | dec3 bank fall not regional only | F | Y | Y (C) | Goldman conference (12/8-9, where JPMorgan, Bank of America, Truist, Schwab, Fifth Third present); H.4.1 12/10, H.8 12/18 | P | noted, no card decision owed | N |
| 47 | 2026-12-05 | HOMER | arbor fannie dus concentration | F | Y | Y (C) | preferred dividend declared ~12/28-30, "the next dated test"; Fannie prints ~12/22-30 | N | NO CARD | N |
| 48 | 2026-12-05 | LIQUID | crwv 5y 1204 rewiden 1211 | G | Y | Y (C) | the loan's closing 8-K; Nvidia 10-Q by 12/09 | N | folded into card: CoreWeave | N |
| 49 | 2026-12-05 | NEXUS | effective count five clusters | F | N | Y (C) | named-lender tests about 12/28-12/30; 12/09 10-Q, FOMC | N | NO CARD | N |
| 50 | 2026-12-05 | RED | one name less clean no card change | F | Y | Y (C) | Nvidia's 10-Q (due Wed 12/09); "the equity of AI lenders is starting to carry it" | P | folded into card: CoreWeave | N |
| 51 | 2026-12-05 | SAM | yen through 1204 close | F | Y | Y (S) | 12/18 BOJ; "the MOF monthly total ~12/30 confirms or denies an operation"; ladder of official wording | P | NO CARD | N |
| 52 | 2026-12-05 | VULCAN | saturday nvda 10q armed state | F | Y | Y (C) | 12/09 10-Q outcomes table; Oracle's 10-Q, about 12/15 | N | NO CARD | N |
| 53 | 2026-12-05 | ZHAO | nvidia nt10q export control read | F | Y | Y (C) | 12/09 (10-Q), 12/14 (senators' reply date), 2027-01-10 (BIS stay) | N | NO CARD | Y: "Nvidia options price ±7.33% through 12/09" |
| 54 | 2026-12-07 | BROCK | cabo 12 9 deal deadline 12 15 payment date | F | Y | Y (C) | court deal deadline Wed 12/9 and a coupon payment date Tue 12/15 | N | NO CARD | N |
| 55 | 2026-12-07 | HENRY | hy widened on the ai day correction | V | N | Y (S) | 12/9 close (FOMC, Nvidia 10-Q), CPI 12/10 | N | NO CARD | N |
| 56 | 2026-12-07 | ORACLE | monday odds read | F | Y | Y (C) | Nvidia 10-Q, due by 12/9; "the December hike is fully priced" | P | NO CARD | N |
| 57 | 2026-12-07 | VIOLET | nvda implied move monday open | F | N | Y (C) | 12/09 10-Q deadline; "the market paid out part of the filing risk through Nvidia's price and kept the premium for 12/09 to 12/11" | Y | NO CARD | Y: Dec-11 straddle priced on the 12/09 10-Q |
| 58 | 2026-12-08 | BOND | 10y reopening clean no investment implication | F | N | Y (S) | 30Y reopening Thu 12/10, FOMC Wed 12/09 | N | NO CARD | N |
| 59 | 2026-12-08 | BROCK | ai lenders who marks first | F | Y | Y (C) | first FORCED line-item mark … OBDC's 10-K, about 2/18/2027; monthly fund NAVs before then (BCRED ~12/21, ADS ~12/30) | P | NO CARD | N |
| 60 | 2026-12-08 | CREED | catch up tradeability | F | Y | Y (C) | ABR preferred declaration about 12/28-12/30; BRSP 2027 annual meeting | N | NO CARD | N |
| 61 | 2026-12-08 | CREED | correction RC split | X | N | N |  | N | noted, no card decision owed | N |
| 62 | 2026-12-08 | CYPHER | principal stanchart lges tradeability | F | Y | Y (W) | about two weeks (restoration, or an extortion claim or data notice); "the market has priced little so far" | P | NO CARD | N |
| 63 | 2026-12-08 | DEWEY | ai build bank lenders tradeability | F | Y | N (R) | covenant waiver; nonaccrual in Q4 releases (mid to late January) | N | NO CARD | N |
| 64 | 2026-12-08 | DEWEY | ai debt marks tradeability | F | Y | Y (C) | Fermi: 12/18/2026 (Hillcore documents), 12/31/2026 (facility prepayment), 2/10/2027 (turbine-loan default) | N | NO CARD | Y: "The Feb-19 expiry does cover the 2/10 default date, a good fit" |
| 65 | 2026-12-08 | FALCON | card 008 umm slal | F | Y | Y (W) | to 12/15: Qatar suspends mediation 10%, transit pause 10% | N | NO CARD | N |
| 66 | 2026-12-08 | FALCON | riyadh card 006 tradeability | F | Y | N |  | N | NO CARD | N |
| 67 | 2026-12-08 | FALCON | weekly review 12 08 | F | Y | Y (W) | by 12/15 odds | N | NO CARD | N |
| 68 | 2026-12-08 | GIBBS | citigroup guide not regional | F | Y | Y (C) | JPMorgan (12/09 10:00 ET) or Bank of America (12/09) guiding Q4 investment-banking fees down; Citi print Thu 2027-01-14 | Y | NO CARD | N |
| 69 | 2026-12-08 | GIBBS | unsold ai loan paper four part | F | Y | Y (C) | The 12/09 conference (JPM 10:00 ET, BAC) is the first test: words on marks, slower distribution or a Q4 fee guide down | Y | NO CARD | N |
| 70 | 2026-12-08 | HAWK | hegseth memo ukraine leg | F | Y | Y (S) | funding to 12/11; "a refining effect would take weeks to show in runs prints" | P | NO CARD | N |
| 71 | 2026-12-08 | HENRY | fed hiking into weakness forward look | F | Y | Y (S) | 12/09 statement to 1/26-27 FOMC; "A growth scare reprices the FRONT END first … then credit" | Y | card built, conditional, not approved: Fed January | Y: contract resolves on the 1/27 FOMC |
| 72 | 2026-12-08 | HENRY | funding lapse data gap hen65 miss negative gamma | F | Y | Y (S) | Fri 12/11 funding; PPI 12/15; PCE 12/23 | N | NO CARD | N |
| 73 | 2026-12-08 | HOMER | builder orders break tradeability read | F | Y | Y (C) | Lennar FQ4 on Wed 12/16, NAHB 12/15-12/17, D.R. Horton 2027-01-19; "Part of the news is already in prices" | P | NO CARD | N |
| 74 | 2026-12-08 | ISHM | ft900 october tradeability | F | N | Y (S) | November FT-900 (January 7, 2027) | N | NO CARD | N |
| 75 | 2026-12-08 | KREW | correction 12 04 redemption is the largest | X | N | N |  | N | noted, no card decision owed | N |
| 76 | 2026-12-08 | KREW | jan22 60 put stayed open and no refill | V | N | Y (S) | first January bank earnings (from 1/13) | N | noted, no card decision owed | N |
| 77 | 2026-12-08 | KREW | view changed after 12 08 close | V | N | N |  | N | NO CARD | N |
| 78 | 2026-12-08 | LIQUID | credit calm vs chip crash | F | Y | Y (S) | 12/08 cell posts 12/09; "credit has priced the broad-market fall, not a chip-led contagion" | P | NO CARD | N |
| 79 | 2026-12-08 | LIQUID | year end funding forward look | F | Y | Y (S) | 12/15 to 12/16 and 12/31; Desk schedule about 12/11; "the likely order is repo, then Treasuries … then credit" | P | NO CARD | N |
| 80 | 2026-12-08 | NEXUS | 72 hour cluster tradeability | F | N | Y (S) | 12/09-12/11 cluster; PCE 12/23 | N | NO CARD | N |
| 81 | 2026-12-08 | ORACLE | ai downturn market is a rules bet | F | Y | N |  | N | NO CARD | N |
| 82 | 2026-12-08 | ORACLE | btc crash tail priced no contagion | F | Y | N | "the tail is overpriced or the contagion leg is underpriced" | P | NO CARD | N |
| 83 | 2026-12-08 | ORACLE | iran strike odds round trip | F | Y | Y (W) | odds by 12/15, 12/31, 1/31/27 | N | NO CARD | N |
| 84 | 2026-12-08 | ORACLE | jan27 fed decision markets handoff | X | N | Y (S) | 12/09 statement; 2027-01-27 decision | N | card built, conditional, not approved: Fed January | Y: contract resolves on the 1/27 FOMC |
| 85 | 2026-12-08 | QUBE | equal weight reading corrected | V | N | N |  | N | noted, no card decision owed | N |
| 86 | 2026-12-08 | QUBE | fed day and timing results | V | N | Y (S) | 12/09 decision day and Nvidia's 10-Q deadline | N | folded into card: QQQ bounce put | N |
| 87 | 2026-12-08 | QUBE | odds v0 restated | V | N | N |  | N | card built, NOT-FIRED: QQQ bounce put | Y: "these are the reason the tenor runs to 1/15" (FOMC, 10-Q, CPI, funding) |
| 88 | 2026-12-08 | QUBE | odds v1 and pre event read | V | N | Y (S) | 12/09 Fed and Nvidia 10-Q | N | folded into card: QQQ bounce put | N |
| 89 | 2026-12-08 | QUBE | view levels refreshed 12 08 close | V | N | Y (S) | 12/09 expected-move bands | N | folded into card: QQQ bounce put | N |
| 90 | 2026-12-08 | REGINALD | REG38 window 3 and AI route | F | Y | N (R) | a data-center nonaccrual or criticized line at a Q4 release (late January) | N | NO CARD | N |
| 91 | 2026-12-08 | REGINALD | ai route no candidate | F | Y | N (R) | a data-center nonaccrual or criticized line at a Q4 release (about 1/15 to 1/23/2027; about 5%) | N | NO CARD | N |
| 92 | 2026-12-08 | SAM | 30y auction and yen through 1207 | F | Y | Y (S) | 20Y auction 12/17; 12/18 BOJ | N | NO CARD | N |
| 93 | 2026-12-08 | SAM | oil in yen proxy | F | N | Y (S) | November customs print (12/16) | N | NO CARD | N |
| 94 | 2026-12-08 | SHADE | brighthouse aquarian tradeability | F | Y | Y (C) | AM Best lifts the review and affirms A by 3/31/2027 (~70%) | N | NO CARD | N |
| 95 | 2026-12-08 | SHADE | brighthouse filings correction and tshade01 | F | Y | Y (C) | Fitch A- on Rating Watch Negative since 11/5/2026; horizon 3-6 months | N | NO CARD | N |
| 96 | 2026-12-08 | VULCAN | forward look chain | F | Y | Y (C) | Broadcom 12/09, Applied Digital notes about 12/11, Oracle 12/14, late-January budget statements; "unmoved tiers' median falls 10 points or more behind the S&P by 1/31" 0.25 | Y | NO CARD | N |
| 97 | 2026-12-08 | VULCAN | megaspeed indictment 10q eve | F | Y | Y (C) | 12/09 10-Q; Huang hearing 12/10; letter reply 12/14 | N | NO CARD | Y: Dec-11 straddle priced on the 12/09 10-Q |
| 98 | 2026-12-08 | VULCAN | oracle obligations map | F | Y | Y (C) | Oracle results Mon 12/14; 10-Q about 12/15 to 12/18 | N | NO CARD | Y: Dec-18 straddle "which covers the report" |
| 99 | 2026-12-08 | WAL | vector review composite 13 to 11 | F | Y | N (R) | the Q4 print and call (date not announced; mid to late January by habit, not verified) | N | NO CARD | N |
| 100 | 2026-12-08 | ZHAO | vanke vote dates and nvidia 10q watch | F | Y | Y (C) | vote 12/10; payment 12/15; MTN005 vote 12/23, payment 12/28 | N | NO CARD | N |
| 101 | 2026-12-09 | BROCK | nvidia neocloud gap cable one fermi | F | Y | Y (C) | IREN draw window ends 12/31; CABO 12/15, delisting average 12/16-12/22; Hillcore 12/18; 2/10/2027 | N | NO CARD | N |
| 102 | 2026-12-09 | DEWEY | meridianlink ahs tradeability | F | Y | Y (C) | Schedule D 12/21 (or 1/20/2027) | N | NO CARD | N |
| 103 | 2026-12-09 | FALCON | kingdom tower tradeability | F | Y | Y (W) | odds to 12/16; "beyond the risk premium already in the price" | P | NO CARD | N |
| 104 | 2026-12-09 | FERT | tradeability phosphate urea | F | Y | Y (S) | India tender offers land 12/10-12/11 | N | NO CARD | N |
| 105 | 2026-12-09 | GIBBS | bac fee cut citi not alone | F | Y | Y (C) | guides of 12/08 and 12/09, prints 2027-01-14 to 01-19; "is public and was traded the same day … GIBBS sees no lead time here" | Y | NO CARD | N |
| 106 | 2026-12-09 | GIBBS | capital rules ai loans fee bases | F | Y | Y (C) | 12/10 capital rules vote; MS 1/14, GS 1/19; "the share-price news is only the difference from the proposal" | Y | NO CARD | N |
| 107 | 2026-12-09 | GIBBS | jpm fee guide up citi alone | F | Y | Y (C) | Bank of America guiding at 1:00 PM ET today; prints Thu 2027-01-14 | N | NO CARD | N |
| 108 | 2026-12-09 | HAWK | funding lapse paths | F | Y | Y (S) | Thu 12/10 Senate, Fri 12/11, Sat 12/12; "plays out over weeks, not at Monday's open" | P | NO CARD | N |
| 109 | 2026-12-09 | HENRY | fed result january odds and futures gap | F | N | Y (S) | Thursday 08:30 ET CPI; 1/27 | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 110 | 2026-12-09 | HENRY | one cancellation rule | X | N | Y (S) | CPI 12/10 | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 111 | 2026-12-09 | HOMER | existing home sales november tradeability read | F | Y | Y (S) | NAR pending home sales Thu 12/17; Case-Shiller about 12/29 | N | NO CARD | N |
| 112 | 2026-12-09 | KREW | record short interest 11 30 | V | N | Y (S) | next short-interest count publishes about 12/23-24 | N | NO CARD | N |
| 113 | 2026-12-09 | KREW | view change exit leg not met | V | N | N |  | N | NO CARD | N |
| 114 | 2026-12-09 | KREW | view v8 | V | N | N |  | N | NO CARD | N |
| 115 | 2026-12-09 | ORACLE | 1015 read fed jan btc ai | F | N | Y (S) | 14:00 ET statement; 10-Q deadline 17:30 ET | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 116 | 2026-12-09 | ORACLE | postfed jan odds fees gap wq870 | F | N | Y (S) | CPI 12/10 is the next mover; 1/27/2027 | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 117 | 2026-12-09 | OSPREY | us halt temryuk december exports | F | Y | Y (S) | US funding lapse Sat 12/12 | N | NO CARD | N |
| 118 | 2026-12-09 | PROME | INFO day after a hike lean qube q23 krew q41 | V | N | Y (S) | 08:30 ET inflation print tomorrow | N | folded into card: QQQ bounce put | N |
| 119 | 2026-12-09 | PROME | INFO overnight kre redemption findings | V | N | N |  | N | NO CARD | N |
| 120 | 2026-12-09 | QUBE | close vs up invalidator bounce put card | V | N | N |  | N | folded into card: QQQ bounce put | N |
| 121 | 2026-12-09 | QUBE | odds v2 on the 12 09 close | V | N | N |  | N | folded into card: QQQ bounce put | N |
| 122 | 2026-12-09 | REGINALD | after close 12 09 no card | F | Y | Y (S) | Thursday's H.4.1; 12/11 close; "repricing of the equity, not bank credit stress" | P | NO CARD | N |
| 123 | 2026-12-09 | SAM | after fed yen | F | Y | Y (S) | BOJ 12/18; MOF monthly total ~12/30; ladder of official words | P | NO CARD | N |
| 124 | 2026-12-09 | SHADE | insurers ai campus debt facts | F | Y | Y (C) | FY2026 annual statements (2027-03-01) are the first test; "a rating action on xAI/SpaceX or CoreWeave would come earlier and is undated" | Y | NO CARD | N |
| 125 | 2026-12-09 | VIOLET | fomc vol read tradeability | F | N | Y (C) | "The FOMC part of the event premium is out; the Nvidia 10-Q and CPI part is not"; 12/11 expiry | Y | NO CARD | N |
| 126 | 2026-12-09 | VULCAN | nvidia 10q facts levels dates | F | Y | Y (C) | Oracle Mon 12/14; Micron 12/17; FY27 10-K about 2027-02-26 | N | NO CARD | Y: Dec-11 straddle, "about ±7.2%" on the 10-Q |
| 127 | 2026-12-09 | WATT | nvidia power wording facts | F | Y | Y (C) | BRA results 12/22; Nebius Q4 about February 2027; PUCT 12/17 | N | NO CARD | N |
| 128 | 2026-12-09 | BROCK | nscale monarch pause | F | Y | N (R) | 12/31 marks, public first at OBDC's 10-K ~2/18/2027; "a headline-and-sentiment risk" | P | NO CARD | N |
| 129 | 2026-12-10 | AEOLUS | c5 down to 2 mississippi | F | N | Y (S) | NWS crest 12/14, +0.9 ft by 12/24 | N | NO CARD | N |
| 130 | 2026-12-10 | AEOLUS | mwd voted conditional colorado contribution | F | Y | Y (S) | Arizona's legislature about 1/11/27; Red date 1/1/27 | N | NO CARD | N |
| 131 | 2026-12-10 | AEOLUS | panama draft cut 49ft | F | Y | Y (S) | 49.0 ft from 12/27; dry season January-April | N | NO CARD | N |
| 132 | 2026-12-10 | BOND | 30y reopening clean refunding three for three no card | F | N | Y (S) | 12/22 20-year and 12/23 5-year TIPS reopenings | N | NO CARD | N |
| 133 | 2026-12-10 | BRENT | saudi november estimate no card | F | Y | Y (S) | OPEC MOMR (Mon 12/14); night-14 read 12/12 | N | NO CARD | N |
| 134 | 2026-12-10 | BROCK | cabo silent after deadline brk32 | F | Y | Y (C) | 12/15 payment; NYSE delisting average ~12/16-12/22; NYSE plan ~12/28 | N | NO CARD | N |
| 135 | 2026-12-10 | CORAL | association lenders msi18 flood resize | F | Y | N (R) | Popular Q4 (late January 2027) | N | NO CARD | N |
| 136 | 2026-12-10 | CYPHER | wire disruptions and state ui tradeability | F | Y | Y (W) | next 5 business days, to Thu 12/17; about 10% an 8-K-sized loss | N | NO CARD | N |
| 137 | 2026-12-10 | FALCON | jask claim no investment implication | F | Y | Y (W) | one to three weeks; statements by about 12/31 | N | NO CARD | N |
| 138 | 2026-12-10 | FERT | tradeability food at home and india tender slip | F | N | Y (S) | December CPI 1/13/27; India tender from 12/15 | N | NO CARD | N |
| 139 | 2026-12-10 | GIBBS | capital rules final tradeability | F | Y | Y (C) | Q4 calls from 1/14/2027 (CET1 targets, buyback language); relief "usable only from 2028" | Y | NO CARD | N |
| 140 | 2026-12-10 | HANS | gas storage price divergence | F | Y | Y (S) | gas day 12/31 and 3/31; "The market may already price the late-winter tightness in Feb/Mar contracts that I cannot read" | Y | NO CARD | N |
| 141 | 2026-12-10 | HAWK | funding odds cut | F | Y | Y (S) | midnight Fri 12/11 (lapse), 12/19 | N | NO CARD | N |
| 142 | 2026-12-10 | HAWK | funding paths update | F | Y | Y (S) | cloture ripening Fri 12/11 | N | NO CARD | N |
| 143 | 2026-12-10 | HENRY | cpi graded january odds and futures gap corrected | F | N | Y (S) | payrolls (1/8) and CPI (1/13) before 1/27 | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 144 | 2026-12-10 | KREW | view v9 | V | N | N |  | N | NO CARD | N |
| 145 | 2026-12-10 | LIQUID | crwv cds read 12 10 | G | N | N |  | N | folded into card: CoreWeave | N |
| 146 | 2026-12-10 | NEXUS | CORRECTION holder map timing | F | Y | Y (C) | 12/31 "next SCHEDULED valuation date", OBDC 10-K about 2/18; "Prices can move earlier, and so can substance: a financing failure, a lender disclosure or a forced sale can establish loss before any report" | Y | NO CARD | N |
| 147 | 2026-12-10 | NEXUS | brief read ai holder map | F | Y | Y (C) | 12/31 marks, 2/18 to 3/1 filings; "until then it can show only in prices (CoreWeave CDS, BDC discounts …, Blue Owl and Apollo equities)" | Y | NO CARD | N |
| 148 | 2026-12-10 | NEXUS | cross desk 12 10 | F | N | Y (C) | Cable One 12/15; 12/11 credit cells | N | NO CARD | N |
| 149 | 2026-12-10 | ORACLE | jan odds after cpi wq870 | F | N | Y (S) | 12/11 effective-rate print, December jobs, CPI before 1/27/27 | N | folded into card: Fed January | Y: contract resolves on the 1/27 FOMC |
| 150 | 2026-12-10 | ORACLE | other findings 12 10 | X | N | Y (S) | 12/12 funding | N | NO CARD | N |
| 151 | 2026-12-10 | PROME | robinhood capture construction read | X | N | N |  | N | noted, no card decision owed | N |
| 152 | 2026-12-10 | QUBE | close vs up invalidator and floor break | V | N | Y (S) | 12/10 HY print posts 12/11 | N | NO CARD | N |
| 153 | 2026-12-10 | RED | chg057 strong nscale revision2 | F | Y | Y (C) | first read at Oracle Q2 (results Mon 12/14) | N | NO CARD | N |
| 154 | 2026-12-10 | RED | cpi ft08 nvidia 10q policy nscale | F | Y | N (R) | FY27 10-K (about 2027-02-26) | N | NO CARD | N |
| 155 | 2026-12-10 | REGINALD | after close 12 10 rate question | F | Y | Y (C) | H.8 12/18; EGBN's December maturities (12/21 to 12/30); "deposit cost first in reported numbers (Q4 margins), CRE refinancing first in prices … securities marks last" | Y | NO CARD | N |
| 156 | 2026-12-10 | VIOLET | vix close update | V | N | Y (S) | 12/16 VIX expiry | N | NO CARD | N |
| 157 | 2026-12-10 | VIOLET | vix flash vol read | V | N | Y (S) | 12/16 December VIX expiry close | N | NO CARD | N |
| 158 | 2026-12-10 | VULCAN | nscale pause tradeability | F | Y | Y (C) | Nscale financing window, Q1 2027; Oracle 12/14 | N | folded into card: CoreWeave | N |
| 159 | 2026-12-10 | VULCAN | nscale sale talk and huang ownership | F | Y | Y (C) | February financing deadline (relayed); Lutnick at Senate Banking 12/17; Oracle 12/14 | N | NO CARD | N |
| 160 | 2026-12-10 | YURI | tradeability handoff | F | N | N |  | N | NO CARD | N |
| 161 | 2026-12-10 | ZHAO | via PROME nvidia 10q enforcement branch | F | Y | Y (C) | 1/10 BIS stay end; FY27 10-K ~2027-02-26 | N | NO CARD | N |
| 162 | 2026-12-11 | BOND | dealers custody credit curve | F | N | Y (S) | 20-year reopening 12/22 | N | NO CARD | N |
| 163 | 2026-12-11 | BRENT | below 85 grade | F | N | Y (S) | OPEC MOMR Mon 12/14; 12/23 pin date | N | NO CARD | N |
| 164 | 2026-12-11 | BRENT | cot18 net short | F | N | Y (S) | Mon 12/14 window | N | NO CARD | N |
| 165 | 2026-12-11 | BRENT | ghawar night14 tradeability | F | Y | Y (S) | OPEC MOMR on Mon 12/14 | N | NO CARD | N |
| 166 | 2026-12-11 | BROCK | cable one coupon funded and selloff | F | Y | Y (C) | 12/31 for the deal question; "the move priced the fee earners' AI and fundraising exposure, not a repricing of BDC loan books" | P | NO CARD | N |
| 167 | 2026-12-11 | CYPHER | huntington breach claim | F | Y | Y (C) | to 12/18 for the first filing window; "confirmation, samples or an 8-K would be the down catalyst" | P | NO CARD | N |
| 168 | 2026-12-11 | CYPHER | wire day4 and pfg tradeability | F | Y | Y (C) | 12/31 required-distribution deadline; "the next binary is a restoration date or a data-affected statement" | P | NO CARD | N |
| 169 | 2026-12-11 | HENRY | kre orange spx red not fired 12 11 close | V | N | N | "the bank selling is equity-only" | P | folded into card: KRE follow-through | N |
| 170 | 2026-12-11 | HENRY | kre yellow fired spx orange no bond hedge | F | N | Y (S) | 1/27 Fed; KRE orange on closes | N | NO CARD | N |
| 171 | 2026-12-11 | HOMER | fed hike selloff mortgage rates tradeability read | F | N | Y (C) | Lennar (12/16) and the 1/14 PMMS print | N | NO CARD | N |
| 172 | 2026-12-11 | KREW | view v10 new low close | V | N | N |  | N | card built, WAIT: KRE follow-through | Y: "expiry inside the 23-session horizon of the odds plus the H.8 and the first Q4 releases" |
| 173 | 2026-12-11 | LIQUID | crwv cds read 12 11 | G | N | N |  | N | folded into card: CoreWeave | N |
| 174 | 2026-12-11 | ORACLE | effr jan shutdown ai 12 11 | F | N | Y (S) | December jobs 1/08, CPI mid-January | N | Fed January card VOID | Y: contract resolves on the 1/27 FOMC |
| 175 | 2026-12-11 | OSPREY | ust luga iea tradeability | F | Y | N | horizon only: "2-4 weeks" | N | NO CARD | N |
| 176 | 2026-12-11 | OTTO | court reads no tradeable implication | F | Y | Y (C) | First Brands trial 2/9 to 5/3/2027, conference 2/1, Chu trial 1/25; "changes the timing of headline risk for First Brands' lenders … not its direction" | P | NO CARD | N |
| 177 | 2026-12-11 | OZK | band fire 12 10 no idea | F | Y | Y (C) | 2027-01-01 sub-notes call notice (window to 12/22); Q4 print ~1/19/27 | N | NO CARD | N |
| 178 | 2026-12-11 | QUBE | range view wrong recut | V | N | N |  | N | worth-a-look row (existing): QQQ re-test | N |
| 179 | 2026-12-11 | REGINALD | after close 12 11 and december cause read | F | Y | Y (S) | H.8 on Fri 12/18 "the first funding data that sees the selloff weeks"; deposit costs "come with the Q4 releases" | P | card built, WAIT: KRE follow-through | Y: "expiry inside the 23-session horizon of the odds plus the H.8 and the first Q4 releases" |
| 180 | 2026-12-11 | SHADE | principal 8k cp insurer day | F | Y | Y (C) | restored by 12/31; Brighthouse "April 2027 revolver expiry and a $757M June 2027 maturity" | N | NO CARD | N |
| 181 | 2026-12-11 | SHADE | principal day9 discount | F | Y | Y (C) | restore announcement or a data notice, RMD deadline 12/31; "the market has begun to charge Principal for client attrition" | P | NO CARD | N |
| 182 | 2026-12-11 | VIOLET | history grades credit joined | V | N | Y (S) | 12/16 December VIX expiry | N | noted, no card decision owed | N |
| 183 | 2026-12-11 | VULCAN | friday slots tradeability | F | N | Y (C) | index deletion effective before the open Mon 12/21; Oracle 12/14, Micron 12/17 | N | NO CARD | N |
| 184 | 2026-12-11 | ZHAO | via PROME vanke grace not default | F | Y | Y (C) | MTN005 terms by 12/16, vote 12/23, due 12/28; grace to 2027-01-27 | N | NO CARD | N |
| 185 | 2026-12-12 | BROCK | cable one tro dissolved | F | Y | Y (C) | "Mon 12/14 is the first session that prices it"; financing deal to 12/31 | P | NO CARD | N |
| 186 | 2026-12-12 | GIBBS | deposit lender december tape | F | Y | N (R) | Q4 prints 2027-01-14 to about 1/21; "priced as a deposit-lender problem" | P | NO CARD | N |
| 187 | 2026-12-12 | GIBBS | forward watch pnc lean | F | Y | N (R) | "PNC about 25% to fall at least 3 points more than its KRE beta predicts between 12/11 and its Q4 print (about 1/15, MIRROR)" | Y | NO CARD | N |
| 188 | 2026-12-12 | OZK | band crossing continues no idea | F | Y | Y (C) | sub-notes call-notice window to 12/22; Q4 print about 1/19/27 | N | NO CARD | N |
| 189 | 2026-12-12 | PROME | crwv loan priced company release wq901 | G | N | N |  | N | folded into card: CoreWeave | Y: earnings date "about 2/05, after this card's 12/31 entry window" |
| 190 | 2026-12-12 | REGINALD | december fall two candidates | F | Y | Y (S) | 12/17 H.4.1 or 12/18 H.8; "higher-for-longer repricing of 2027 lender earnings ~40%" | P | NO CARD | N |
| 191 | 2026-12-12 | REGINALD | december residual perimeter | X | N | N |  | N | NO CARD | N |
| 192 | 2026-12-12 | REGINALD | huntington claim bank read | F | Y | N (R) | Huntington's Q4 release (~mid-January 2027) | N | NO CARD | N |
| 193 | 2026-12-12 | SHADE | delaware life yearend gap tshade01 met | F | Y | Y (C) | rating watches ~90 days from 12/2 and 12/9; issuer update ~Jan to Feb 2027 | N | NO CARD | N |
| 194 | 2026-12-12 | SHADE | life insurer fall sponsor read | F | Y | Y (C) | NAIC Plenary 12/14; watches resolve within about 90 days; Q4 marks Feb-Mar 2027; "credit should eventually follow equity, or equity should mean-revert" | P | NO CARD | N |
| 195 | 2026-12-12 | WAL | buyback 400m below book | F | Y | N (R) | Q4 release and call (date not announced; mid to late January by habit) | N | NO CARD | N |
| 196 | 2026-12-13 | FERT | missouri ag fertilizer suit tradeability | F | Y | Y (C) | CF's next 10-K about 2027-02-17 [EST]; "headline risk and a possible later disclosure or reserve, not a near-term earnings driver" | P | NO CARD | N |
| 197 | 2026-12-13 | HAWK | saudi supply skew | F | Y | Y (S) | OPEC's MOMR Mon 12/14; "The gap between record and price is the widest of this episode" | P | NO CARD | N |
| 198 | 2026-12-13 | HOMER | ice hpi near zero tradeability read | F | Y | Y (S) | ICE about 1/11-14/2027; FMHPI ~12/29-31; Case-Shiller 12/29 | N | NO CARD | N |
| 199 | 2026-12-13 | ORACLE | january context above 65 | F | N | Y (S) | Monday 10:15 ET read; 1/27/27 | N | Fed January card VOID | Y: contract resolves on the 1/27 FOMC |
| 200 | 2026-12-13 | PROME | naic rules primary tradeability read | F | Y | Y (C) | Mon 12/14 NAIC Plenary; year-end 2027 charge; "every text was public by 11/17" | P | NO CARD | N |
| 201 | 2026-12-13 | QUBE | line e and recon grade | V | N | Y (S) | index change effective 12/21; 12/18 close | N | folded into card: QQQ bounce put | N |
| 202 | 2026-12-13 | SAM | tankan and yen positioning | F | Y | Y (S) | Fri 12/18 BOJ; ~12/30 MOF total; "close to fully priced" | P | NO CARD | N |
| 203 | 2026-12-13 | VULCAN | crwv loan final terms and oracle checklist | F | Y | Y (C) | Oracle Mon 12/14 after the close; index removal 12/21 | N | folded into card: CoreWeave; Oracle terms | N |
| 204 | 2026-12-13 | YURI | tradeability handoff | F | N | N |  | N | NO CARD | N |
| 205 | 2026-12-13 | ZHAO | g20 trump xi january clocks | F | Y | Y (S) | Trump-Xi dinner 12/15; truce clocks 1/9 to 1/10 | N | NO CARD | N |
| 206 | 2026-12-14 | BOND | january hike odds cause | F | N | Y (S) | PPI Tue 12/15 08:30 ET; Jan 26-27 FOMC | N | NO CARD | N |
| 207 | 2026-12-14 | BRENT | correction saudi november wording | X | N | N |  | N | NO CARD | N |
| 208 | 2026-12-14 | BRENT | pre open trade assessment | F | Y | Y (S) | Wed 12/16 WPSR and the night-18 Ghawar count | N | NO CARD | N |
| 209 | 2026-12-14 | CYPHER | financial firm incident cluster | F | Y | Y (W) | "1 to 3 weeks (8-K windows, AG breach-notice counts, any loss statement)" | N | NO CARD | N |
| 210 | 2026-12-14 | FALCON | kuwait limah trade assessment | F | Y | Y (W) | "1 to 2 weeks for the escalation tail"; "a regime already priced around the 12/11 lows" | P | NO CARD | N |
| 211 | 2026-12-14 | GIBBS | industry wide no card read | F | Y | Y (S) | H.4.1 Thu 12/17, H.8 Fri 12/18; Q4 prints 1/14 to 1/21; "I have no catalyst for it before the prints" | P | NO CARD | N |
| 212 | 2026-12-14 | HENRY | one driver or three | V | N | N | horizon only: to the 12/18 expiry | N | NO CARD | N |
| 213 | 2026-12-14 | HENRY | post close kre orange spx red | V | N | Y (S) | 12/18 quarterly expiry; PPI Tue 08:30 ET | N | NO CARD | N |
| 214 | 2026-12-14 | KREW | breadth and streak history | V | N | N |  | N | NO CARD | N |
| 215 | 2026-12-14 | KREW | view v11 after close | V | N | N | horizon only: through 12/31 | N | NO CARD | N |
| 216 | 2026-12-14 | LIQUID | hy sectors no card | F | N | N | horizon only: to the 12/30 observation | N | NO CARD | N |
| 217 | 2026-12-14 | ORACLE | january graded read above 65 | F | N | Y (S) | December jobs 1/08, December CPI mid-January | N | Fed January card VOID | Y: contract resolves on the 1/27 FOMC |
| 218 | 2026-12-14 | REGINALD | after close hban preferred | F | Y | N | horizon only: through 12/31; "holders selling ahead of news" named as an unknown | P | NO CARD | N |
| 219 | 2026-12-14 | REGINALD | bank 2027 estimates no card | F | Y | Y (S) | 12/18 H.8; Q4 releases about 1/13 to 1/23/2027; "no analyst-estimate leg and no credit or funding leg yet" | P | NO CARD | N |
| 220 | 2026-12-14 | VULCAN | oracle call addendum | F | Y | Y (C) | the 10-Q; licence deadline about 2027-02-17 | N | NO CARD | N |
| 221 | 2026-12-14 | VULCAN | oracle print read | F | Y | Y (C) | 10-Q; Q3 print (about mid-March 2027) "being the main test" | N | NO CARD | N |
| 222 | 2026-12-15 | CYPHER | insurers and nemesiis tradeability | F | Y | Y (W) | 2027-01-07, thirty days after the NemesIIS patch | N | NO CARD | N |
| 223 | 2026-12-15 | FALCON | qatari lng hull tradeability | F | Y | Y (W) | "One to three weeks, for a Qatari decision to pause transits"; "the market did not pay for the hits" | P | NO CARD | N |
| 224 | 2026-12-15 | FERT | cf fell 7pct cause open | F | N | Y (C) | India tender offers within days; 2027-02 CF full-year results | N | NO CARD | N |
| 225 | 2026-12-15 | HAWK | saudi gap withdrawn | F | Y | Y (S) | about 14 January, when December's OPEC figures print; Thu 12/17 07:00 ET | N | NO CARD | N |
| 226 | 2026-12-15 | KREW | view v12 after close | V | N | N | horizon only: the 12/31 close | N | folded into card: KRE follow-through | N |
| 227 | 2026-12-15 | LIQUID | no event named leg1 fired | F | Y | N | horizon only: to the 12/30 observation | N | folded into card: KRE follow-through | N |
| 228 | 2026-12-15 | MIDAS | gold letter lines and stress count | V | N | Y (S) | dollar line can fire Wed 12/16 | N | noted, no card decision owed | N |
| 229 | 2026-12-15 | PROME | brightspeed two desk handoffs no implication | F | Y | Y (S) | 12/31 index rebalance; "The market priced the default weeks ago" | Y | NO CARD | N |
| 230 | 2026-12-15 | PROME | disney idea CORRECTION travel table does not forecast | X | N | N |  | N | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 231 | 2026-12-15 | PROME | disney idea correction and wills framing | F | Y | N (R) | next report about 2027-02-01, "first confirming print … at about May 2027"; "He is asking for an anticipatory position, not confirmation in reported numbers" | Y | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 232 | 2026-12-15 | PROME | disney idea marvel and espn read | F | Y | Y (C) | Doomsday opens Fri 2026-12-18, actuals Sun 12/20; ESPN carriage fight, "date not public" | N | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 233 | 2026-12-15 | PROME | disney idea threads results and corrections | F | Y | Y (C) | Doomsday actuals 12/20 and 12/27; Charter and Comcast late January 2027; holdings reports about 2027-02-16 | N | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 234 | 2026-12-15 | PROME | disney idea travel decline table and combined report | F | Y | N | "It says nothing about timing" | N | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 235 | 2026-12-15 | PROME | disney short idea three reads | F | Y | N (R) | 2027-02-01 print "least likely to show damage"; "without a dated catalyst before about May 2027" | Y | worth-a-look row: Disney | Y: each expiry priced at the film, about 2/1 report and May report |
| 236 | 2026-12-15 | REGINALD | huntington event named on my own condition | F | Y | N | horizon only: through 12/31 | P | KRE card VOID, later DEAD | N |
| 237 | 2026-12-15 | SHADE | tshade01 off life insurer day | F | Y | N (R) | Q4 reports in February 2027 | P | NO CARD | N |
| 238 | 2026-12-15 | VULCAN | oracle 10q read | F | Y | Y (C) | US licences by about 2027-02-17; Q3 prepayments mid-March | N | NO CARD | N |
| 239 | 2026-12-15 | VULCAN | oracle 10q wording correction | X | N | N |  | N | NO CARD | N |
| 240 | 2026-12-15 | WATT | pjm shortage evidence no card | F | Y | Y (C) | PJM auction Tuesday December 22 after 16:00 ET; load review Friday December 18 | P | NO CARD | N |
| 241 | 2026-12-16 | CARL | disney trip household read | F | Y | Y (S) | BofA January Checkpoint about 1/12; Conference Board 12/22 or 12/29; "Either print would be the 'before the averages' tell" | Y | NO CARD; input to Disney row | N |
| 242 | 2026-12-16 | FERT | retail urea catching down mosaic lean withdrawn | F | Y | Y (S) | India offers, likely by 12/21; DTN weekly to mid-January | P | NO CARD | N |
| 243 | 2026-12-16 | HENRY | one driver count corrected and credit marker | V | N | Y (S) | KRE ex-dividend likely Mon 12/21 | N | NO CARD | N |
| 244 | 2026-12-16 | KREW | view v13 exit test met | V | N | Y (S) | ex-dividend Mon 12/21 | N | NO CARD | N |
| 245 | 2026-12-16 | ORACLE | ai downturn contract settled rule corrected | X | N | N |  | N | NO CARD | N |
| 246 | 2026-12-16 | PROME | brock cable one two way outcome tradeability | F | Y | Y (C) | about Mon 12/21 8-K due date; delisting average crosses about 12/21 to 12/24 | N | NO CARD | N |
| 247 | 2026-12-16 | PROME | falcon basra hits conditional on loading stop | F | Y | Y (W) | to 12/22, "a conditional on a stated loading stop, not as a supply loss today" | N | NO CARD | N |
| 248 | 2026-12-16 | PROME | homer builder margin pressure tradeability | F | Y | Y (C) | Lennar after the close Wed 12/16; January NAHB | P | NO CARD | N |
| 249 | 2026-12-16 | PROME | liquid junk spread read for credit review | F | Y | Y (S) | 12/16 reading about midday Thu 12/17 "would be the first sign of credit moving by itself" | P | NO CARD | N |
| 250 | 2026-12-16 | REGINALD | kre ex dividend and huntington stands | F | N | Y (S) | KRE ex-dividend Mon 12/21 | N | NO CARD | N |
| 251 | 2026-12-16 | SAM | yen 162 into boj | F | Y | Y (S) | 12/18 BOJ; "The moves that are not priced are a hold, an unusually fast or slow 2027 pace … and yen-buying by Tokyo" | P | worth-a-look row: yen FXY Jan-15 | Y: Jan-15 call keyed to BOJ 12/18 and two weeks after |
| 252 | 2026-12-16 | YURI | truce scope correction | X | N | Y (S) | 24.12 to 08.01 windows | N | NO CARD | N |
| 253 | 2026-12-16 | ZHAO | via PROME tic vanke spread dinner | F | Y | Y (C) | vote closes 12/23, due 12/28; truce expiries 1/9 and 1/10 | N | NO CARD | N |

