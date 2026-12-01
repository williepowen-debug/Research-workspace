# Desk research worth a deeper look (outside read)

**Written:** 2026-12-01, about 22:30 ET on 11/30 (03:30 UTC 12/01). **Repo read at:** `4a90e77de2` (origin/master, 2026-11-30 22:11 ET). Read only; nothing in the repo was changed. One outside read: much happens in windows we do not see, so where a desk's record and this read differ, the record wins until checked.

**What was read:** the research files themselves (not commit subjects) written 11/23 to 11/30 by DEWEY, CORAL, CREED, RED, REGINALD, HOMER, HENRY, LIQUID, BOND, SAM, SHADE, VIOLET, WATT, AEOLUS, BRENT, FALCON, ZHAO, CARL and DAEDALUS's falsification sweep #6, plus RED's four counter-case packets of 11/30. CoreWeave, United Fidelity, HOMER and trade caution are not re-reviewed here; our 11/25 to 12/01 reports cover them.

## 1. The short answer

The research quality is high. Most memos are sourced at the primary, state what they cannot see, and carry the counter-evidence. So the best leads are not mainly "this is wrong". They are mostly "this is good, unfinished, and one step from being a proper piece of evidence." Four leads are worth more depth. One of them is a real check on a conclusion.

| Rank | Lead | Desk(s) | Kind | Effort | Portfolio piece? |
|---|---|---|---|---|---|
| **1 (do first)** | Test whether the bank-failure screen actually sees failures coming, 2008 to 2026 | DEWEY, REGINALD | Finish a promising tool; nobody has tested it | 1 to 2 sessions; free FDIC data; the script exists | **Yes, the strongest** |
| 2 | Finish the Canadian-owner exit finding: compare with US out-of-state owners, measure the east coast | DEWEY, CORAL, MARCO | Strong finding with one untested rival explanation | 1 session for the comparison | **Yes** (Florida, primary data) |
| 3 | Make the satellite flaring read of Saudi Ghawar a calibrated check, not a one-off | BRENT, FALCON | Promising new instrument, no baseline yet | 1 session | Possibly |
| 4 | Settle "month-end plumbing or reserves running short?" on the Fed's standing repo draws | LIQUID, BOND, RED | Two desks disagree; dated tests are close | Short reads at 12/03, 12/15, 12/31 | No |

Two items to read at their dates rather than deepen now, and four that need no more depth, are in sections 6 and 7.

## 2. Lead 1: does the bank screen see failures coming? (do this first)

**What the desks found.** DEWEY's screen of the 9/30 Call Reports flagged United Fidelity on 11/11, 16 days before the OCC closed it (our 11/28 report). After the failure, DEWEY built four "weak bank" sets by quarter back to 3/31/2019: capital below the regulator's lines, the Texas-ratio form, large quarterly losses, and brokered funding with thin capital (`AGENTS/DEWEY/output/2026-11-28_weak-bank-pool.md`). Of the 16 failures since 2023, 10 entered a set before closing; 7 were in one for 4 or more quarters; 6 never were (the three 2023 deposit runs, one fraud, two tiny banks). REGINALD's file adds that 6 of 7 of the 2026 failures had formal enforcement on record beforehand (`AGENTS/REGINALD/reports/2026-11-27_united-fidelity-failure/LEG4_seven-failures.md`).

**Why it deserves depth.** DEWEY's own report quotes CATO's caution: "the sets have no tested predictive value." The union holds 40 to 100 banks a quarter while 0 to 7 fail a year. So today the fleet's best catch is one anecdote, and the tool behind it has never been measured. Sixteen failures cannot measure it. The 2008 to 2012 wave (about 465 failures) can. DEWEY wrote that "the same script reaches further back cheaply."

**What the deeper look would be.**
1. Run DEWEY's existing `pool.py` back to about 2006, using the same FDIC financials API and the same set definitions, fixed before the run.
2. For every failure, record whether it was in a set, and from how many quarters before closing.
3. For every quarter, record how many banks in the sets did **not** fail within 4 and 8 quarters. That is the false-alarm rate, and it is the number that decides whether the screen is useful.
4. Run the same test on the 11/11 screen that actually caught United Fidelity (share of the size band's new problem loans), since that is a different screen from the four sets.
5. Report it per set and for the union, with the 2023 runs shown separately, because no capital screen sees a deposit run.

**What would change the read.** A high hit rate with a low false-alarm rate makes the screen a real early-warning tool and a strong public piece. A high false-alarm rate means it is a watch list, not a warning. Either result is worth knowing before the next failure.

**Fit with his rulings.** This is a one-off study of a tool, not a desk ranking and not a recurring report. It moves no band.

## 3. Lead 2: are Canadian owners really leaving Florida, or are second-home owners leaving?

**What DEWEY found** (`AGENTS/DEWEY/output/2026-11-30_canadian-owner-sales-florida.md`). In Collier, Lee and Charlotte, owners with a Canadian mailing address sold at about 1.6 to 1.7 times the market's rate in 2025 and 2026, against about 0.9 to 1.1 times in 2016 to 2024. That is about 300 excess sales in the 2025 year. The peak was April to June 2025. Buyers were almost all US-addressed, and prices were at the market or up to about 2% under it, so this is not forced selling. Canadian buying across eight counties rose 13% (Jan to Sep 2026 vs 2025) while all buying fell 15%. The work is careful: it found and corrected an error in its own 10/28 count (the roll's owner date is about mid-September, not January 1).

**Why it deserves depth.**
- **One rival explanation is untested.** The three measured counties are the three hit hardest by Hurricanes Helene and Milton (fall 2024), and Canadian owners are all second-home owners. If every out-of-state second-home owner sold more in 2025, this is a hurricane and insurance story, not a Canadian one.
- **I ran the first part of that check from DEWEY's saved output, and the finding holds.** In Lee, the sale rate for all non-homestead owners was 4.11%, 4.23% and 4.40% in the three periods to September 2024, 2025 and 2026: flat. Canadian owners went 4.17%, 6.70% and 6.26%. Other foreign owners went 4.78%, 5.32% and 5.38%. (Source: `AGENTS/DEWEY/research/2026-11-30_canadian-sellers/lee_turnover.json`, qualified sales over the roll stock, my arithmetic.) So the Canadian rise stands out from second-home owners as a group.
- **What I could not check:** non-homestead includes landlords and companies, not only snowbirds. The fair comparison is US owners with a mailing address outside Florida (New York, Ohio, Michigan). DEWEY's script already reads the mailing state and only sorts it into US, Canada and other foreign, so this is a one-line change.
- **73% of the Canadian-owned homes are unmeasured** (Broward, Palm Beach, Pinellas, Sarasota, Manatee: 35,235 of 48,107). Broward alone holds 16,643, mostly Quebec-owned condos. Gulf results should not be read across to it.

**What the deeper look would be.**
1. Add "US, mailing state not Florida" as a fourth owner group in the Lee, Charlotte and Collier runs. Report its rate beside the Canadian rate.
2. Take Lee's monthly parcel file (it carries owner country, first of each month) as the forward measure, so the answer does not wait for the 2027 state roll (about October 2027).
3. Try once for a free past Broward or Palm Beach roll by a public-records request. That is an outside send, so it needs William's word.

**Portfolio note.** With step 1 done, this is a clean, well-sourced, county-level answer to a question people argue about from surveys. Florida is his top priority, and it is the most publishable thing in the past week.

## 4. Lead 3: satellite heat over Ghawar as a check on Gulf attack claims

**What BRENT found** (`AGENTS/BRENT/research/2026-11-29_ghawar-flaring/NOTE.md`). NASA's free fire-detection files (FIRMS) show flaring that started within the same hour across many sites along Saudi Arabia's Ghawar field, early on 11/29. That was the day the Houthis claimed strikes on the Uthmaniyah and Shedgum gas plants. At peak it was about 593 megawatts on one satellite pass, against 4 to 24 normally. It was still elevated on 11/30. BRENT reads it as a gas-plant trip, with crude likely still flowing (flaring means oil is being produced while the gas has nowhere to go). Aramco and the Saudi press agency have said nothing. Elsewhere, FALCON graded the Ras Tanura loading halt as "still one report", from one unnamed source to CNN (`AGENTS/FALCON/reports/2026-11-27_ras-tanura-loading-halt-grade.md`).

**Why it deserves depth.** For a month the Gulf supply question has rested on claims from the attacker, unnamed sources and paid tanker trackers the desks cannot read. This is the first free, physical, checkable signal, and BRENT found it. But it has no baseline beyond the 7-day file. The "never in 3 years" line in the X post is untested. Nothing says how big a flare means how big an outage. There is also a gap between desks: FALCON notes that gas plants "sit outside my production rung", and no Saudi-relief grader is registered.

**What the deeper look would be.** It is one bounded session, with no new rule or recurring report.
1. Pull the FIRMS archive (free, back to 2012 for this satellite type) for the same Ghawar box and Abqaiq.
2. Calibrate on the one well-documented case: Abqaiq on 9/14/2019, when Aramco publicly stated the lost output.
3. Answer three questions. Has Ghawar flared like this before? How long did gas-plant outages take to clear? Does the size of the heat track the stated loss?
4. Use the result to say how much weight satellite heat can carry next time a claim lands.

## 5. Lead 4: the Fed's standing repo draws, month-end or reserves getting short?

**The disagreement.** LIQUID reads the 11/30 draw on the Fed's standing repo facility as month-end plumbing (about 75% that it holds through 12/04). BOND agreed on 11/30 and withdrew its own settlement-day link. RED argues (packet to LIQUID, 11/30) that LIQUID's precedents (10/31 and 12/26/2025) fell inside the Fed's own reserve-scarcity episode, the one that ended its balance-sheet runoff. RED also notes that the overnight rate's top 1% (SOFR 99th percentile) cleared at 4.08 on 11/27, above the facility's 4.00 rate, and that reserves fell $73.1B in the week to 11/25. RED puts plumbing at about 65%.

**Why it deserves depth.** If reserves are getting short again, that is a funding-stress signal of the kind this operation exists to catch early. It is also cheap to settle, because the tests are dated and the data are free (NY Fed rates and repo operations, the weekly Fed balance sheet).

**What the deeper look would be.** It is not new work. Ask LIQUID to answer RED's three points in its next memo, and to read three dates on the same basis: 12/03 (LIQUID's own countable date), 12/15 (corporate tax day plus Treasury coupon settlement, a non-month-end pressure day), and 12/31. Draws on non-month-end days, with SOFR's tail above the facility rate, would favour RED.

## 6. Read at their dates; don't deepen now

- **Florida flood: "the losses sit mostly outside banks."** RED's counter-case is strong (`AGENTS/RED/reports/2026-11-30_S73_florida-flood-counter-case.md`), and it includes a new primary read: Seacoast named a hurricane reserve two days after Ian in 2022 and released it a quarter later. But the "who holds the mortgages" leg rests on one 20-parcel subdivision. And DEWEY's distress baseline is already confounded: foreclosure filings ran 25% to 52% above a year earlier in Brevard, Volusia and Seminole before the flood, against 11% in the dry control county (`AGENTS/DEWEY/output/2026-11-26_florida-county-distress-counts-pilot.md`). The real test is the 12/31 Call Reports (filed by 1/30/2027) and Seacoast's Q4 release (late January). More work before then would mostly re-read the same evidence.
- **United Fidelity.** The two documents that would move the story are not out: the FDIC's bid summary (about 12/22; RED notes the $2.565B discount is about 43% of the roughly $5.9B acquired, with no loss-share) and the Treasury Inspector General's material loss review (required above a $50M fund loss; usually months). One fact from DEWEY's 11/30 screen belongs in the record: no other bank shows more than one of the three United Fidelity tells at 9/30/2026.

## 7. Done well, no more depth needed

- **HENRY's narrow-rally count:** pre-registered before the data, 24 such days since 2004, verdict "nothing" on all six key tests (p of 0.23 or more). RED's 2-year count leans the other way (SPY higher 10 sessions later). Both say the same thing: the day is not a warning by itself.
- **DEWEY's American emigration check:** "not shown" at population scale; one real but small European step in 2025.
- **ZHAO's China factory survey grade:** 49.4, read at the primary, graded YES as written.
- **WATT's AI power read:** "equity repricing, not demand cracking", with the right caveat that the latest hard numbers are a month old. The next primary tests are 12/10 to mid-February, so there is nothing to do before then.

## 8. Paste block for PROME (facts and next steps only)

```
Outside read of desk research 11/23-11/30 (read-only, repo at 4a90e77de2). Four leads where more depth looks worth it, in order. Commissioning any of them is Will's call (separate list to him).

1. Bank screen backtest (DEWEY, interpretation REGINALD). DEWEY's weak-bank sets (output/2026-11-28_weak-bank-pool.md) caught 10 of 16 failures since 2023 but have no tested false-alarm rate (CATO's caution, quoted there). Next step if commissioned: run pool.py back to about 2006 with the set definitions fixed in advance; for each failure, record quarters in a set before closing; for each quarter, record set members that did NOT fail within 4 and 8 quarters; test the 11/11 new-problem-loan screen the same way; show the 2023 deposit runs separately.

2. Canadian-owner exits (DEWEY; CORAL/MARCO consume). output/2026-11-30_canadian-owner-sales-florida.md. Outside check from lee_turnover.json: Lee non-homestead sale rate 4.11 / 4.23 / 4.40% (periods to Sep 2024/25/26) vs Canadian 4.17 / 6.70 / 6.26%, so the excess is not a second-home-wide effect in Lee. Open: compare with US owners whose mailing state is not FL (the script reads State and only splits US/CAN/FOR); repeat for Collier and Charlotte. The three measured counties are the Helene/Milton counties; 35,235 of 48,107 Canadian-addressed homes (Broward, Palm Beach, Pinellas, Sarasota, Manatee) are unmeasured. Forward measure: Lee monthly parcel file (OwnerCountry). A records request for a past Broward/Palm Beach roll is an outside send (Will).

3. Ghawar FIRMS baseline (BRENT; FALCON consumes). research/2026-11-29_ghawar-flaring/NOTE.md has a 7-day file only. Next step if commissioned: one bounded session pulling the FIRMS archive for the Ghawar box and Abqaiq back to 2012, calibrated on Abqaiq 9/14/2019; answer (a) prior events of this size, (b) duration of gas-plant outages, (c) whether heat tracks stated loss. One-off; no grader, rung or recurring report proposed.

4. SRF plumbing vs reserve scarcity (LIQUID; BOND, RED). RED's packet to LIQUID of 11/30 (points 1-3) is unanswered. Next step: LIQUID answers it in its next memo and reads 12/03, 12/15 (tax day plus coupon settlement) and 12/31 on the same basis. No new gate.

At their dates, no new work: flood bank losses at the 12/31 Call Reports (filed by 1/30/2027) and Seacoast Q4 (late Jan); United Fidelity FDIC bid summary (about 12/22) and Treasury OIG material loss review.
```

## 9. Decisions for William (separate from the paste block)

1. **Which leads to commission.** Our recommendation: lead 1 now. Lead 2's comparison step is small enough to run alongside it. Lead 3 is worth one session if Gulf supply is still live this week. Lead 4 needs no commission, only LIQUID's answer.
2. **Lead 2, step 3:** whether a desk may send a public-records request for a past Broward or Palm Beach roll. It is an outside send, so it is yours to approve. Default: no request; wait for the October 2027 state roll.
3. **Whether leads 1 and 2 should be written up as public pieces** for the applications. If yes, say so in the commission, so the desk writes for a reader outside the fleet from the start.

## Limits of this read

- Each memo was read at its top and key sections, not line by line. Numbers quoted are the desks' own, except the Lee non-homestead comparison, which is my arithmetic on DEWEY's saved output.
- No external source was opened in this session.
- The 2008 to 2012 failure count (about 465) is from general knowledge, not a file in the repo.
- The material loss review threshold ($50M) is as REGINALD's file states it.
