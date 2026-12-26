# HB 56th candidate: independent read ledger (2026-12-26)

| Section | checked | ok | warn | bad |
|---|---|---|---|---|
| A | 39 | 35 | 2 | 2 |
| B | 30 | 29 | 1 | 0 |
| C | 30 | 23 | 6 | 1 |
| D | 123 | 106 | 15 | 2 |
| E | 9 | 9 | 0 | 0 |
| total | 231 | 202 | 24 | 5 |

## WRONG

### ❌ X1 [section C]
- Claim: Ships keep being hit; no lost barrel is measured.
- Source says: HAWK 12/26 memo s6 withdraws this wording: 'I had written "no measured loss". Early-December Saudi loadings read lower on two trackers'. FALCON 12/25 addendum supersedes 'not lost barrels': 'fewer Saudi barrels were loaded in early December ... whether they are lost or only delayed is not known'.
- Replacement: Ships keep being hit; early-December Saudi loadings read lower, and no barrel is yet shown lost to an attack.

### ❌ X2 [section D]
- Claim: by LIQUID's model that alone lowers HY about 8 to 19 bp and CCC 60 to 230 in the cell dated 1/04
- Source says: PROME/inbox/processed/2026-12-22_from-LIQUID_follow-up-corrections-year-end-coverage.md:5 'ACTION PROME, HEARTBEAT credit line: ... If it carries the January CSC figure, call it an illustrative range, not bounds; ICE's treatment is unknown.' AGENTS/LIQUID/STATUS.md:10 says the same. The live page carried it; the candidate drops it.
- Replacement: an illustrative range from LIQUID's assumed spread caps, not bounds (ICE's treatment is unknown): about 8 to 19 bp off HY and 60 to 230 bp off CCC in the cell dated 1/04

### ❌ X3 [section D]
- Claim: or two high-yield cells at 365 or more
- Source says: PROME/inbox/processed/2026-12-22_from-QUBE_after-close.md:18 'two high-yield cells in a row at 365 bp or higher. No new level. From the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect is added back first.' 'In a row' is dropped, so the exit reads as looser.
- Replacement: or two high-yield cells in a row at 365 or more (index-exit effect added back from the 1/04 cell)

### ❌ X4 [section A]
- Claim: LIQUID reads credit as healed with stocks [12/22]
- Source says: The statement is LIQUID's of 12/18 (memo title 'credit healed with stocks'; KB-LIQ-188 dated 2026-12-18, on the 12/16 and 12/17 cells; NEXUS_BRIEF.md:10). Nothing LIQUID wrote on 12/22 that I found says 'healed'.
- Replacement: LIQUID reads credit as healed with stocks [12/18, on the 12/17 cell]

### ❌ X5 [section A]
- Claim: an S&P close under 7,037.04 or a KRE close under $60 (HENRY, REGINALD)
- Source says: HENRY's current condition (AGENTS/HENRY/STATUS.md, 12/23 'Change my mind') is 'KRE under 60 with the S&P down and yields flat'; on 12/18 it was close plus dividend under 60 (memo line 54). REGINALD's 12/24 'Change my mind' list (STATUS.md:23) has no KRE close; REG-T-01 is its trigger, not this test.
- Replacement: an S&P close under 7,037.04, or KRE under $60 with the S&P down and yields flat (HENRY 12/23); a KRE close under $60 fires REG-T-01 (REGINALD)

## WEAK

### ⚠️ W1 [section D]
- Claim: Vanke's second note: extension FAILED, grace period to 2027-02-15 PASSED (ch.4)
- Source says: ZHAO 12/24 s1: PASSED is the holders' vote; grace runs only 'If Vanke does not pay on 12/28'. A reader takes PASSED as 'expired'. The 12/28 due date is nowhere on the page (the live calendar had 'Vanke's payment date').
- Replacement: Vanke's second note, due Mon 12/28: holders rejected the extension and approved grace to 2027-02-15 if unpaid; a delay, not a default.

### ⚠️ W2 [section D]
- Claim: HENRY's 10-year red; QUB-03, BND-35, BND-37, KRW-02 and KRW-03 all resolve 12/31
- Source says: HENRY's red is a standing line with no resolution date (clears at 5.00 or lower). The sentence reads as if it resolves 12/31.
- Replacement: HENRY's 10-year red stands (no end date); QUB-03, ... all resolve 12/31

### ⚠️ W3 [section A]
- Claim: HENRY calls it normal for such up days, not separate evidence of healing [12/18]
- Source says: HENRY 12/18 official-1217-cells.md:24 judged one day's move (-18 bp on 12/17, S&P over +2%), not the healing through 12/23.
- Replacement: HENRY called the 12/17 narrowing normal for so big an up day, not separate evidence of healing [12/18]

### ⚠️ W4 [section A]
- Claim: KRE under $60 by 12/31, four desks ... NEXUS row T-37 still shows about 55% ... One price history, not four votes
- Source says: Three desks have odds; NEXUS has none of its own (NEXUS/STATUS.md:69). Listing a 12/22 figure 'at its own last mark' also sits badly with the new kill bar on marks before 12/23 as current.
- Replacement: three desks ... (NEXUS row T-37 still shows the superseded about 55% of 12/21 and 12/22) ... not three votes

### ⚠️ W5 [section C]
- Claim: not graded as met (Basra stop)
- Source says: FALCON 12/26 s1: 'A broader reader would say it is already met. I rule on it at the 12/29 grade.' Also 'The body is closed to me'. Both dropped.
- Replacement: not graded as met (FALCON rules 12/29; a broader reading would call it met; the article body was not read)

### ⚠️ W6 [section C]
- Claim: a Gulf-coast loading stop by 12/31: 7%
- Source says: No owner, date or 'unscored' inside the parenthesis; 3% by Monday's open dropped (FALCON 12/25).
- Replacement: a Saudi Gulf-coast loading stop: FALCON 3% by Monday's open, 7% by 12/31, unscored, 12/25

### ⚠️ W7 [section C]
- Claim: neither confirmed nor refuted since
- Source says: Undated 'since'; FALCON's last look was 12/26 15:17Z.
- Replacement: neither confirmed nor refuted in what FALCON read to 12/26

### ⚠️ W8 [section C]
- Claim: casualty indicator RED [12/25]
- Source says: The 12/25 memo restates marks and losses, not the casualty indicator; FALCON/STATUS.md:41 gives it at 12/22.
- Replacement: casualty indicator RED [12/22]

### ⚠️ W9 [section C]
- Claim: 17 minutes after Kataib Hezbollah's stated hour
- Source says: The page never says what the hour was for (FALCON: residents told to clear 250 m round the embassy from 15:00Z).
- Replacement: ... after the hour from which Kataib Hezbollah told residents to clear the embassy area (15:00Z 12/26)

### ⚠️ W10 [section D]
- Claim: Stress dashboard: Brent February $90.80 [12/24, vendor last, contract roll suspected]
- Source says: AGENTS/BRENT 12/24 memo: vendor's last BZG27 bar was 90.18 at 13:00 ET; February's last trade is 12/30. Two 12/24 vendor values, only one shown.
- Replacement: $90.80 (dashboard; BRENT read the same contract at 90.18 at 13:00 ET; neither a settlement)

### ⚠️ W11 [section D]
- Claim: BOND 19/35, FLAT
- Source says: FLAT is BOND's position token (and refers to a sold holding); the score ROSE 18 to 19 on 12/24. Reads as 'unchanged', and is a holding outside the Book line.
- Replacement: BOND composite 19/35 [12/24], up from 18

### ⚠️ W12 [section D]
- Claim: MIDAS 12/20 [12/24], from 13 ... CRUISE 8/20
- Source says: Scores read as dates (Dec 20, Aug 20).
- Replacement: MIDAS total 12 of 20 [12/24], from 13 ... CRUISE score 8 of 20

### ⚠️ W13 [section D]
- Claim: A fifth, (e), a raid force aboard a US ship near Cuba that is reported as meant for an operation
- Source says: Row 994 wording (HAWK 12/26 s3): US special-operations aircraft or assault troops, within 50 nautical miles, not at or heading to Guantanamo, and a US statement or two major outlets each on own sourcing. As written one report would seem to suffice.
- Replacement: US special-operations aircraft or assault troops on a US ship within 50 nm of Cuba (Guantanamo calls excluded), said by a US statement or two major outlets to be for a possible operation

### ⚠️ W14 [section D]
- Claim: it could go straight to a strike ... ORANGE or higher about 35%
- Source says: HAWK wrote the warning and odds before trigger (e) existed.
- Replacement: add: 'warning and odds set before (e)'

### ⚠️ W15 [section D]
- Claim: Kyiv power plant was hit about an hour later (WALTER)
- Source says: BOARD SIG-W-20261226-003 row 1: 'Russia says it hit a combined heat and power plant'.
- Replacement: missiles hit Kyiv about an hour later; Russia says it hit a power plant

### ⚠️ W16 [section D]
- Claim: H.8 to 12/09: small-bank deposits +$12.7B, borrowings -$2.1B
- Source says: They are one week's change; 'to 12/09' reads as cumulative.
- Replacement: H.8, week to 12/09:

### ⚠️ W17 [section D]
- Claim: the first to cover 12/10 to 12/15 (H.8 and H.4.1)
- Source says: The H.4.1 of 12/17 already covered to 12/16 (REGINALD/STATUS.md, United Fidelity row). True of H.8 only. Carried from the live page.
- Replacement: the H.8 will be the first to cover 12/10 to 12/15

### ⚠️ W18 [section D]
- Claim: its 12/28 window is countable again
- Source says: REGINALD: 'countable again if the bars stay'.
- Replacement: countable again if the restored bars stay

### ⚠️ W19 [section D]
- Claim: the fourth weekly gasoline print (CARL, 1018)
- Source says: DOCKET line 1018 is prediction CRL-34, already confirmed 11/17; the four-print fuel-score row is line 1899 (12/29).
- Replacement: (CARL, 1899 on 12/29)

### ⚠️ W20 [section D]
- Claim: Near-term calendar
- Source says: FOMC minutes Wed 12/30 (on the live calendar, in HENRY's next list) are gone without being named in the plan's left-out list.
- Replacement: add 'FOMC minutes' to Wed 12/30

### ⚠️ W21 [section D]
- Claim: Open decisions: none is open with Will
- Source says: True of WILL_QUEUE; but OSPREY 12/24 WILL_NEEDS (GATE-OSPREY-001 wording for legs a and c before 1/18; refinery kill baseline) shows no queue row that I found.
- Replacement: PROME to register or close; page: 'none is queued; OSPREY has asked for gate wording before 1/18'

### ⚠️ W22 [section C]
- Claim: BRENT, unscored: 60% that December Gulf exports read below November by 1/22
- Source says: BRENT: '60% that a source I accept shows December Gulf CRUDE exports below November'.
- Replacement: 60% that a source BRENT accepts shows December Gulf crude exports below November by 1/22

### ⚠️ W23 [section B]
- Claim: demotion file: 'the second note's 30-business-day grace period passed' ([3] reason)
- Source says: Same PASSED ambiguity: the period has not run.
- Replacement: 'holders approved the grace period'

### ⚠️ W24 [section D]
- Claim: Pinetta is forecast to crest at 84.3 ft Tue 12/29
- Source says: No issue time; forecast moved 83.6 to 84.3 in a day.
- Replacement: forecast 12/26 morning (13:30Z read) to crest 84.3 ft

## Section B result
No bar in the live Kill-on-sight paragraph is gone. 13 entries: 4 verbatim in KOS.22 (script-checked), 9 reworded on the candidate, old text quoted verbatim in KOS.22-H.
The four less-strict entries have the cited owner evidence, dated, and support what may now be said; no unlisted narrowing found.
All four retired clauses are real, dated events (KREW ON 12/21 close; Iraq ministry 12/23; 12/21 close and KREW checks; QUBE complete on 357 bp).

## F: counterexamples for a Monday 09:30 reader
1. Stale without saying so: "one hedged source, neither confirmed nor refuted since" (see W7). Also the Pinetta forecast with no issue time (W24).
2. Misread that matters: "grace period to 2027-02-15 PASSED" (W1): reads as expired, and the page never says the note is due that day.
3. Misread: "MIDAS 12/20" and "CRUISE 8/20" read as dates (W12); "HENRY's 10-year red; ... all resolve 12/31" (W2).

## E notes
measure.py: 22,242 B, under 22,700. Headings and channel labels equal live; Kernel and Cadence byte-equal; Pointers equal after KOS.21 to KOS.22.
Dangling: only PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-26.md (checked absent) and cold KOS.22/22-H (expected). Plan record path exists.

## Not checked
No web or primary fetch. Cold KOS.21 / KOS.21-A2 entries not re-read. Channel byte targets not re-measured. ORCH/registry files not read. Official FRED 12/23 S&P not looked up. Not every DOCKET calendar row compared field by field. Kill-bar NEW sources N2, N4, N6-N8 checked against memo text, not re-derived. Some desk figures were checked against the desk memo only, not STATUS.
Counts are of claim groups as listed below; a group can hold several figures.

## Checked and right

### A (35)
S&P 7,430.93 12/24 one vendor WALTER (prices.txt); not graded by HENRY; QQQ 680.84; QQQ +0.53%; KRE 61.54; KRE +0.87%; HY 355 12/23 FRED; HY 391 12/15; 10Y 5.04 12/24 Treasury par; fourth consecutive close over 5.0; stocks up on the last two; no cause established for December bank fall; KRE -12.5% from 11/27; since 12/15 low moved about as usual link (REGINALD 12/24); fall in shares, not credit/funding/deposits; bank data stop 12/09; no cause for rally or yields; one hedged Basra report, FALCON raised odds; REGINALD 22% 12/24 (STATUS:23); KREW 25% at or under 60.00 (STATUS:3); HENRY ~40% 12/23 from 61.01 (STATUS:37); NEXUS T-37 ~55% not own odds (STATUS:69); NEXUS due 12/29; unscored except KRW-02; REGINALD and KREW both 40% on 12/23; fall on distance and time, not bank evidence; QUBE weak repair lean; HY wider on an up day (HENRY, LIQUID); S&P under 7,037.04 (HENRY); small-bank borrowings up/deposits down (REGINALD, KREW); X1 CLOSED/DON'T-SIZE; WQ-192 STAND DOWN wording; BG-02 NOT MET; NO CARD LIVE; NO ORDER on records

### B (29)
live [0] Ghawar verbatim in KOS.22; [6] LILAC verbatim; [11] United Fidelity verbatim; [12] Houthis verbatim; [1] January hike reworded, same bar; [2] bank fall reworded, not narrower; [3] Vanke reworded, not narrower; [4] KRE under 60 reworded, same bar; [5] KREW odds: 45/56 still barred; [7] Iraqi loading: halted and confirmed-normal still barred; [8] rally/all-clear reworded; [9] card, bank-wide, dates, rows 943/950 clauses word for word; [10] HY-fall clause survives; less-ban [5] evidence KREW STATUS:3 and THESIS:57; less-ban [7] evidence BRENT STATUS:10 and FALCON 12/26 s1; less-ban [9] same KREW lines; less-ban [10] QUBE 12/22 s1; retired (SUSPENDED): KREW ON from 12/21; retired no-ministry-statement: 12/23 denial; retired 12/21 wait: close and checks happened; retired 365 print: test complete on 357; new N1 Baghdad; new N2 Saudi/6.52/BG-02; new N3 Jubail; new N4 S.6088/rare earth; new N5 Cuba; new N6 dealers/short interest; new N7 copper; new N8 Carvana trusts

### C (23)
Qatar and UAE name Iran, owner does not (FALCON 12/24); exports UNKNOWN both (BRENT 12/25); 5.18 vs 6.36; all at Ras Tanura; cause unclear, Kpler page ~12/18; Iraq denial 12/23 predates report; no volume after 12/22-25 attacks; no STS restart found; BG-02 NOT MET is not no oil lost; Basra report: Energy Intelligence 12/24 quote; over 20 ships idle; one hedged source; Basra stop 28% was 20; day or more 10% was 6; not graded as met; US forces/sites 35% was 20; dated 12/26, to 12/29, unscored; no embassy attack to 15:17Z, 17 min; marks B1/C14/D85; losses 7; Jubail moved no Saudi line; Brent 90.6488, none 12/24; $85 FIRED, F-a CROSSED

### D (106)
2Y 4.85 / 10Y 5.04 / 30Y 5.43; HENRY red stands, clears 5.00; HENRY has not graded 12/24; BOND 65% above 5.00 on 12/31 unscored; BOND 19/35; dealers $160.5B 12/16 second rise; $183B 12/28-29; core PCE +0.2%; 0.4 line NOT FIRED; Sep revised +0.353; SOFR99-IORB +12 12/23; January venues 82.5/82 12/19; HENRY 0.75 discretionary; claims 181,000 read low; Kill B 0 of 5; CARL 52/70, saving 4.2%; HY 14th close over 350; 350 step BOND 4 to 3; CCC 1,332; 3.75x no escalation; HY 400 about 5% / LIQ-08 10%; CSC leaves 12/31, cell 1/04; Frost LOCAL TROUBLE/UNINFORMATIVE; OTTO 0 of 32; not late until ~12/28, 12/30; SHADE 20/30, no downgrade; BROCK ORANGE 12/21; BOJ 1.5% 12/18; USD/JPY 161.693 12/21; fifteenth close; SAM not read 12/22 on; watch LIVE not FIRED; 15%/20% unscored; ZHAO 30/60; 114.0bp, eased 1.1; one close over 150; extension failed, grace approved; Guangzhou RMB 850M 12/28; truce to 2027-07-10; rare earth pause 1/10, 86%; S&P 7,378.44 12/23; S&P no band, red 7,037.04; not an all-clear conditions; VIX 15.68 / 14.82; HENRY easing steps await; VIX3M/VIX 1.26; QQQ two closes under 657; 608.45 16% was 19; 1/15 650 85%; QUB-06 5% was 45; VIO-PRED-14 55/40; S.6088 presented 12/21, ends 1/01; will sign relayed, not signed; 0.96/0.85; Nvidia immaterial / tool makers cannot say; China counter, 25% by 1/10; Broadcom 43B/29B vs 58.8B; WATT 14/20, 50MW after 6/1/2027 not filed; PJM prices unknown row 941; RED net-bear 68; KRE 61.54 REG-T-01 by 1.54; HENRY red not fired orange 12/23; no serious event, Huntington candidate; small-bank +12.7/-2.1; KREW ON, cautions; share count 60.20M third fall; exit NOT MET, short 103.5M; Sanford 8.00 falling 12/26; Pinetta 84.3 Tue, major 83; seller gauge 1 of 5; AEOLUS 13/30, no record, 80% wrong; Arena Cove 9.029; CYPHER/GIBBS/MARCO dates; copper 5.51 v 5.496, 3 to 2, 1.4c; gold NOT MET -3bp -4.17%, 2; HOMER 562,000 -25.8%; CREED 30/45, 7 of 11; FERT 2.3% from 1.9; FERT-15 MISSED; SOFR-IORB +4; MOVE 82.73; SKEW 152.37; USDJPY 161.80; gasoline 3.32; Cushing 25.45; GATE-LIQ-069 4/5, 076, 079 and review 12/29; HY-REKILL 0 of 2 review 12/31; REG-39 -0.09%; BRK-R2 fired x3 review 1/11; FXI PASS; TERRY 12/28 10:00, rows 988/989/993; 12/31 and 1/12, 1/15, 1/27 clocks; PJM forecast, Car-Mart 12/29 1/7; FERT G5/G3; gold 12/31 read 1/04; COT-35B print 22 12/30; FALCON-001 12/29; Cuba YELLOW 0 of 4; 15% was 12, 35%; HAW-23..26 12/31; OSPREY 5/4/1, 1/18, 1/2; truce ended, pauses 12/30, 1/5; no decision open, 986/966/941/728; calendar DOCKET rows (except 1018); Book line equals tool output, 24d; Skip list items

### E (9)
headings and eight channel labels equal; Kernel byte-equal; Cadence byte-equal; Pointers equal after KOS number; size 22,242 B under 22,700; only Book line states holdings (bar BOND FLAT); no expiry/sell/roll prompt; no self-size or self-time; only expected dangling pointers
