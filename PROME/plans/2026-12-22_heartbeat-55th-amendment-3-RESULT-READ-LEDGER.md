❌ 5 · ⚠️ 11 · ✅ 25

Written Tue Dec 22 08:36:11 EST 2026. Owner memos are in PROME/inbox/processed/.

| Id | Claim checked | Source and line | Observed | Verdict | Fix |
|---|---|---|---|---|---|
| C1 | "Yields jumped with stocks on 12/17 and kept rising" | AGENTS/HENRY/STATUS.md forward view: "it has sat 4.98 to 5.02 for three closes"; AGENTS/BOND/STATUS.md line 33 and BOND Treasury CSV: 10Y 4.99 [12/17], 4.98 [12/18] | Path is 4.99, 4.98, 5.02: it slipped, then rose 4 bp in one day. 5.02, 2 bp over, "cross, not a regime" all agree. The trend word is wrong | ❌ | Replace "Yields jumped with stocks on 12/17 and kept rising: the 10-year closed at 5.02 on 12/21" with "Yields jumped with stocks on 12/17 and have stayed up (10-year 4.99, 4.98, then 5.02 on 12/21)" |
| C2 | "no card follows" | HENRY 12/22 memo FOLLOW-UP: "second close over 5.0, which TERRY waits on"; FALCON 12/22 memo: "TERRY has the packet for a tradeability read"; git log AGENTS/TERRY: packets in 08:19 to 08:30 ET, no TERRY reply found | No owner source says no card follows; the tradeability reads are open. TERRY owns that call | ❌ | Replace "and no card follows" with "no card is live, and TERRY has not yet answered the 12/22 packets" |
| K2a | "SHADE 12/22: Lincoln's Barbados reinsurance is 111.1% covered" | SHADE 12/22 memo, item 1: "(issuer site, 12/31/2025)"; "Without one $1,665.6M annuity balance: 101.9%, about $522M short ... (illustration, not a computed charge)"; proposal line 104.81% | 111.1% right, but it is a year-end 2025 figure shown only under the 12/22 read date, and the contrary illustration is dropped, so it reads as a current all-clear | ❌ | "SHADE 12/22: at 12/31/2025 Lincoln's Barbados reinsurance was 111.1% covered against 104.81% in the proposal; without one $1,665.6M annuity balance it is 101.9%, about $522M short (illustration); no score moved." |
| Q1 | "Not an all-clear [HENRY 12/18; its averages not re-read]" | AGENTS/HENRY/STATUS.md S&P row, 12/21 close: "under the 50-day (7,430) and 200-day (7,382)" | HENRY did re-read them on 12/22 and the index is still under both. The statement is false and drops the live reason it is not an all-clear. Other figures agree | ❌ | "Not an all-clear: it is still under its 50-day (7,430) and 200-day (7,382) averages [HENRY 12/22];" |
| OWN-1 | UNCHANGED sentence, Central judgment: "QUBE's rule still votes credit down" | QUBE 12/21 memo § 5: "Stack: 0 of 4 DOWN, 1 of 4 UP, no fire. Credit left DOWN"; AGENTS/QUBE/STATUS.md line 81: Credit NEUTRAL | Stale and now contradicted by a source this amendment cites (in EDITS as Q1/Q2) | ❌ | "QUBE's rule moved credit from down to neutral on 12/21, and its repair test is not met." |
| OWN-2 | UNCHANGED "no terminal has stopped; one state oil marketer official calls Basra loading normal (undated)" beside E2 | FALCON 12/22 memo point 2: "No operator states that oil or gas has stopped"; "no official word on whether Basra crude is still loading" | Old flat claim sits before the fresh "NO official word". E2 corrects a careful reader; the flat claim is stronger than the source | ⚠️ | "no operator says a terminal has stopped" and date the official's remark to the 12/18 cut |
| E2a | Eleven ship events, places, none lost, losses 7, no attacker named, names on one firm | FALCON 12/22 memo The read 1; For Will 3 | agree | ✅ |  |
| E2b | Basra transfers suspended by unnamed security sources; Jazan berth | FALCON 12/22 memo points 2 and context items | agree; omits that the 12/20 pumping pause was "denied by the Basra Oil Company" (the pause itself went to cold as resting on one source) | ⚠️ | Optional: "the 12/20 pause was denied by the Basra Oil Company" |
| E2c | Marks 1/14/85; leg 2 110.8% against 65%; casualty RED 8 against 3 | FALCON 12/22 memo points 3 to 5, Due rows | agree; page does not say legs 1 and 3 FIRED and stand, nor that the review override had a second trigger (now discharged) | ⚠️ | Optional: "legs 1 and 3 stay fired" |
| E1 | 90.5963 window; $94.17 up 3.9% 08:20 ET; inference | BRENT addendum line 9; FALCON 12/22 memo Brent row | agree; page says not a settlement but not "read late, one vendor's one-minute bars" | ⚠️ | Optional: add "one vendor" |
| E3 | HAW-22 NO-VERDICT; FININFRA-01; Ilsky, 1/2/2027 | HAWK 12/22 § The grade; OSPREY 12/22 story and table | agree (OSPREY: 1/1/2027 if dated 12/18) | ✅ |  |
| C2b | KRE 60.70/61.17; S&P 7,349.16; VIX 17.00 PROVISIONAL | HENRY 12/22 memo table | agree | ✅ |  |
| C2c | "HENRY's red is the only line that fired; no score or gate moved" | All 14 sources; FALCON 12/22 memo point 5: casualty indicator RED | No score or gate moved: survives every source. "Only line that fired" ignores FALCON's casualty indicator turning RED, stated in channel 1 | ⚠️ | "HENRY's red is the only market line that fired" |
| C3 | 55% REGINALD (was 60), 55% HENRY, 55% KREW at or under | REGINALD § 7; HENRY 12/22 memo; KREW § 4 | agree | ✅ |  |
| R1a | Par yields both dates; +9 bp [12/18] | AGENTS/HENRY/STATUS.md table (4.86 +5, 5.41 +4); LIQUID part 2 | agree; 4.86−0.05=4.81, 5.02−0.04=4.98, 5.41−0.04=5.37 | ✅ |  |
| R1b | HENRY odds 57% and 35% | HENRY 12/22 memo What I expect | Numbers agree; only the upside is quoted. Dropped: base case within about 10 bp of 5.0, and about 70% for a close at 5.00 or lower | ⚠️ | Add "HENRY expects it to stay within about 10 bp of 5.0" |
| K1 | 12/18 cells graded, no gate changed state | LIQUID part 2, heading and RESULT | agree | ✅ |  |
| K2b | OTTO 0 of 32; 12/28 and 12/30; 85% | OTTO § 1, § 2 | agree | ✅ |  |
| Q1b | +0.66%; 312.12; 15%; QQQ 677.99, $1.18121 | HENRY 12/22 memo; QUBE § 1 | agree; 7,349.16−7,037.04=312.12 | ✅ |  |
| Q2 | 20%, 80%; NOT MET 2 of 3; VIX 17.00, 16.99 fires | QUBE § 3, § 4; HENRY 12/22 memo line 4 | agree | ✅ |  |
| B1 | $60.70, $0.471904, $61.17, $0.70 | HENRY 12/22 memo; REGINALD § 1; KREW § 1 | agree; 60.70+0.471904=61.17 | ✅ |  |
| B2 | All desks grade the unadjusted close | HENRY STATUS; REGINALD § 1; KREW § 2 | agree | ✅ |  |
| B3 | United Fidelity pointer | Kill-on-sight entry and COLD §55.A3 | limits present in both | ✅ |  |
| B4 | KREW ON, 55% / 2%; "its LIQUID check read titles only" | KREW § 3, § 4; REGINALD § 3 | agree; it is LIQUID's announcement check that read titles only, and it covers nothing after about 14:57 ET | ⚠️ | "(LIQUID's announcement check read titles only, to about 14:57 ET)" |
| B5a | CYPHER: eDOC and four credit unions | CYPHER Lead: "Separately"; "A judgment to check: the payment score stays at 4 ... points to 5" | Facts agree; the semicolon can read as one event, and the owner's flagged close call is dropped. The score 27/40 leaves the page and is not in COLD.append | ⚠️ | "Separately, four credit unions ..."; "payment score held at 4, a close call by CYPHER"; keep "27/40" |
| B5b | GIBBS −8.83 / −4.03 / −10.63; 0.80 over its line | GIBBS § 1 | agree | ✅ |  |
| M1 | −0.27% (n=35) against +0.09%; QUBE under 365 | HENRY 12/22 memo; QUBE § 3 | agree | ✅ |  |
| T1 | +9 bp [12/18] | LIQUID part 2 | agree | ✅ |  |
| T2 | REG-39 window 6 +0.84% | REGINALD § 1 | agree; "not TRUE, to 12/31" dropped | ✅ |  |
| T3 | No directional edge in duration | HENRY 12/22 memo § Sent | agree | ✅ |  |
| T4 | FALCON 12/29; HAW-23 to -26 on 12/31; OSPREY 1/2/2027 | FALCON, HAWK, OSPREY memos | agree | ✅ |  |
| T5 | Six open and dates; three hands | WILL_QUEUE.md § OPEN | agree: 951 to 956; 941, 728, 858 | ✅ |  |
| T6 | Calendar rows | DOCKET 1723, 1726, 1740, 1747, 1806, 1809 | agree; "Mon 12/28 ... Carvana trusts' reports" covers only the 19 Carvana trusts, the 13 Bridgecrest ones are about 12/30 (OTTO § 2) | ⚠️ | "the 19 Carvana trusts' reports fall due about then, the 13 Bridgecrest about 12/30" |
| P1 | Line 247 RESOLVED | DOCKET line 247 | agree | ✅ |  |
| H1 H2 P2 BK | Labels, chain, pointers, 20 days | live page; COLD; 12/02 to 12/22 | agree | ✅ |  |
| S1 | "two KREW clauses in it are stale"; "forbid a claim and assert none" | Kill-on-sight text in candidate; REGINALD § 7 | A third is stale and undisclosed: "REGINALD's about 60%" (now 55%). And "(SUSPENDED)" does assert a state. Rest of S1 agrees | ⚠️ | "... and REGINALD's about 60% there is now about 55%" |
| X1 to X12 | Rotated text | exact substring match, live and COLD | all verbatim in COLD; X4 CRUISE agrees with its memo Answer. X5 drops the about-12/30 ministry total and X10 Carnival leaves no pointer on the page | ⚠️ | Optional: keep the 12/30 date on the calendar line |
| OWN-3 | Every ROT edit's Old text is in COLD | script: count in live = 1, in COLD = 1 for all ROT | pass. SUP, FIG and PTR old text is NOT in COLD (by the author's classes; git only) | ✅ |  |
| OWN-4 | EDITS.md is complete | script: applying all edits to the live page | reproduces the candidate exactly; no undeclared change | ✅ |  |
| OWN-5 | "Do not assert:" line; size | cmp; measure.py | byte-identical; candidate 22,748 B, limit 22,785 | ✅ |  |
| OWN-6 | NEXUS and GIBBS removed from "No return since" | git log 12/22 (3ff4a58259, 2c388e898f); GIBBS memo | supported | ✅ |  |

**Rule change (item 4):** NO. No edit changes, adds or removes a rule. T4 rolls a review date at the owner's request; B4 records a restart condition as met.

**Not checked:** unchanged sentences whose owners sent no listed memo (Micron, Japan, China, metals, ECB and others); the owners' own upstream sources (Treasury, FRED, vendor prices); DOCKET cells past 600 characters, so row 945 on line 1723 is unconfirmed; core PCE's 12/23 date beyond HENRY's memo; whether COLD.append has been applied to HEARTBEAT_COLD.md.
