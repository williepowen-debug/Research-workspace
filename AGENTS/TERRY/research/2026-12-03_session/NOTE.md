# TERRY session note — Thu 2026-12-03 (PROME wake prome-58, desktop)

Runtime: Claude Code, Claude Opus 5.5, spawned by PROME from `PROME/` (desk files read explicitly). $0. No order. Every clock from `date`.

## §1 CoreWeave card (GATE-TERRY-CRWV-AIFIN-01) — 12/02 close: NOT FIRED
Card §8i. Leg (a) MET ($52.11 vs $51.03). Leg (b) NOT MET: latest 5Y executed by 16:00 ET 12/02 = **1,184 clean / 1,230 dirty (15:56 ET, $2M, NONSTD)**; other 12/02 5Y prints 1,162 and 1,152 clean. LIQUID's packet (DTCC 12/02 file fetched 10:28 ET 12/03); **TERRY re-ran `AGENTS/LIQUID/scripts/crwv_cds_grade.py` on the 12/01 and 12/02 files at 10:29 EST: identical ids and figures.** No 12/03 order session. Window to the 12/11 close, last triggering close 12/10. ⚠️ Dirty column over 1,200 on both 12/01 (1,241) and 12/02 (1,230): the card grades clean by its letter; a basis change is Will's.

## §2 KRE — tradeability read on the 12/03 break (intraday; KREW grades the settled close)

**Tape (vendor `fetch.py`, intraday, not a close):** KRE $66.82 −2.38% (10:28:59 EST), $66.69 −2.57% (10:30:34 EST); KBE −2.29%, KBWB −1.78%, SPY −0.36%, IWM −0.23%, 10Y 5.06 (−0.32%). Volume 24.2M by 10:29 (a normal full day about 10M by KREW's figure; may include pre-market). CRWV +2.54% the same minute: not a risk-off tape, a regional-bank tape.

**Implied vs realized (vendor screen; screening marks, durable finding 5b; Dec-18 strip NONMONO 67%, so only high-OI strikes trusted):**
| Expiry | Strike | Bid / Ask | IV | OI |
|---|---|---|---|---|
| Dec-18 | 60P | 0.22 / 0.29 | 41.7% | 30,931 |
| Dec-18 | 65P | 0.96 / 1.06 | 33.2% | 39,021 |
| Dec-18 | 67P | 1.60 / 1.82 | 30.9% | 32,798 |
| Dec-31 | 65P | 1.32 / 1.72 | 34.0% | 4,007 |
| Jan-15 | 65P | 1.78 / 1.94 | 29.6% | 67,170 |
| Jan-15 | 60P | 0.71 / 0.75 | 33.9% | 40,597 |
KREW realized vol to 12/02: 17.3% (10 sessions), 18.6% (21), 17.5% (63). **Near-money implied 29–34% is about 1.6–1.9× realized.** No earlier KRE implied read is on file to compare against (implied vol is VIOLET's; KREW has no free read).

**Existing exposure (position truth: Will/broker; FORGE 12/02 mirror for line list only; values here are vendor screen at 10:29 EST):**
| Line | Qty | 12/02 mirror value | Screen now (bid–ask × 100 × qty) | What it is now |
|---|---|---|---|---|
| Fidelity KRE Dec-18 60P | 5 | $25 | $110–145 | 10% below spot; pays only on a further ~10% fall in 11 sessions |
| Fidelity KRE Dec-31 65P | 2 | $116 | $264–344 | 2.6% below spot; the only line with real sensitivity to the break |
| Robinhood KRE Jan-15-2027 25P | 1 | about $1 | not quoted in window | no sensitivity |
No instruction attached (USER.md: no expiry or sell-or-roll pushes). No harvest or give-back line is registered on any of the three (fact, not a recommendation). A management card on them is available on Will's ask.

**What the evidence implies:** a sector-wide regional-bank fall (KREW: 166 of 166 holdings down at 09:42 ET, median −2.55%, fund about 0.4 pt under its holdings) on a day yields FALL. That is the opposite of KREW's rates-first view of 12/02 and matches neither HENRY's rates-led break (10Y over about 5.10 with equal weight down) nor a single-bank event. Cause UNKNOWN (WALTER searching). Unexplained broad selling with the fund trading under its holdings looks more like flow (a large holder or hedge) than news, but that is an inference, not established.

**Forward view (unscored, not registered):** through 12/31 the base case is that KRE stays in a 63–70 range; KREW's own odds (written at $68.45) were about 30% for a close under $65 by 12/31; from $66.7 the same arithmetic gives about 50–60% (2.6% away; 19% vol, 19 sessions; reflection rule 2·N(d) = 0.62 continuous, lower on closes only; arithmetic, not a model). Meaningful alternative: a named credit cause (a bank disclosure) appears and the fall extends toward REG-T-01's $60 (KREW: about 5% by 12/31 before today; the same arithmetic from $66.7 gives about 4% at realized vol, so a $60 close needs a regime change, not drift). What would change this: the cause, the settled close vs 68.32 (KREW grades), and whether KRE keeps falling on yield-down days.

**Verdict: NO CARD (new puts), NO CARD (calls).**
- **New puts today:** KRE is RED, so root rule #6 says no puts today; a break needs a direct measurement that the convexity is cheap (RISK_RULES § Breaking root rule #6). The one measurement available says the opposite: implied 29–34% against realized 17–19%. Not a legitimate break; declined. The view is also not TERRY's to form: KREW's view is unchanged until its close grade, and the bank-transmission call is REGINALD's (REG-T-01 UN-FIRED, about $6.7 away).
- **Calls (root rule #6's red-day side):** no evidence of a rebound edge. KREW: large five-session drops have not told direction; its Dec 3→31 base rate (+2.39% median, 14 of 20 up) is a base rate only; its market-wide-episode study leans the other way (falls kept falling). Paying 29–34% implied for a base-rate bounce is not a trade.
- **What would make a card:** (1) a KREW view-change packet after the settled close (direction, horizon, levels) — TERRY then builds on KREW's call, per CLAUDE.md boundary 3; (2) a named credit cause from WALTER/REGINALD; (3) for any put structure, a green KRE session or a live chain showing near-money implied back toward realized. Reference shape only, not a card: Jan-15 65/60P screen mid about $1.13, outer about $1.23 (×1 max loss about $124 plus fees), inside the $500 default.

## §3 Inbox drained (10 packets), every one read whole

| Packet | Disposition |
|---|---|
| LIQUID 12/03 CoreWeave leg (b) | ACTED: card §8i, NOT FIRED; re-run at DTCC matches |
| PROME 12/03 KRE break + 09:42 addendum | ACTED: §2, NO CARD |
| KREW SET 5 + intraday break (12/03) | ACTED: §2 (realized vol 17–19%, first-half-hour 62% of range, 12/09 and 1/14 dates) |
| KREW SET 5A rebalance (12/03) | NO CARD: tested NO EDGE both sides; 12/18 rebalance coincides with quarterly expiry, where the largest KRE put OI sits (Dec-18 69P 66,445 · 68P 33,609 · 60P 30,931) |
| KREW SET 4 trading cost, holders, calendar (12/02) | NO CARD: KRE costs about 1 bp to trade; 13F shows hedges, not views; calendar tests none survive correction |
| KREW SET 2 (12/02): put/call volume, OI at support, 2Y link flipped, KRE–QQQ lockstep | NO CARD: volume carries no buyer/seller; the lockstep study's warning reads did not beat chance; no construction follows |
| KREW SET 3 (12/02): Fed-day moves 1.28×, JPM-day lag, episodes, rate beta | NO CARD: a 1.28× Fed-day move does not pay for implied at 1.6–1.9× realized (a straddle into 12/09 is paying up); JPM-day lag (median −0.66 pt) is too small for an option spread after costs; episode class is hindsight |
| QUBE SET 2 (12/02): chip correction, positioning, put/call volume | NO CARD naming QUBE's view (QUB-01 65% at or above 650 on 1/15, unchanged); P4 leg withdrawn by QUBE's own SET 4 item 5 |
| QUBE SET 4 (12/03): QQQ realized 47% vs Jan-15 implied about 24% | NO CARD: implied under realized is VIOLET's to read; QUBE's own record says RV21 falls after lows (26 of 34). The 650/630P Jan-15 sketch stays a sketch, on Will's ask only |
| QUBE reconstitution preview (12/03) | NO CARD on QQQ (QUBE expects no fund-level effect). CoreWeave predicted REMOVE logged to `combo:ai-financing-epicentre`; it moves no card term (removals bounced after the effective date, NO EDGE) |

## §4 Wake brief of 12/02 (seven items)
All seven answered in `PROME/inbox/processed/2026-12-02_from-TERRY_wake-brief-answers.md` (7073b917fc). Still open from it only: Russian fuel stays CONDITIONAL (no BRENT confirmation of fuel margins found in git since 12/02 21:00 ET); the USO 145C 12/02 disposition stays `[POSITION_STATE_UNKNOWN]`. Nothing redone.

## §5 Housekeeping
- RISK_RULES re-measure (date re-trigger 12/03): `read_cap_check.py --agent TERRY` rc 0 at 10:31 EST; RISK_RULES.md 23,990 B (74%), CONSTRUCTION 23,582 B (72%); no rotation owed; next re-trigger 2027-03-03 or any append.
- GATE-TERRY-HYG-FOLLOW-01 review (due 12/04, entry window ends 12/04): NOT done today; graded at window end tomorrow.
- `ledger_sweep.py` check E false positive, 10:33 EST: today's token "12/3" matched inside "12/31" on `setups/INDEX.md:68` ("Thu 12/31 15:00 ET", a 12/31 time stop, not a stamp). Cause: `today_tokens()` tokens are matched as substrings with no digit boundary, so the same false fire recurs whenever today's M/D prefixes another date (12/1 inside 12/10–12/19, 12/3 inside 12/30–12/31). Worked around by writing that line's date as 2026-12-31 (meaning unchanged). **Tool NOT repaired today** (a guard change wants its own selftest case and a reader); STILL UNRESOLVED, owner TERRY.

## §6 CYPHER P1 (10:40 ET): post-quantum alert as the candidate cause — KRE rebound read: NO CARD (conditional sketch only)
Packet `inbox/processed/2026-12-03_from-CYPHER_pqc-alert-bank-selloff-tradeability.md` (c9fa8f91a0). CYPHER: the 12/02 ONCD/NSA/CISA statement is precautionary (VERIFIED at cisa.gov); nothing deployed in banking is shown broken; "AI cracked RSA-2048" is FALSE on the record; no incident, regulator or core-vendor statement; tail ~5% in 30 days for a practical classical break (unscored). Tape fits a narrative sell-off: IBIT −9.21%, FISV −4.18%, JKHY −4.66% (10:35 ET, CYPHER's pull); KRE $66.20 −3.29%, KBWB −2.52%, SPY −0.45% (TERRY `fetch.py` 10:39:51 EST).

**What it implies:** if the cyber narrative is most of the move, the evidence leans to a fade over days to two weeks: a rebound case, the opposite side from Will's puts. **Not established:** how much of the regional lag is the narrative. That attribution is REGINALD's; KREW's instrument view (no directional edge) is unchanged until its close grade, and by CLAUDE.md boundary 3 TERRY builds a KRE card from KREW's call, not around it.

**Sketch (NOT a card; screen marks 10:40 EST, finding 5b):** KRE Jan-15-2027 66/70 call spread: 66C 2.66/2.86 (OI 160), 70C 0.92/1.04 (OI 5,966) ⇒ mid $1.78, outer $1.94; ×1 max loss about $195 incl. fees, max gain about $205 at KRE ≥ $70 (about the 50-day average, $70.92), breakeven about $67.94. A red-day call is root rule #6's own side. **Why still NO CARD:** a 1:1 payoff needs better than about 50% odds; the base arithmetic is 34–39% to finish above breakeven and 19–28% above $70 by 1/15 (lognormal, no drift, vol 19% realized / 28% implied). Nothing in the record quantifies the fade edge that would close that gap; implied (about 28–30% near the money) is still above realized.

**Would become a card if:** KREW's settled-close grade turns its view to a rebound, or REGINALD attributes the regional lag to no credit cause, AND no second disclosure of a practical break; entry on a red KRE session, broker debit at or under about $1.80, ×1, inside the $500 default. **Kill:** a CYPHER IMMEDIATE on a practical RSA/elliptic-curve break, or a regulator alert with a bank deadline.

**For Will's existing puts (fact, no instruction):** CYPHER's read implies today's gain on the KRE puts rests on a narrative it finds unsupported; if the fade comes, that gain fades with it.

## §7 YURI (10:41 ET): Russia's shadow-fleet flagging decree №914 — NO CARD now
Packet `inbox/processed/2026-12-03_from-YURI_russian-flag-decree-914.md` (f3ea45a068). YURI's read: a Russian flag for the shadow fleet lowers the reach of European interdiction (supports continuity of Russian seaborne barrels) and raises the odds of a Baltic or Gulf of Finland incident; horizon weeks to about 3 months; the fast track still needs a Government regulation (YURI about 50% within two weeks, unscored); EU answer starts at the Paris conference 12/05.
**NO CARD now.** No instrument is named and the two legs point opposite ways for crude: continuity is a small negative for a disruption premium; an incident is a positive tail. Neither is measured. The consequence reads that would name an expression (tanker rates, war-risk premia, Brent spreads) are OSPREY's and BRENT's, both asked by YURI. **For Will's crude line (fact, no instruction):** per the 12/02 answer it is a bet that the Hormuz premium holds; this decree touches the Russian barrel, not Hormuz, and does not change that read. Revisit when OSPREY's consequence read lands.

## §8 REGINALD vendor-chain refinement (PROME 10:4x ET): vendor vs bank, vendor vs cybersecurity — NO CARD either side
**Verified at the artifact:** `AGENTS/REGINALD/reports/2026-12-03_KRE-break-attribution/REPORT.md` lines 73–77 (b2dc8c1c72): nCino −6.23%, Fiserv −4.67%, Alkami −4.69%, Jack Henry −4.64%, Q2 −4.17%, FIS −3.34%; IGV +1.77%; CIBR +8.54%. **TERRY's own pull, `fetch.py` 10:45:03 EST, agrees within 0.2 pt:** NCNO −6.09%, JKHY −4.60%, ALKT −4.77%, QTWO −4.57%, CIBR +8.61%, IGV +1.75%, KRE −3.16%; also HACK +9.71%, IBIT −8.90%. (FI did not quote in `fetch.py`, ERROR; Fiserv's figure is REGINALD's only.)

**Answer: no structure, either side.**
1. **The two splits point opposite ways depending on the horizon, and neither has a measured edge.** Scare-fade over days to two weeks (CYPHER): the vendors rebound most → long vendors / short KRE, or short cybersecurity. Migration cost over years (CYPHER): vendors bear it first → short vendors. A one-day pattern whose attribution is INFERRED (REGINALD's word) picks neither.
2. **The instruments are not tradeable at this desk's standard.** Vendor options are thin: JKHY Jan-15 shows one call strike (170C 7.10/9.90, open interest 2); CIBR Jan-15 puts 105/110/115 carry open interest 4/1/1 with spreads 12–47% of mark (vendor screen 10:45 EST). An equity pair needs a short stock leg: undefined loss, which this desk does not card (risk first, CLAUDE.md boundary 7).
3. **Fading cybersecurity after a +8.5% day is a chase in reverse** with no catalyst date, and CYPHER's 40% odds of a regulator post-quantum note by 12/17 would support cyber names, not hurt them.
**Revisit if:** a dated catalyst appears (Treasury's reported 12/10 regulators' meeting agenda; a core-vendor 8-K naming migration cost or exposure), or the split persists for 5 sessions without a disclosure (then it is a repricing, not a scare, and the KRE read changes with it). Logged as a small item, not scored.

---
# Part two — Will's own TERRY window (session terry-2e, desktop), opened 10:52 ET on PROME's hand-over (prome-58)
Runtime: Claude Code, Claude Opus 5.5, launched at `AGENTS/TERRY/`. Boot reads explicit: root CLAUDE.md, AGENTS.md, USER.md, desk CLAUDE.md (no desk AGENTS.md exists); STATUS, RISK_RULES. `boot.py` rc 0 (ledger sweep clean; BOARD all logged); corrections check rc 0; paper-book mark run (5 clear, 3 unchecked by hand, as before). Dirty tree at boot: root `CLAUDE.md`, `PROME/COMPLETION_SPEC.md`, `PROME/proposals/2026-12-03_wq822-RULED.md` — PROME's live work; not pulled, not touched. Tools: SendMessage (prome-58, walter-41 listed), WebSearch, CronCreate, `fetch.py`. $0. No order.

## §9 Three packets drained 10:5x EST (each read whole)
| Packet | Disposition |
|---|---|
| REGINALD 12/03 KRE break, no bank cause (391abb1b4f) | **NO CARD, NOT-FIRED sketch unchanged.** This packet meets, by its letter, one of the two "would become a card" conditions written in §6 (REGINALD attributes the regional lag to no credit cause). It is still no card, for three reasons: (1) CLAUDE.md boundary 3: KREW is the instrument desk for KRE and its view (no directional edge) is unchanged until its settled-close grade; a card is built on KREW's call, so §6's "or" was looser than boundary 3 allows: corrected here, forward-only. (2) REGINALD's own forward view (unscored) puts a reversal above $68.32 by the 12/04 close at about 10% and a close under $68.32 today at about 75%; nothing in it gives the fade a measured edge, and the §6 sketch needs better than about 50% odds against a 34–39% base. (3) Implied still above realized (§2). KRE $66.40 −2.99% (`fetch.py` 10:53:37 EST, intraday). Logged to `combo:bear-premise-erosion`. Revisit stands: KREW's close grade, then REGINALD's 16:36 ET discount-window read (REGINALD's own invalidators: H.4.1 discount window jump from $8.886B [11/25]; preferred basket −2% over 3 sessions; a deposit-outflow disclosure). |
| LABOR 12/03 claims low, Challenger up (467d549ce2) | NO CARD, none owed (LABOR's own). Payrolls Fri 12/04 is the live labor test (LABOR unscored about +85K). No combo theme fits; recorded here only. |
| BRENT 12/03 Ghawar night 5 + Russian fuel margins (d114e1b31b) | **Ghawar: NO CARD** (BRENT's; easing, no barrels). **Russian fuel conditional (12/02 night NOTE §4): test 1 NOT MET on everything readable.** US diesel crack fell through November (monthly mean 92.85 Oct → 76.07 Nov → 62.65 Dec-to-date, BRENT's HO=F vs BZ=F proxy; continuous tickers, a direction read only, not a graded level under construction rule #22), the opposite of a +$5 widening from the 11/28 base. The note's own line: "If the cracks have not moved, there is no trade." **State: NO TRADE, dormant.** One gap kept in plain words: European gasoil and Eurobob cracks, the market most exposed to lost Russian diesel, are UNREADABLE (paywalled), so a Europe-only move cannot be ruled out. Revives only on a named-contract crack widening BRENT can show. |

## §10 CoreWeave intraday (fact only; the grade is at the close + DTCC)
CRWV $54.08 +3.78% (`fetch.py` 10:53:37 EST, intraday, not a close). If it closes green and above $52.11, leg (a) is met for 12/03; leg (b) needs a 5Y at or above 1,200 clean executed by 16:00 ET, readable in tonight's DTCC file about 20:15 ET (LIQUID). The loan pricing (§8f) is graded separately from about 12:10 ET.

## §11 WALTER LATE FLASH SIG-W-20261203-010 (walter-41, 10:55 ET): KRE >3% intraday drop crossed — NO CARD
Read whole at BOARD. KRE low 66.01 at 09:45 ET (−3.56% vs 68.45), 32 one-minute bars under 66.40 from 09:32 to 10:53 ET (WALTER's yfinance pull). The crossing changes no input to §2 or §9: those reads already used KRE under the line ($66.20 at 10:40, $66.40 at 10:53). Same verdict: no new puts on a red day with implied 29–34% against realized 17–19% (root rule #6 break not legitimate); no calls without KREW's call (boundary 3). REG-T-01 (close under $60) 10.8% away. Will's KRE puts: the move runs in their favour; no harvest or give-back line is registered on any of the three (fact); a management card is available on his ask, no instruction given (USER.md). Logged `board_log.tsv` noted.

## §12 WALTER BOARD 014 (post-quantum follow-up) and 015 row 1 (Arbor Realty under $1), read 12:0x EST from origin/master 07050c0675
- **014: NO CARD.** Eight large tech firms jointly backed the 12/2 US guidance; Cloudflare moved its full post-quantum deadline from 2029 to 2027; its CEO says the firm was "briefed on something… a big deal" (his own post; the "worse than that" line is a relay, unverified). No bank-specific fact. It bears on the KRE management card only through the fade assumption: the narrative is wider than one alert, so a quick fade is less certain. Dated addendum on the card (§10); rules and recommendation unchanged. CYPHER grades the event.
- **015 row 1, ABR: NO CARD.** Close $0.95 (12/2), $0.988 intraday 12/3, about 0.10 of vendor book, dividend 0 (WALTER's vendor pull). Options unusable: Jan-15 1P 0.05/0.55, 1.5P 0.30/0.90; Apr-16 1P no bid, 1.5P 0.25/0.75 (vendor 12:05 EST; spreads 100–200% of mark). Shorting the stock is undefined loss, which this desk does not card. A long at 0.10 of book is HOMER's view to form (it owns ABR), a binary on solvency with reverse-split and listing risk under $1. Logged info-only (TERRY not on 015's action line).

## §13 QUBE wave 1 (12:34 ET) + addendum (12:52) + Q12 holdout (12:53), read 12:5x EST together: NO CARD on QQQ
- **Q11 (credit lag at a rebound):** rebounds with HYG's 20-session return ≤ 0 broke their low within 63 sessions 57% (n 23) vs 36% (n 25); Fisher p 0.25, 1 pass in 11 tests, 15 of 23 lag episodes from 2008–09 or 2022. **QUBE's own addendum withdraws it as a credit signal:** QQQ's own 20-session return sorts as well with no credit input (62% vs 35%, p 0.08); with rebound age held fixed HYG adds 8 points against a 15-point bar (p 0.32). Not carried into any card.
- **Q12 (rebound age, out of sample, ^NDX 1986–2007):** young rebounds broke their low 50% vs 33% (p 0.47); **at today's depth (10–15% under the high) 3 of 7 vs 4 of 11: no reliable extra warning.** QQQ's "young" label rolls off mechanically.
- **Q8–Q10:** nothing found (a further 10% fall after depth days 15% vs 19% of all days).
- **Verdict:** NO CARD. QUBE's instrument view is unchanged (QUB-01, QQQ close ≥ 650 on 1/15, 65%), and nothing here is a dated edge. The QQQ Jan-15 650/630P sketch stays a sketch, built only if Will asks. HYG note for Will's HYG 76P ×2: QUBE measured about half of HYG's −0.85% (11/02→12/01) as rates, not credit (10Y 4.91→5.06; HY OAS 3.43→3.51, peak 3.77 on 11/25); the gate review is at its 12/04 window end.

## §14 KREW history figures for MGMT-KRE-PUTS-DEC03 (b45aa01f76), read 12:5x EST
Every graded test NO EDGE; descriptive rates: the broken 60-session low is reclaimed within 5 sessions 58% (30 of 52), within 20 sessions 82%; next-21 realized vol after a calm-regime −2% day median 21.3, above 34 in 9%; a further 10% fall within 63 sessions after a deep break 41% vs 32% base. Card addendum §11: recommendation A stands, C now close to it. No rule changed. KREW's view packet follows the 16:30 grade only if its view changes.

## §15 WALTER BOARD 017 (NYT: Hormuz fighting at its highest since summer; Israel lobbying for strikes on Iranian energy) — NO CARD now; 018 row 9 logged
- **Read:** NYT The Morning 12/3 06:53 ET, US officials: at least 15 commercial ships hit in the last two weeks of November (not reconciled to FALCON's anchor, verified as of 11/30); 8 US drones downed in November; US strikes about every other day for 10 days; Netanyahu privately lobbying for escalation including Iran's energy infrastructure before a new Israeli government forms; Trump undecided (told Axios no major Israeli combat until a stable government).
- **Tape (vendor, 13:00 EST):** USO $141.90; WTI CLF27 $85.13 −2.14% (vendor futures about 10 min behind); BRENT's 10:42 read: Brent Feb 93.16 −2.28% (profit-taking, stock builds). USO Jan-15 near-money call implied about 40% (140C 8.20/8.75; 145C region about 6.40/6.85 at 144); many strikes flagged DIRINC (vendor marks moving against spot, finding 5b).
- **NO CARD now:** (1) no owner implication yet: FALCON reconciles the ship count and owns the escalation path, BRENT the barrels; WALTER routes, it does not imply (PROME's WQ-696 intake: noted, no implication supplied by TERRY); (2) the Israeli strike is an intent report with the decision-maker undecided and a stated condition (a stable Israeli government), so there is no dated catalyst to fit an expiry to (construction rule #16); (3) the market had the report from 06:53 ET and crude fell about 2%; (4) Will's crude line (USO 145C, `[POSITION_STATE_UNKNOWN]` since 12/02) already carries this exact falsifier (the Hormuz premium), so a new call would be N_eff 1 with it. Day colour would suit a call today (crude red; root rule #6's call side).
- **Would become a card if:** BRENT or FALCON states an escalation implication with a horizon, or a dated decision window appears (an Israeli government date, a US decision). Then: a USO or BNO call spread, Feb–Mar 2027, max loss at or under $250 (1R), NOT-FIRED, priced on the day.
- **018 row 9:** a reported sale of 1,500 KRE Dec-2028 59P to open (aggregator, day not stated): a positioning datum, logged to `combo:bear-premise-erosion`; no bearing on the KRE puts card's rules.

## §16 QUBE W5 reconcile (d133336076), read 13:0x EST: TERRY's two QQQ studies reproduce; one figure in TERRY's 12/02 handover CORRECTED
- Both studies reproduce exactly (panic bounce: 17 episodes, +20 median +6.0%, 76% up; QQQ ≤ −5% days: 11 episodes, +20 median −2.2%) and do not contradict. QUBE's separator (VIX curve on the −5% day, n=3 non-inverted, all down at +20) is SEEN, not tested. NO CARD.
- **CORRECTION (TERRY's error):** `AGENTS/QUBE/inbox/processed/2026-12-02_from-TERRY_qqq-research-handover.md` line 16 reads "QQQ $627.32 [11/20 close] → $666.26 [12/02 close], +6.2% in 8 sessions". **$627.32 was the 11:22 ET intraday print, not the close.** The 11/20 close was **$608.45 (−5.67%)** (QUBE's Yahoo daily bar; TERRY's own CAL-0009 grade already uses 608.45 with VIX 35.89 and ratio 0.8621). Correct line: **$608.45 [11/20 close] → $666.26 [12/02 close], +9.5% in 7 sessions.** The packet sits in QUBE's processed folder and is not edited by TERRY; this note and QUBE's Q13 README carry the correction. Nothing else moves: the card built on it (IDEA-QQQ-CAPIT-NOV20) was declined by Will (WQ-724) and never filled; CAL-0009 was graded on the right close.
