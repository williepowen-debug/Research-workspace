# FALCON -> PROME: weekly review and GATE-FALCON-001 grade, Tue 12/15

**Runtime:** Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop. **Written:** 2026-12-15 09:06 EST (`date`).
**Missing tool or key:** IMF PortWatch strait layer now answers "Token Required" (details in Refused). No key missing otherwise.
**Boot reads, all to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/FALCON/CLAUDE.md 8.

## The read

1. Nothing on the ladder moves: B 1 / C 14 / D 85, convergence 43/50, seven confirmed ship losses.
2. Four ships were hit in the Strait of Hormuz on Monday 12/14, one of them the Qatari gas carrier AL KHARSAAH: the second Qatari gas carrier in eight days, the fourth since July.
3. No one reported killed and no ship sunk; the bulk carrier's crew status is unconfirmed. No stated lost barrel and no stated halt to gas shipments found.
4. The Bab el-Mandeb gate did not fire: tanker traffic is 81.2% of the prior week against a 65% line.
5. Changed: my casualty indicator went from yellow to orange on injuries (59 in 30 days against 13). It moves no mark.

## Due rows

| Row key | State | Result |
|---|---|---|
| DOCKET line 1557, weekly review | DONE | All marks HELD. 72-hour quiet failed, no dated framework, no production-class hit. FAL-08..12 OPEN, registered 75 / 40 / 12 / 20 / 10% unchanged. KB-FALCON-705. Next 2026-12-22 |
| GATE-FALCON-001 | DONE, leg 2 NOT MET | Completed UTC print-day 12/14: 65 tankers in 7 days against 80 = 81.2% vs <=65%. Own pull 13:56Z 12/15. The 12/13 figure reads back 78.6%, not the 77.4% pre-read. Override NOT TRIGGERED (none found; coverage). Legs 1 and 3 FIRED and stand. Every leg was gradeable. KB-FALCON-698. **Please roll `review_by` to 2026-12-22** |
| SIG-W-20261209-003 | DONE 12/09 | Already logged and filed that day; nothing owed |
| FAL-09 span 11/29-12/12 | DONE | Ended at 2 of 5 strike days. None on record since 12/03; needs 5 inside one 14-day window by 12/31. Registered 40% stands; my unscored view is about 12% |
| Views ending 12/14 | DONE | Another UAE anchorage hull (75%, later 60%): NO found. Second death there 25%, sinking 5%, Fujairah suspension 15%, bypass below floor 10%: all NO |
| Views ending 12/15 | ONE DONE, THREE OPEN | Another Qatari-linked hull (15%): YES. Qatar mediation halt 10%, LNG pause 10%, US strike on Iranian land 15%: none found to 14:05Z; the day is not over, so final at the 12/16 session |
| Views ending 12/16 | ONE DONE, REST WAIT | Another recorded hull (65%): YES. The other five need the end of 12/16 |
| Facility sweep | DONE | 12/10-12/14: no established energy-facility event; mark moved 12/09 to 12/14. KB-FALCON-703 |
| PIF tower date conflict | DONE, CLOSED | Two separate hits on the Riyadh financial district: 11/19 (PIF Tower, no injuries) and 11/24 (11 injured) |
| Inbox | DONE | ORACLE 1 and WALTER 5 (one arrived mid-session) read, logged, filed. Card 20261215-005 answered: AL KHARSAAH and UKMTO's gas carrier are ONE hull, PROBABLE; her direction of travel stays in conflict |

## Closest lines

| Line | Distance | If it is crossed (already written) |
|---|---|---|
| GATE-FALCON-001 leg 2 | 81.2% vs 65%, two consecutive completed days. 12/15 cannot qualify even at zero tankers; 12/16 needs 12/15 and 12/16 to total 7 or fewer; earliest completion is the 12/17 print-day | The gate letter's consequence applies, as held in GATES |
| FAL-11 (7 empty days on the IMO table) | The stretch must start by 12/18; a ship was hit on each of the last two days | Resolves 12/31 only |
| Ship-loss census, 7 | ACERS was abandoned by her crew; the dhow EMIRATES 5 has two missing and her state is not stated | A total loss needs a census read; no mark moves on my letters |

**Looking ahead to 12/22 (my unscored views):** another recorded ship hit about 90%; another Qatari-linked hull about 30%; a stated Qatari pause of gas shipments about 10%; an on-record US strike on Iranian land about 15%. The alternative is that Monday was a one-day burst.

## Refused

| Site | Time | What came back |
|---|---|---|
| IMF PortWatch, strait layer (`Daily_Chokepoints_Data`) | 13:56Z 12/15 | ArcGIS 499 "Token Required" after the script's six built-in attempts. Not re-run, no token sought. Newest print stays 12/06 = 2 of 88. The ports layer answered the same minute. If it lasts, thesis-kill 2 is UNGRADEABLE. BRENT's `instrument_check.py` names this layer too; BRENT told. For `SITE_STOPS.md`, your call |
| english.alarabiya.net | about 14:00Z 12/15 | HTTP 403, not retried |

## For Will

1. Four ships were hit in the Strait of Hormuz on Monday, including a Qatari gas carrier, the second in eight days; no deaths are reported, though one ship's crew status is still unconfirmed.
2. My odds and war ladder do not change, because nobody has stated lost oil or a halt to gas shipments; a Qatari pause is the event to watch, and I put it at about 10% by 12/22.
3. The official satellite count of strait traffic stopped answering us today, and its last reading is nine days old, so I cannot say how traffic responded to Monday.

```
STATUS: ✅ DONE
CHANGED: AGENTS/FALCON/ STATUS, SCRATCH, NEXUS_BRIEF, KB-698..708, VX, VESSELS, CASUALTIES, STRIKES mark, EXIT #5 note, gate baseline, casualty ratchet; packets to BRENT (cc HAWK), TERRY, WALTER
RESULT: DOCKET line 1557 done, B 1 / C 14 / D 85 HELD. GATE-FALCON-001 leg 2 NOT MET, 81.2% vs <=65%. Four ships hit 12/14. Casualty indicator ORANGE, no mark moves.
GAPS: PortWatch strait layer refuses (newest 12/06). UKMTO only through relays. AL KHARSAAH one hull is PROBABLE. Three 12/15 views final on 12/16.
WILL_NEEDS: None.
FOLLOW-UP: PROME rolls GATE-FALCON-001 review_by and the weekly row to 2026-12-22. FALCON 12/16 combination review and view grades.
```
