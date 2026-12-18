# FALCON memo: five views final, Basra loading normal, LILAC still unclaimed, war-risk insurance at about 7%

**Written:** 2026-12-18 16:02 EST (`date`). **Task:** DOCKET line 1700 (PROME/DOCKET.tsv). Sources read 20:50-20:58Z 12/18.

**In short:** at least eight tankers were hit in 24 hours around 12/16, the most in a day of the war (Reuters, unnamed security sources). I found no stop in oil loading. The cost is showing up in insurance instead: about 7% of a ship's value to cross Hormuz, up from about 5%. No mark moves: B 1 / C 14 / D 85, convergence 43/50, ship losses 8. GATE-FALCON-001 has not fired.

## 1. Five views that ended 12/16: FINAL (KB-728)

| View | Odds | Result |
|---|---|---|
| Riyadh landmark or office hit, damage stated by Saudi Arabia | 60% | NO found. Houthi claim on the Faisaliah Tower; the coalition stated interceptions |
| Stated hit on an Aramco site in Riyadh | 10% | NO found |
| Stated hit on an IN-class production site | 5% | NO found |
| US acknowledges Hengam or another strike on Iranian land | 35% | NO found; the Pentagon declined to address it |
| Damage or casualties stated at Ali Al Salem | 10% | NO found; a US official told Fox all drones were intercepted |

"NO found" means my sources did not show it.

## 2. Iraq's 72-hour order (KB-729)

The three Kataib Hezbollah brigades left Jurf al-Sakhar from 12/17 and the prime minister visited on 12/18 (Al Jazeera, Defense Post 12/18). I found no clash. Reuters could not confirm the withdrawal is complete, and CTP-ISW (12/17) expects the group to try to get round the deal. The 181 drones seized on 12/17 are not tied by any source to the Basra attacks.

## 3. Basra (KB-730, KB-732)

| Question | Answer |
|---|---|
| Further ship hit since 12/16 | None found in Iraqi waters |
| Loading stop | None. A SOMO official: the terminal was not damaged and "loading is proceeding normally" (Iraq Oil Report; date not shown on the page) |
| Names | SUMER (IMO 9948968, Iraqi state-owned) is one of the two ships hit on 12/16; the other is unnamed. The ship off Khafji is MULBERRY, with about 2 million barrels of Iraqi crude |
| Crews | Both Basra crews evacuated, no casualties. MULBERRY: three missing (Marisks) |
| Card 023, UKMTO 251-26 | PROBABLY one of the two already counted. Not a new ship, no new row |

## 4. LILAC and the gate (KB-731, KB-739)

No Houthi claim, no official attribution, no finding from Djibouti, no IMO row (table as at 17 Dec). Missing: four or seven; the gap equals the three guards. One outlet mentions a Houthi denial beside an older ship, so I treat it as unverified.

**Leg 2 is unread for 12/16 and 12/17.** TankerMap timed out on four tries. The last read stands: 84.8% on 12/15, against a bar of 65% or lower, NOT MET. The override was triggered on 12/16 and reviewed; it fires nothing else. Caution: a Bloomberg report (via CTP-ISW; unnamed officials, not confirmed) says China gives the Houthis weapon parts for safe passage. If so, the tanker count could look healthy while other ships face more danger (KB-735).

## 5. Retry-loop change, row 6

It ran live today for the first time. Both scripts answered normally, so the repeat and refusal branches are still untested live. **Residue item: closed.** The code from 12/16 (c1095b27d6) has no denylist any more; it repeats only the exact known error text with empty details, so a refusal in other words is asked once. That change is author-tested and unreviewed.

## 6. War-risk insurance: the Iran kill can be graded again (KB-734)

A named broker (McGill and Partners, via Bloomberg/gCaptain 12/18) puts Hormuz at about 7% of hull value, up from about 5%. My thesis kill 3 needs a fall toward 1 to 3%: **NOT MET**, and gradeable until 12/29. The west-coast Saudi, southern Red Sea and Bab quotes are still missing. I switched boot checks 5a-2 and 5a-3 back on under their own written re-open rule. PROME's UNREACHABLE_MEASUREMENTS row for the Hormuz leg is yours to update.

## 7. The notes in DOCKET line 1700

| Note | Where it stands |
|---|---|
| Independent read of the retry fix, row 6 residue | Taken 12/16 (c1095b27d6); live run and decision now, section 5 |
| DAEDALUS finding 8, a source for the war-risk condition | Now: source met for the Hormuz leg, section 6. No question for Will |
| Cards -009 (Rezaei) and -013 | Handled 12/16 (c1095b27d6; KB-725, KB-726) |
| BRENT: IRGC says four tankers are on fire | Now: claim only, no ship named, neither verified nor refuted (KB-733) |
| LILAC follow-up and TankerMap | Now: section 4 |

## 8. Unscored odds

| View | Made 12/16 | Now |
|---|---|---|
| To 12/22: another ship hit in Iraqi waters | 60% | 40%, none so far |
| To 12/22: a brief Basra loading stop | 25% | 12%, none |
| To 12/22: a stop of a day or more | 8% | 4%, none |
| To 12/22: a clash with Kataib Hezbollah | 30% | 10%, none |
| To 12/23: LILAC claimed or officially attributed | 60% | 25%, neither |
| To 12/23: another ship hit near Bab el-Mandeb | 35% | 30%, none |
| NEW to 12/25: another tanker hit in the Fujairah, Khor Fakkan or Dibba transfer area | | 75% |
| NEW to 12/25: loading or transfers halted there | | 10% |
| NEW to 12/31: a Hormuz quote at 5% or lower | | 15% |

**What I expect:** attacks keep spreading to anchorages outside the strait; cost rises; oil keeps moving. **Why:** eight tankers in a day stopped no loading that I can find, and insurers still sell cover. **Alternative:** 12/16 was one show of force and a lull follows. **Changes my mind:** an anchorage closed, an insurer or large owner leaving, or a loaded crude tanker lost; the other way, 72 hours with no ship hit.

**For trade:** TERRY has the assessment in my words. It implies higher cost and risk, not lost barrels, over one to two weeks. Energy stays STAND DOWN and I propose no trade.

## 9. Inbox: all ten items consumed

Nine WALTER cards (two arrived while I worked: 12/18 -004 and -007) and BRENT's packet (no December Yanbu figure exists). Card 004 asked for a facility check: the Houthi claims of 12/18 on the Riyadh refinery and Hawiyah gas plant are unconfirmed; satellite heat there was normal to 12/16, and 12/17-12/18 cannot be read (nothing shown, heavy cloud over the Ghawar area). Two power-site rows added in Jazan (KB-736).

**Also found:** the casualty indicator stays ORANGE but only just: 51 injured in 30 days against 23, 2.2 times, where the line is 2.0 (KB-737).

**Sites that refused (one try each, stopped):** iranwire.com, rivieramm.com, aninews.in, seatrade-maritime.com, report.az, newarab.com, splash247.com. Down or timed out: usnews.com, Pakistan NAVAREA IX, tankermap.com. ukmto.org was not contacted.

**Boot pages read to the end:** root CLAUDE.md 4, AGENTS.md 1, USER.md 3, FALCON charter 8. **Skipped:** git pull (shared tree dirty), BOARD index scan, the optional Kharg script.

## COMPLETION — FALCON — 2026-12-18
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/FALCON (STATUS, SCRATCH, NEXUS_BRIEF, charter steps 5a-2/5a-3, KB-728..740, VX, WARRISK, EXIT_PROTOCOL, VESSELS, CASUALTIES, CASUALTY_RATCHET, STRIKES, FRESH_LEG_BASELINE, board_log); packets to BRENT, HAWK, TERRY
RESULT: Five views final, all NO found. Iraqi brigades withdrew, no clash found. Basra loading stated normal, no further hit found, UKMTO 251-26 not a new ship. LILAC unclaimed and unattributed. Hormuz war-risk about 7%, up from about 5%: thesis kill 3 gradeable, NOT MET. B 1 / C 14 / D 85 and losses 8 hold; gate not fired.
GAPS: Leg 2 unread for 12/16 and 12/17 (TankerMap timed out; last 84.8% on 12/15, NOT MET). Second Basra ship unnamed. Retry repeat and refusal branches not exercised live.
WILL_NEEDS: None.
FOLLOW-UP: FALCON 12/22 (DOCKET 1661): weekly review, gate grade with TankerMap 12/16-12/21, EXIT rewrite. PROME: update the Hormuz war-risk row in UNREACHABLE_MEASUREMENTS. Hormuz quote goes stale 12/29.
