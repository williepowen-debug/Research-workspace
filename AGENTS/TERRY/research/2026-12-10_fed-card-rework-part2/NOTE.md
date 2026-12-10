# Fed card rework, part 2 of 2 (IDEA-FED-NOJANHIKE-DEC08; WQ-870 RULED REWORK; DOCKET line 1560)

**Written:** 2026-12-10 09:37 ET started, finished 10:2x ET (`date`), TERRY, Claude Code, Claude Opus 5.5, desktop (PROME wake prome-82). **State: DONE.** Part 1: `research/2026-12-09_fed-card-rework/NOTE.md`. Packet to PROME: `PROME/inbox/2026-12-10_from-TERRY_fed-card-part2-wq870.md`. Will's word (WILL_QUEUE row 870): *"870: Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy."*

**Nothing is approved. No order, account or venue follows from this note.**

## 1. The answer in one paragraph

**The card is dead by its own letter.** The 12/10 inflation print did not kill it: core rose 0.245% (0.2 rounded), under HENRY's 0.4 line. But the card's other cancel line, "January hike odds above 65 on ORACLE's dated read", is crossed on every reading of it. At ORACLE's 10:15 ET read, Kalshi was at 72 and Polymarket at 72.5, and both were above 65 before the print too. The open question from 12/09 (which venue, which read time) no longer decides anything. TERRY recommends no order and a paper record. The one thing that is Will's: a NEW card without the 65 line. TERRY does not recommend one (section 7).

## 2. The November CPI, verified at the primary

TERRY read `api.bls.gov` (v1 timeseries, one POST, 09:05 ET 12/10). The index levels match PROME's brief, HENRY's packet and WALTER SIG-W-20261210-003.

| Series | Nov 2026 | Oct 2026 | Month on month | Note |
|---|---:|---:|---:|---|
| Core CPI, SA (CUSR0000SA0L1E) | 340.732 | 339.900 | **+0.245%** (BLS one-decimal: 0.2) | 3 months annualized 3.56% (Aug 337.765) |
| All items, SA (CUSR0000SA0) | 337.196 | 337.476 | −0.083% | |
| All items, NSA (CUUR0000SA0) | 336.040 | | | +3.68% on the year (Nov 2025 324.122) |
| Core, NSA (CUUR0000SA0L1E) | 339.968 | | | +2.89% on the year (Nov 2025 330.425) |

Percentages are TERRY's arithmetic from the index levels. BLS's published one-decimal text was not read: www.bls.gov is on the stop list. No rounding basis takes 0.245 to 0.4.

## 3. The ONE cancellation rule, graded

**Version 2** (HENRY's, adopted by TERRY in part 1; HENRY confirmed it on 12/09 and again 12/10): **void before any entry if (a) the 2027 median dot is above 4.125 AND November core CPI is 0.4% or more month on month as first published; or (b) Kalshi `KXFEDDECISION-27JAN` Hike 25 reads above 65 on ORACLE's 10:15 ET dated read of the order day.**

| Leg | Read | Grade |
|---|---|---|
| (a) dot above 4.125 | 4.625 (SEP 12/09) | MET |
| (a) core CPI 0.4 or more | +0.245% (0.2) | **NOT MET** |
| (a) as a whole | needs both | **NOT MET** (HENRY concurs) |
| (b) Kalshi Hike 25 above 65, ORACLE's 10:15 ET read 12/10 | **72** (bid/ask 0.72/0.74; read 10:15:52 to 10:15:55 ET, matching the scheduled read of record, ORACLE commit 46b7bc9b74; KB-ORC-221) | **MET** |
| **Rule as a whole** | (a) OR (b) | **VOID** |

**Version 1** (as built): HENRY's kill with the further-firming wording leg, OR "January hike odds above 65 on ORACLE's dated read" (no venue, no time). The kill cannot fire this cycle (no wording; core 0.2). **The odds line is crossed on every reading:**
- Kalshi: above 65 since the minute ending 14:02 ET 12/09; hourly closes 66 to 69 since; 67 before the print, 72 at 10:15 ET.
- Polymarket: at or above 65.5 at every 30-minute point since 14:30 ET 12/09; 66.5 before the print, 72.5 at 10:15 ET.

**So both versions say VOID today.** The venue and read-time choice that part 1 left to Will (leg (b)) decides nothing at this read. It matters only for a card written going forward.

## 4. Updated probability (dated)

| Source | January +25 hike | Time and basis |
|---|---|---|
| Kalshi Hike 25 | **72** (NO bid/ask 0.26/0.28) | ORACLE 10:15 ET 12/10 |
| Polymarket Hike 25 | **72.5** (NO about 0.27/0.28) | same |
| Venues before the print | Kalshi 67, Polymarket 66.5 | ORACLE about 08:29 ET 12/10 |
| Fed funds futures | about **76%** (HENRY, (Feb − Jan) / 21.77 bp, 08:56 ET); about **78%** (ORACLE, Jan and Feb solved together, 10:05 ET) | vendor last trades, not settlements; a size of move, not odds |
| HENRY (DISCRETIONARY, unscored) | **0.42** (12/09 0.55; applies his pre-print conditional "0.2 or less → about 0.42" as written) | 12/10 09:1x ET |
| HENRY HEN-66 (scored, unchanged) | 0.40 | 12/08 |

**What moved:** the soft core print moved the crowd UP 5 to 6 points and HENRY DOWN 13. Initial claims printed in the same minute (193K, week ended 12/05; FRED via WALTER), so ORACLE does not pin the move on CPI alone. The gap between HENRY's 0.42 and the crowd's 0.72 is now 30 points. It rests on HENRY's unscored history (n = 6 revised-data episodes) and a funding-lapse data blackout (HAWK: lapse from Sat 12/12 about 35%).

## 5. Exact payoff (TERRY arithmetic; fee 0.07 × P × (1 − P) per contract VERIFIED from Kalshi's CFTC self-certification of 2026-10-14; rounding UP to the cent on the order total UNVERIFIED)

| NO price | Contracts | Cost | Fee | Max loss | Max gain | Break-even | Expected at p_NO 0.58 (HENRY) | at 0.43 (halfway) | at 0.28 (crowd) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **0.28 (Kalshi ask, 10:15 ET)** | 1,699 | $475.72 | $23.98 | $499.70 | $1,199.30 | 29.41% | +$485.72 | +$230.87 | −$23.98 |
| 0.31 (Kalshi, 12/09 14:08 ET) | 1,538 | $476.78 | $23.03 | $499.81 | $1,038.19 | 32.50% | +$392.23 | +$161.53 | −$69.17 |
| 0.48 (the card's cap) | 1,005 | $482.40 | $17.56 | $499.96 | $505.04 | 49.75% | +$82.94 | −$67.81 | −$218.56 |

- NO on Hike 25 also wins on a hold, a cut or a +50 move (+50 priced 3 on Kalshi, 1.25 on Polymarket).
- At the crowd's own odds the position loses the fee. Every dollar of edge is HENRY's discretionary 0.42.
- p_NO 0.58 is 1 − 0.42; it ignores the small +50 share NO also wins, a few tenths of a point.

## 6. Costs: verified and not

| Cost | State |
|---|---|
| Kalshi base taker fee 0.07 × P × (1 − P) per contract | VERIFIED (Kalshi's own CFTC self-certification, 2026-10-14, via ORACLE's saved excerpt) |
| Kalshi rounding rule | UNVERIFIED (kalshi.com closed to automation, bot challenge 12/09) |
| Kalshi maker fee on this series | UNVERIFIED |
| Robinhood's own charges on event contracts | UNKNOWN; only Will can see them |
| Polymarket | moot (no venue; US access not established) |

## 7. Futures against the venues, in plain words (on HENRY's corrected figure)

- **The venues price the decision.** A contract pays $1 if the Fed does one named thing in January.
- **Fed funds futures price an average rate.** February's contract pays on February's average overnight rate. Turning it into "odds" assumes where the rate sits with no hike: each 1 bp of error moves the answer about 4 points.
- **HENRY's correction:** his 12/09 figures (60 and 68) subtracted part of the hike twice. On the corrected method the futures read about 69 and 78 on 12/09 and about 76 at 08:56 ET 12/10, in line with ORACLE's 78.
- **Most of the remaining gap is the +50 tail.** The futures count a 50 bp hike as double. Size-weighting Kalshi's own book (Hike 25 at 72, Hike 50 at 3, cuts at 1 and 1) gives about 18.75 bp, or 75% of a quarter point. That is 1 to 3 points from the futures' 76 to 78. Polymarket's book gives about 72%. TERRY arithmetic.
- **The rest is unmeasured:** a hedging premium in February, venue frictions (fees, capital tied up to 1/27, the favourite-longshot pull), and the effective-rate drift. The first effective-rate print in the new range (for 12/10) publishes Fri 12/11 about 09:00 ET (ORACLE).
- **Which number the card is measured on:** the venue price, because that is what it pays on. The futures are a cross-check, and today they agree with the venues; both stand against HENRY.

## 8. Placeability and recommendation

- **Placeable by Will?** Not as things stand: no confirmed venue. Whether his Robinhood account lists this contract is unchecked and his to look at (row 869 as corrected). TERRY does not write "cannot be placed".
- **TERRY's recommendation:** (1) **record the card VOID by its own cancel line**, held, not re-litigated (durable finding 12); (2) **no order and no capital**; (3) keep a **paper record**: the counterfactual as built, frozen at ORACLE's 10:15 ET read (NO 0.28 on Kalshi, 1,699 contracts, max loss $499.70, max gain $1,199.30), graded at the 1/27/2027 statement, so the 65 line's cost becomes a datum.
- **What is Will's to rule, and only this:** whether he wants a NEW card that drops the 65 line (a live bet on HENRY's 0.42 against both venues and the futures). That is a new risk line, not a rework, and it needs a venue he can use. **TERRY does not recommend it:** the edge is one desk's unscored, discretionary view, 30 points from a crowd that the futures now confirm; and the 65 line exists to say "the crowd has decided; we are wrong". Dropping it after it was crossed is the move this desk's rules call relaxing a guard to make a trade fit. If Will wants the idea kept anyway, the honest form is a WORTH_A_LOOK row with the odds locked (his 12/03 word), not an order.

## 9. CAL-0019 graded by its own rule (C10: own forecast, own written rule; no level, operator, instrument or consequence changed)

- **Event as locked 12/08 16:01 EST:** "After the 2026-12-10 08:30 ET CPI print and with HENRY's kill not fired, NO on the January 2027 FOMC +25 bp leg trades at or below 48c (YES at 52 or more) on Kalshi or Polymarket, by 2027-01-26 16:00 ET."
- **Observation:** HENRY's kill not fired (leg (a) NOT MET); Kalshi YES 0.69 by 08:38 ET and 0.72/0.74 at 10:15 ET 12/10 (NO 0.26/0.28); Polymarket 69.5 by 08:40 ET, 72.5 at 10:15 ET (ORACLE KB-ORC-221).
- **Grade: 1, Brier (1 − 0.60)² = 0.1600.**
- ⚠️ The forecast event was written without the card's odds line, so it "fired" while the card is void on that line. The trigger forecast grades the price path only, never the trade (the row's own note). This is a construction lesson for the next card: a trigger forecast should carry every do-not-trade line, or say plainly that it omits one.
