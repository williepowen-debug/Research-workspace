# Fed card rework, part 1 of 2 (IDEA-FED-NOJANHIKE-DEC08; WQ-870 RULED REWORK; DOCKET line 1560)

**Started:** 2026-12-09 15:58 ET (`date`), TERRY, Claude Code, Opus 5.5, desktop (PROME wake prome-e4). **State: STARTED, NOT FINISHED, by design.** Will's word (WILL_QUEUE row 870, verified at line 69): *"870: Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy."* The CPI is Thursday 12/10 08:30 ET, so nothing here is the final packet. Part 2 is written after ORACLE's 12/10 10:15 ET read and HENRY's post-CPI figure, and goes to PROME by Fri 12/11.

**Nothing is approved. No order, account or venue follows from this note.**

## 1. What is on the record after the 12/09 statement (dated)

| Item | Figure | Source and time |
|---|---|---|
| Decision | +25 bp to 4.00 to 4.25, 12-0; no further-firming sentence | Fed statement; HENRY 14:00 to 14:03 ET, ORACLE 19:07Z, PROME 14:06 ET (three reads agree) |
| 2027 median dot | 4.625 (8 at 4.875, 9 at 4.625, 1 at 3.625) | same |
| HENRY January hike odds | 0.55, DISCRETIONARY and unscored (HEN-66 stays 0.40, scored) | HENRY packet 12/09 14:1x ET |
| HENRY's CPI-conditional odds | core 0.4+ → about 0.70; 0.3 → about 0.58; 0.2 or less → about 0.42 | same |
| Kalshi `KXFEDDECISION-27JAN` Hike 25 | 69 (bid/ask 0.69/0.70), above 65 since the minute ending 14:02 ET | ORACLE 14:15 ET packet |
| Polymarket Hike 25 | 64.5 (touched 65.5 twice) | same |
| NO on Hike 25 | about 0.31 on Kalshi; about 0.36 to 0.38 on Polymarket | same |
| Fed funds futures | ORACLE two-contract solve: about 78% after the statement. HENRY: 72% raw, about 60% net of a 3 bp basis he infers | ORACLE 14:15 ET; HENRY 14:1x ET |
| Kalshi base taker fee | 0.07 × P × (1 − P) per contract, from Kalshi's own CFTC self-certification of 2026-10-14 | ORACLE excerpt `AGENTS/ORACLE/domain/sources/2026-12-09_kalshi-cftc-filing-2026-10-14-taker-fee-excerpt.txt` |
| Venue | Will trades on no prediction venue today; he holds a Robinhood account whose event-contract access is unchecked | WILL_QUEUE row 869, with PROME's 11:25 ET correction |

## 2. Is the card as built dead by its own lines? (plain answer)

The card's "Do NOT trade if" line (card line 33) has two parts.

**Part one, HENRY's kill**, as the card words it: the statement "keeps further firming language WITH a 2027 median dot above 4.125", AND core CPI 0.4% or more on 12/10.
- By the card's letter, the wording leg is NOT met: the statement has no further-firming sentence.
- HENRY, who owns the kill test, grades leg 1 MET on the dot test alone (4.625 against 4.125) and says the kill figure is one: a 2027 median dot above 4.125.
- Either way the kill has NOT fired today: its CPI leg prints tomorrow. Under HENRY's reading a core print of 0.4 or more fires it; under the card's letter nothing on Thursday can fire it.
- The two wordings differ. The owner of the test is HENRY, so the rework will carry HENRY's form (see § 4). That is a wording reconciliation for Will to see, not a quiet edit.

**Part two, the odds line:** "January hike odds read above 65 on ORACLE's dated read". It names no venue and no read time.
- Kalshi, the venue the card prefers, has read above 65 since 14:02 ET (69).
- Polymarket has not (64.5).
- ORACLE's own dated read for 12/09 in ORACLE's sense (its first pull of the day, 10:15 ET) was 54.5 and 58, under the line.

**TERRY's answer:** read the way that fails safe (any venue, any dated ORACLE read), **the card as built is VOID since 14:02 ET on Kalshi**. Read narrowly (ORACLE's 10:15 ET daily read), it is not yet void, and ORACLE's 12/10 10:15 ET read decides. TERRY does not pick the narrow reading to keep its own card alive: an ambiguous guard is read the way that blocks. **So as built, the card is dead or one read from dead, and Thursday's CPI can kill it a second way.** The 48¢ cap is no longer the binding term; NO trades near 31¢.

## 3. Does any version of the idea survive? (first view; final after the CPI)

The economics changed shape. NO now costs about 31¢ instead of 45¢, so a win pays about $2.08 per $1 at risk instead of about $1.08.

- **The gap is still there, but its source changed.** HENRY's own figure moved 15 points toward a hike (0.40 → 0.55) in one day. The venues moved 11 to 15 points. HENRY's no-hike side is about 0.47 (1 − 0.55, plus about 2 points for a +50 move, which NO also wins); Kalshi's NO is 0.31. Shrunk halfway to the crowd, as the card does, that is about 0.39.
- **What keeping it alive would take.** The card's 65 line was written to mean "the crowd has decided; we are wrong". Removing or raising it after it was crossed, to keep a card alive, is the move this desk's rules call relaxing a guard to make a trade fit. TERRY will not do that as an edit. A version without that line is a NEW card with a new risk line, and only Will can choose it.
- **What survives cleanly is a paper record.** TERRY agrees with PROME's suggestion: freeze entry terms at a dated read after the CPI and grade the result at the 1/27/2027 statement as if placed, no order, no capital. TERRY proposes to paper-track two lines so the 65 rule itself gets graded:
  1. **As built:** record it VOID (fail-safe reading) and grade the counterfactual anyway (what a NO bought at the 12/10 read would have paid at 1/27). This makes the guard's cost a datum (durable finding 12: a fired kill is held, not re-litigated).
  2. **Rework variant (paper only unless Will says otherwise):** NO on Kalshi Hike 25 at the 12/10 10:15 ET ask; kill = HENRY's one figure (dot above 4.125, already met) AND core CPI 0.4 or more; no odds line. Graded at 1/27.
- **Placeable by Will?** Not as things stand: no confirmed venue. Whether his Robinhood account lists this contract is unchecked and his to look at. TERRY does not write "cannot be placed".

## 4. ONE cancellation rule (draft, to reconcile with HENRY after the CPI)

> **Before any entry, the card is void if (a) November core CPI, month on month as first published by BLS on 12/10, is 0.4% or more (the dot leg, a 2027 median dot above 4.125, already met on 12/09 by HENRY's grade); or (b) Kalshi `KXFEDDECISION-27JAN` Hike 25 YES reads above 65 on ORACLE's 10:15 ET dated read of the order day.**

- Names one venue (Kalshi, the one the card prices and whose fee is confirmed) and one read time (ORACLE's routine 10:15 ET pull).
- Leg (b) as drafted is ALREADY above 65 (69 at 14:08 ET 12/09). If it is still above 65 at 12/10 10:15 ET, the card as reconciled is void on Thursday morning whatever the CPI does.
- **HENRY CONFIRMED leg (a)** by packet 12/09 16:0x ET (`inbox/processed/2026-12-09_from-HENRY_one-cancellation-rule.md`): the same two legs, with the source rule: BLS's figure as first published, read from a wire or Will (www.bls.gov is closed to automation), FRED `CPILFESL` as cross-check, BLS governs where they differ. HENRY dropped the wording leg after seeing it did not occur and says so; the change makes the kill easier to fire, against his own case. TERRY adopts it for the rework. Will chooses whether leg (b) stays.
- **Part 2 shows Will BOTH versions of the kill** (PROME 12/09 16:2x ET): dropping the wording leg changes the operator of a kill rule on a card he has seen. Version 1, as built: wording leg AND dot above 4.125 AND core CPI 0.4+ (cannot fire this cycle: the statement carries no guidance either way). Version 2, adopted by TERRY: dot above 4.125 AND core CPI 0.4+. It is his to accept with the card. The CPI figure comes from a wire relay, FRED `CPILFESL` or Will; www.bls.gov is closed to automation.

## 5. Exact payoff (TERRY arithmetic; the base fee 0.07 × P × (1 − P) is verified, the rounding rule is not: rounded up to the cent on the order total here)

| NO price | Contracts | Cost | Fee | Max loss | Max gain | Break-even | Expected at p_NO 0.39 | at 0.47 | at 0.31 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.48 (the card's cap) | 1,005 | $482.40 | $17.56 | $499.96 | $505.04 | 49.75% | −$108.01 | −$27.61 | −$188.41 |
| 0.36 (Polymarket area; moot, no venue) | 1,329 | $478.44 | $21.44 | $499.88 | $829.12 | 37.61% | +$18.43 | +$124.75 | −$87.89 |
| 0.31 (Kalshi, 14:08 ET) | 1,538 | $476.78 | $23.03 | $499.81 | $1,038.19 | 32.50% | +$100.01 | +$223.05 | −$23.03 |

- The reviewer's figure reproduces: at 48¢ and the card's old 53%, expected +$32.69 (PROME's arithmetic, matched).
- At the market's own odds every row loses the fee: the edge is only HENRY's unscored view.
- **Not final:** prices move on the CPI; part 2 re-prices from ORACLE's 12/10 read.

## 6. Costs: verified and not

| Cost | State |
|---|---|
| Kalshi base taker fee 0.07 × P × (1 − P) per contract | VERIFIED from Kalshi's own CFTC self-certification (2026-10-14), via ORACLE's saved excerpt |
| Kalshi rounding rule (secondary sources: up to the cent) | UNVERIFIED: kalshi.com is closed to automation (bot challenge, 12/09; `PROME/registry/SITE_STOPS.md`) |
| Kalshi maker fee on this series | UNVERIFIED |
| Taker rebate program | Not applicable to a retail account (ORACLE) |
| Robinhood's own charges on event contracts | UNKNOWN; only Will can see them in his account |
| Polymarket | moot (no venue; US access not established) |

## 7. Futures against the venues, in plain words

- **The venues price the decision.** A Kalshi or Polymarket contract pays $1 if the Fed does one named thing at the January meeting.
- **Fed funds futures price an average interest rate.** The February contract pays on the average overnight rate in February, a month wholly after the January meeting. To turn that into "odds of a hike" you must assume where the overnight rate would sit with no hike. Each 1 bp of error in that assumption moves the answer by 4 points.
- **Why ORACLE says about 78 and HENRY about 60.** Same contract, different assumption. ORACLE solves the January and February contracts together. HENRY notes that the January contract already sits about 3 bp above where the overnight rate should be (4.14), although a January hike can move it by only about 3 bp (4 of 31 days fall after the meeting); he reads those 3 bp as drift inside the range plus a risk premium that also sits in February, and removes them. 3 bp × 4 points = 12 of the 18 points between them. The other 6 are read time: HENRY used February at 95.68 (14:0x ET), ORACLE 95.665 a few minutes later, 1.5 bp apart. HENRY labels the 3 bp his inference, not a measured premium.
- **Why the venues sit between.** After the statement: Polymarket 64.5, Kalshi 69, HENRY's futures reading about 60, ORACLE's about 78. The statement narrowed the gap (ORACLE: 12 to 15 points before, 9 to 13 after).
- **Which one the card is measured on:** the venue price, because that is what the contract pays on and what a buyer pays. HENRY's odds are the thesis. The futures are a cross-check only, never the card's odds, because they mix the hike question with where the overnight rate sits in its range.

## 8. Still owed for part 2 (after 12/10 08:30 ET)

1. The core CPI print (BLS, first published; www.bls.gov is closed to automation, so HENRY's or WALTER's read).
2. ORACLE's 12/10 10:15 ET dated read, both venues, with the NO ask.
3. HENRY's post-CPI January odds and his confirmation of the one-rule wording.
4. Re-price § 5 at that read; state the paper record's frozen terms; send one packet to PROME by Fri 12/11.
