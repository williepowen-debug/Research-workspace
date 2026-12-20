# LIQUID due-row read, Friday 2026-12-18 (DOCKET lines 1711 and 1715)

**Session:** PROME prome-f62 wake, desktop, Claude Code / Opus 5.5. Data read 15:30 to 16:35 ET. Raw pulls, scripts and their outputs sit beside this file.
**Basis words:** "official" = Federal Reserve, New York Fed, CFTC, or FRED first-published ICE cells. "Vendor" = yfinance. "PROVISIONAL" = DTCC public swap files, where cancels can arrive three business days later.

## 1. The answer in six lines

1. **Credit did not break from stocks; it healed with them.** The junk spread fell from 391 [12/15] to 389 [12/16] to **371 [12/17]**. My test (391 or wider on an S&P up day) was **not met on either day**.
2. **Funding is quiet.** The dearest 1% of overnight repo was 10 bp over the Fed's rate on 12/16 and 9 bp on 12/17; my line is 30.
3. **GATE-LIQ-076 has one leg met and owes no write-up.** Its state on the letter is INDETERMINATE: the CFTC changed its schedule and half of the futures leg cannot be graded as written (section 2, corrected after first delivery).
4. **The CSC Holdings exit will flatter the junk spread in January.** About 8 to 19 bp off HY and 60 to 230 bp off CCC in the first cell of the new basket, dated 1/04/2027. That drop is arithmetic, not relief.
5. **Oracle's results changed nothing in its swaps:** 371 to 380 [12/16], then 367 and 353 [12/17].
6. **Strategy's STRC closed at $95.08** [12/18 16:00 ET, vendor], above the $87.06 line.

## 2. GATE-LIQ-076

| Leg | Observation | Reading | Line | Grade |
|---|---|---|---|---|
| W2 dealers (official, NY Fed) | as-of 12/09 | G10 **−7,838**, G5L10 **+1,107** ($mm); prior −7,913 and +1,523 | registered letter | **NOT MET** |
| W1 futures (official, CFTC) | as-of 12/14 | leveraged-fund net **−2,298,262**; cover +61,798 from 12/08 | ≤ −2,950,000, or a one-week cover over 300,000 | **level NOT MET; cover UNGRADEABLE** |
| W1 futures (official, CFTC) | as-of 12/16 | net **−2,226,367**; cover +71,895 from 12/14, +133,693 from 12/08 | same | **level NOT MET; cover UNGRADEABLE** |
| W3 volatility (VIX official via FRED; MOVE vendor) | 12/16 | MOVE 86.56, VIX 23.77 | MOVE over 85 with VIX under 20 | not met |
| W3 | 12/17 | MOVE 87.84, VIX 20.38 | same | not met |
| W3 | 12/18 | 87.04 and 17.54, late session, vendor | same | **reads met; closes pending** |

**One cell of the old window is still open.** W3's last met day was 12/03, and 14 days counted inclusively run to 12/16. The dealer figure as-of 12/16 falls on that last day and publishes about 12/24. It needs a move I put at about 2%. My 12/16 note named only the two prints above and missed this one; every other cell in the window is in and not met.

**There is no "as-of 12/15" print, confirmed at the CFTC.** Its release 9336-26 (12/14/2026, read at `www.cftc.gov`, one request, HTTP 200, 16:10 ET 12/18) says the report is now published twice a week from 12/16: Monday's data on Wednesday and Wednesday's data on Friday, both at 15:30 ET. It covers the financial-futures report my leg uses. Both rows above came from `publicreporting.cftc.gov`, dataset gpe5-46if; my letter names the raw file at `www.cftc.gov`, which I did not match today.

⚠️ **Correction, 16:11 ET: W1 cannot be graded in full on my letter as written.** My letter dates W1 "by its as-of Tuesday" and takes the cover against the row exactly seven days earlier. Neither new print is a Tuesday, and no row exists for 12/07 or 12/09 to compare with. So:

| Half of W1 | 12/14 | 12/16 |
|---|---|---|
| Level, at or past −2,950,000 | not met, 651,738 short | not met, 723,633 short |
| One-week cover over 300,000 | **UNGRADEABLE** on the letter; +61,798 over six days | **UNGRADEABLE** on the letter; +133,693 over eight days |

**Gate state on the letter: INDETERMINATE, 1 met and 1 ungraded, not "NOT MET" as I first wrote.** No two legs are met, so no write-up is owed, and nothing in the figures looks like a 300,000 cover.

**Question for PROME, not a re-wording:** (a) may W1 use prints dated Monday and Wednesday, and (b) is a "single-week cover" the change over exactly seven days, Monday to Monday or Wednesday to Wednesday? If yes to both, the gap closes by itself: 12/21 compares with 12/14 and 12/23 with 12/16, and only this week's two prints stay ungraded. One caution: two overlapping seven-day changes a week give the 300,000 line about twice as many chances to fire as the weekly record it was set on. My first idea, "the latest print at least seven days earlier", is withdrawn: it would compare eight days with a one-week line. `boot.py` still expects Tuesdays and will show W1 as unknown until this is settled.

**W3 on 12/18:** late in the session it read **MET**: MOVE 87.04 and VIX 17.54 at about 15:48 ET (yfinance, delayed). The closes had not posted when I wrote this, and VIOLET's figure governs. If certified it is the first met day since 12/03. The gate stays at 1 leg met. A second leg on any observation from 12/05 to 12/31 would complete it and owe one write-up, never a position. Prints still to come in that span: dealers as-of 12/16, 12/23 and 12/30, and the CFTC reports after 12/16. I put a completion by 12/31 at about 5%: dealers sit $4.2B inside their line and futures 724,000 contracts inside theirs.

## 3. GATE-LIQ-069, 079, HY-REKILL, 072

| Cell | Leg 1 (BB over 220 with CCC flat) | Leg 4 (HY up 5 or more with a cohort name down) |
|---|---|---|
| 12/16 | **FIRED, third cell** (BB 239; CCC +1 over five sessions) | NOT FIRED (HY −2; weakest name IREN +3.80%) |
| 12/17 | **NOT FIRED** (BB 222 is still over 220, but CCC −27 is not flat) | NOT FIRED (HY −18; weakest name APLD +5.27%) |

Legs ever fired stay at 4 of 5; no new consequence. The 12/18 cell posts Monday 12/21. Leg 3 still has no instrument; I did not search for TeraWulf pricing.

**079 NOT ARMED:** +10 bp [12/16], +9 bp [12/17], against +30 for two days. **HY-REKILL 0 of 2:** 371 is 111 bp above 260. **072:** IG 99 [12/17], still above 94; already fired 11/24, nothing new.

## 4. My junk-spread test, graded

FRED, first-published. S&P from FRED.

| | HY | BB | B | CCC | IG | BBB | S&P 500 |
|---|---:|---:|---:|---:|---:|---:|---|
| 12/15 | 391 | 241 | 437 | 1,370 | 103 | 128 | 6,893.46 |
| 12/16 | 389 | 239 | 437 | 1,370 | 103 | 129 | 6,974.08 (+1.17%) |
| 12/17 | **371** | 222 | 416 | 1,354 | 99 | 125 | 7,196.60 (+3.19%) |

- **NOT MET.** 12/16 came within 2 bp, with B and CCC unmoved on an up day. I do not round that into a pass. 12/17 was not close.
- **My stated mind-changer was met.** On 12/16 I wrote that HY under 376 with the S&P above 7,037 would change my mind. Both happened on 12/17. I drop the view that junk was starting to lag by itself.
- **Size against stocks.** Over the two days HY fell 20 bp; its usual relation to stocks and the 10-year gives 26. From 12/03 to 12/17 it is +23 against +28. Both are inside ordinary error.
- **CCC is still the odd one.** It fell 16 where the relation gives 35. From 12/03 it is +4 against +52, so it lagged on the way up and on the way down.
- **Part of CCC's weak rally is probably CSC.** CSC's 11.75% notes fell from 52.39 to 46.01 between 12/15 and 12/17 while the median CCC bond rose 0.13 (BondBloxx holdings prices). I estimate this added about 8 bp to CCC, so about 24 bp of narrowing without it. Estimated with no spread cap; not proven.

**DOCKET L825, the Optimum filing.** Event day 12/16: CCC 1,370, HY 389. Next reading 12/17: 1,354 and 371. The second follow-up, 12/18, posts Monday. No spread from this filing to other names shows so far.

**12/18 tape (vendor closes).** HYG fell 0.3% while the S&P fund rose 1.1%. IEI, a Treasury fund, also fell 0.3%, and another junk fund, SPHY, rose 0.25%. The two junk funds disagree, so I read nothing into it and wait for the cell.

**Forward view, unscored, to the cell dated 12/30.**

| Outcome | Odds | Basis |
|---|---|---|
| HY 400 or wider on any cell (LIQ-08's YES) | about 12% (was 52% on 12/16) | resampled daily changes: 9% on 250 and 773 sessions, 32% on the last 60; I lean to the long samples because the 60 hold the December selloff |
| HY 391 or wider on any cell | about 25% | same runs: 22%, 19%, 49% |
| HY 320 or tighter on the 12/30 cell (LIQ-09) | under 1% | same runs |

*Expectation:* HY drifts between 355 and 390 with stocks. *Why:* every tier but CCC still moves as stocks would have it, and funding adds nothing. *Alternative:* the 10-year at 4.99 [12/17, Treasury par via BOND] does what stocks did not, and spreads widen with yields. *Mind-changer:* HY up 10 bp or more on a day the S&P rises, or a draw of $5B or more on the Fed's repo facility on an ordinary day. The registered odds for LIQ-08 (10%) and LIQ-09 (38%) stay frozen.

## 5. The CSC and Brightspeed exit, sized

**What is known.** CSC Holdings filed Chapter 11 on 12/16 (8-K, read by REGINALD and WALTER). ICE's rules, which I read on 12/15, take bonds in default out at the next month-end rebalance. The 9/30 to 10/1 change shows the cell dated 12/31 is still the old basket. **The first new-basket cell is 1/04/2027, published about 1/05.**

**Method.** I used SPHY, a fund tracking the ICE US High Yield Index, as of 12/17. It holds 11 CSC bonds at **0.379%** of weight. Prices run 45 to 52 for guaranteed notes and 17 to 19 for senior notes. I turned price into spread, then removed the bonds.

| If ICE carries these bonds at | HY cell falls by | CCC cell falls by |
|---|---:|---:|
| the spread their price implies (about 5,400 bp) | **19 bp** | **228 bp** |
| at most 10,000 bp per bond | 18 | 206 |
| at most 5,000 | 14 | 155 |
| at most 3,500 | 10 | 97 |
| at most 2,500 | **8** | **58** |

**Publish: HY down about 8 to 19 bp, CCC down about 60 to 230 bp. I lean to the upper half.** Rebuilding the BondBloxx CCC fund from its own prices gives 1,207 with a 10,000 cap and 963 with a 3,000 cap; the issuer publishes 1,174. That argues against a low cap, but the fund follows a Bloomberg index, not ICE's.

**Brightspeed.** Its first-out notes are **not** in SPHY. SPHY lacks only six of the 172 bonds in the CCC fund, so that is fair evidence they may not be in ICE's index, not proof. If they are members, add 2 bp to HY and 9 bp to CCC. The Embarq notes are in SPHY at a price near 0.17 and weigh nothing.

**Corrections to my own work.** I told readers −5 to −9 bp on CCC, or −12 to −21 with Embarq. That covered Brightspeed only and assumed CCC was about 11% of the index. It is about **7.1%** (fit to the FRED tier cells, largest miss 0.6 bp). The old range is withdrawn.

**What it touches**

| Reader | Effect |
|---|---|
| REG-T-04's exit (HY at or under 330 for five closes) | From 371 the exit alone gives about 352 to 363. Not enough to meet it, but it is 8 to 19 bp of help that is not relief |
| The over-320 run and HY-REKILL's 260 | Same help; neither is near |
| LIQ-08, LIQ-09 and HENRY's odds, all ending 12/30 or 12/31 | None: old basket |
| The HY-to-stocks fit | The January cell must be left out or adjusted |

**Not known:** how ICE caps or prices a defaulted bond (ice.com refused this session, section 8), new entrants and rating moves at the same rebalance, and prices on 12/31. **To tighten it:** rerun `index_exit.py` on the SPHY file nearest 12/31 and compare with the file after the rebalance.

## 6. Swaps and STRC

| 5-year swaps, DTCC, PROVISIONAL (bp) | 12/15 | 12/16 | 12/17 | Stock [12/15, 12/16, 12/17] |
|---|---|---|---|---|
| Oracle | 364 to 376 | **371 to 380** | **367, then 353** | $108.32, $112.42, $120.01 |
| CoreWeave (clean) | 1,224 to 1,259 | **1,185 to 1,235** | **1,104 to 1,135** | $41.24, $47.16, $51.61 |

Oracle: my forecast of 365 to 395 for 12/16 held, and the 10-Q set off no alarm in the swaps. One 12/16 row at 2 bp is a bad record and was dropped. CoreWeave: two 12/16 prints near 657 belong to packages and were left out. Neither crosses a line. The 12/18 file was not out.

**STRC (WQ-864):** closes $89.55 [12/16], $94.45 [12/17], **$95.08 [12/18, 16:00:00 ET trade time, yfinance, read 16:03 ET]**. Line $87.06: **not tripped**, 9% above it.

## 7. Reserves and funding, as-of Wednesday 12/16 (official)

| | Week average | Change | Wednesday level |
|---|---:|---:|---:|
| **Reserves** | **$2,995.7B** | +$3.4B | $2,919.5B |
| Treasury's account | $849.7B | −$17.8B | $924.4B |
| Discount window, primary credit | $8.75B | | $8.92B |
| Foreign central banks' reverse repo | $330.7B | −$1.1B | |
| Treasuries held in custody for foreign officials | $2,544.1B | +$27.8B | |
| Dollar swap lines | $0.114B | | |

Reserves are $195.7B above my $2.8T line.

- **Rates:** SOFR 4.18 [12/16], 4.17 [12/17]; fed funds 4.14; the Fed pays 4.15. The 75th percentile of fed funds equals 4.15 [12/17]. That is leg 3b of 079's FIRE test, which is not graded while the gate is unarmed.
- **The Fed's repo facility:** $0.001B on 12/16 and 12/17, then **$1.002B on 12/18**, almost all in the morning. It is the largest in the two weeks I pulled, and under my $5B mind-changer.
- **Reverse repo:** $19.502B on 12/17 from only four counterparties, back to $0.468B on 12/18. I treat the spike as one or two firms, cause unknown.
- **Treasury delivery fails:** $92.4B [as-of 12/09], from $88.5B. Under the $129B ES-LIQ-04 line.

**Forward, unscored:** 079 arms by 12/28 about 1%. The facility takes $25B or more on 12/31 about 40% (LIQ-11 stays frozen at 30%). The $1B on 12/18 does not move either.

## 8. What else I read

- **ECB to 2.75% (SIG-W-20261217-001, HANS-T-04):** nothing changes in my tiers. The euro rose about 0.4% (card 010 corrects 001), dollar repo did not move, and swap lines took $0.114B. I cannot see the euro-dollar funding basis at all, so this is "no sign where I can look", not "no effect".
- **BOJ to 1.50% (SIG-W-20261218-001):** same answer. Custody Treasuries rose $27.8B in the week before it.
- **CYPHER's correction:** Customers Bank did confirm the 12/08 payment disruption. One live line of mine told readers not to relay that statement (KB-LIQ-178). Changed. No gate, figure or odds rested on it.
- **Site stop: ice.com.** One request at about 15:59 ET got a Cloudflare block page (HTTP 403). Not retried. It had answered on 12/15.
- **Not a stop:** the iShares page for USHY returned its web page instead of a holdings file, so there is no second ICE fund to check membership.

## 9. WILL_QUEUE 934: my part, in my own words (PROPOSED, nothing encoded)

> **SUPERSEDED 2026-12-20:** this section is the 12/18 proposal as written. The encoded rule is `CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW (WQ-943 A); act on that section, not this one.

**The plain answer.** I can call one thing: **market-wide funding trouble**, meaning firms generally cannot get overnight cash at near the Fed's rate. I cannot call bank-wide trouble. A deposit run hides from my instruments, because the rescue floods the market with cash: in March 2023 repo stayed calm while the discount window went from $4.6B to $152.9B. Bank-wide stays REGINALD's. If I see the Fed's bank lending jump, I tell REGINALD the same session.

**Proposed wording**

> **LIQUID calls market-wide funding trouble** when either is true:
> (1) GATE-LIQ-079 FIRES under its registered letter; or
> (2) the Fed or the Treasury announces, on the record, an emergency lending program or an unscheduled operation to relieve strain in funding markets generally.
> A call **voids** an unfilled order and **switches KREW's odds off**.
>
> **LIQUID calls a funding review** when GATE-LIQ-079 is ARMED but has not fired, or when use of the Fed's standing repo facility is above $50B and has not come back down once the month-end or quarter-end turn has passed. A review puts an unfilled order **on hold** and leaves KREW's odds **on with a caution**.
>
> **LIQUID's credit lines** (junk, investment grade, CCC, AI names, dealer positions) never void, hold or switch off anything here. LIQUID reports a new fire the same session and it is shown as a caution.
>
> **Clearing.** LIQUID writes one dated line: "LIQUID, [date]: funding call cleared". For (1) or a review on the gate, it writes it when the gate has disarmed under its own letter and it has read the first weekly Fed balance sheet covering the days after. For a review on the facility, when use is back under $50B. For (2) there is no automatic clearing: KREW proposes and Will rules, as after bank-wide trouble.
>
> **LIQUID's silence is never an all-clear.** A call or a review stands until LIQUID's line is written. If LIQUID is not running, PROME asks.

**Answers to the two desks**

| Question | Answer |
|---|---|
| TERRY: void or review? | A **call** voids. A **review** holds. Credit lines do neither. "Bank-wide" in your line should name REGINALD only; mine is "market-wide funding trouble" |
| KREW: which calls switch the odds off? | Only a **call**. A review or a credit fire is a caution beside them |
| KREW: how do I say it has cleared? | The dated line above, then your "first KRE close after it" |
| Does REGINALD's fact test bind me? | It does not need to. Both routes are already official records. A vendor price or a press report never makes a call of mine; I pass it to REGINALD |
| Does any other part of the three drafts bind me? | One: REGINALD ends an isolated event only if I have not named the same trouble elsewhere. I accept that. My having named nothing is not evidence that a bank is sound |

**Why these lines.** No number is new: +30 bp for two days is GATE-LIQ-079, and $50B sustained is my standing send line.

- **Credit levels cannot be a switch.** HY has been over 320 on every cell since 11/17. Used as a switch, it would have kept KREW's odds off for the whole month with no bank event.
- **Why ARMED only holds.** My own 2018 to 2026 count found 8 ordinary-day episodes at +30. Two days in a row leaves one true seizure (September 2019) and its October echo, one false alarm (July 2019), and COVID, which did not start in funding. One true case is too thin to void an order.
- **FIRE is barely stronger evidence.** Every one of those two-day episodes would also meet its other legs, the false alarm included. What separates FIRE is my judgment that the trouble began in funding.
- **Route (2) covers the blind spots.** The gate cannot arm on calendar-excluded days, which include 12/29 to early January, and it misses shocks that start elsewhere. In September 2019, March 2020 and March 2023 the Fed announced such a step.

**Cost.** A missed entry if a hold turns out to be a false alarm. My count says roughly one in the eight years of data.

**State today, 12/18:** no call and no review stands. Nothing of mine keeps KREW's odds off.

## 10. For TERRY: what this evidence implies

**It supports no new trade from this desk.** It weakens one idea and sets one trap to avoid.

- **Weakened:** the case that junk credit was starting to fall by its own weight. Horizon: to the 12/30 cell. It comes back if HY widens 10 bp or more on a day stocks rise.
- **Trap:** a fall in HY of about 8 to 19 bp on the cell dated 1/04, published about 1/05. Anyone using the level of HY to close a hedge or start a trade that week should take that out first.
- **Unknown:** ICE's treatment of defaulted bonds, why CCC lags, and the euro-dollar funding basis.
