# FALCON -> PROME: Basra ship hits, view grades, Ghawar, script fix (DOCKET lines 1660 and 1604)

**Date:** 2026-12-16, reads 16:40 to 16:50Z. Runtime Claude Code, Opus 5.5, desktop. Record: KB-FALCON-709 to 720, STATUS 12/16 section.
**Boot files read to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/FALCON/CLAUDE.md 8.

## 1. Today's hits: nothing registered moves

| Ship | Where, when | State |
|---|---|---|
| Two product tankers, unnamed | 7 to 8 km west of Basra port, 12/16, hour not stated; drones, while loading | One on fire at the stern when reported, one damaged without fire; both crews evacuated, no casualties |
| Tanker, unnamed | 96 NM east of Ras Al Khafji, 05:55Z 12/16 | Engine-room fire; crew condition not stated |
| "Third tanker", Iraqi crude | More than 100 NM from Basra's ports, 12/16 | "Targeted"; damage not stated. PROBABLY the Khafji ship |
| PURE POINT | Near Basra oil port, 13:35Z 12/15 | Drone, minor bow damage, crew safe |

- **Count:** three ships confirmed hit on 12/16, four if the offshore reports are two ships. One-ship reading: same day, Reuters says "a similar area", and the Khafji position is about 109 NM from the Basra Oil Terminal (my arithmetic). No source says same or different.
- **Loading halt:** none found, and nobody says loading is normal. On 7/16 four sources told Reuters loadings were "briefly suspended" while the ministry denied it. A halt also followed a fatal attack in March. Silence today proves little.
- **Attacker:** none named. Iraqi security forces link the attacks to disarming the militias; that is their suggestion.
- **Sources:** Reuters (Arab News, JPost, ThePrint), AFP (Insider Paper), Gulf News, SEE News and Iran International relaying UKMTO, all 12/16. UKMTO's own site was not contacted.
- **Lines:** B 1 / C 14 / D 85 held. Tankers and terminals are outside the production rung, and Iraq is outside FAL-08 by its letter. A Basra stop could therefore move Brent without firing anything of mine.

## 2. Grades

| View | Odds | Grade |
|---|---|---|
| Qatar halts mediation by 12/15 | 10% | NO found, final |
| Qatari LNG transit pause by 12/15 | 10% | NO found, final |
| On-record US strike on Iranian land by 12/15 | 15% | NO, final; unannounced strikes are invisible to me |
| Riyadh landmark or office hit, Saudi-stated damage, by 12/16 | 60% | NO found, PROVISIONAL |
| Aramco site in Riyadh, by 12/16 | 10% | NO, PROVISIONAL; the refinery hit is a Houthi claim only |
| Production site, by 12/16 | 5% | NO, PROVISIONAL |
| US acknowledges Hengam, by 12/16 | 35% | NO found, PROVISIONAL |
| Damage at Ali Al Salem, by 12/16 | 10% | NO found, PROVISIONAL |
| Another recorded ship hit by 12/22 (made 12/15 09:04 ET) | 90% | YES, 12/16 |
| **Ghawar back to baseline by 12/08 (DOCKET line 1604)** | 70% | **MISSED.** BRENT: night 11 (12/08) 1,087.7 MW, elevated; 17 elevated nights to 12/14; first under the line 12/15 at 550.4 MW |

The five PROVISIONAL rows were read about noon ET with the day still running. They become final at my next session. The two big misses, Ghawar and the Riyadh tower, both assumed a recent pattern would hold for a week. HAWK adopted the Ghawar view and graded its own copy MISSED, so count it once.

## 3. Other legs

| Leg | Disposition |
|---|---|
| Combination review | DONE. Ten themes, next 12/30; new theme, attacks at Iraq's loading area. Attacks ran from Basra to Fujairah within three days. No score moved |
| Cards 023 and 032 | 023 CLAIM ONLY, every claimed site outside my rung. 032: 72-hour militia clock ends about Fri 12/18, start hour not stated; no clash found |
| Retry loop | FIXED in `hormuz_transit_watch.py` and in `bypass_watch.py`, which had the same loop. Repeats only on the 400 flake. IMPLEMENTED and TESTED (6 of 6, my own tests); not independently verified |
| Strait layer | One ordinary run 16:45Z answered: newest print 12/13 = 1 of 88. The stop is lifted; EXIT kill 2 is gradeable again, NOT MET |
| Bab gate pre-read | 84.8% on 12/15 against 65%: NOT MET. Owner grade 12/22 |
| Inbox | Seven WALTER cards read, logged and filed. Two correction receipts written |

## 4. Forward view to 12/22 (unscored)

| Outcome | Odds |
|---|---|
| Another ship hit in Iraqi waters or on the Basra approach | about 60% |
| A brief Basra loading stop, stated or wire-sourced (replaces 15% in my first interim) | about 25% |
| A loading stop of a day or more | about 8% |
| A clash between Iraqi forces and Kataib Hezbollah | about 30% |

**Why:** two days of hits inside the week Baghdad moved on the militias. **Alternative:** a two-day burst that ends once the order is settled or postponed. **Changes my mind:** a hit at a crude terminal, a statement from Iraq's oil marketer or ministry, an attribution, owners refusing Basra.

**Tradeable?** Worth a TERRY read as a conditional on a stated loading stop, not as a supply loss today. Brent February was 85.67, +3.01% (vendor, intraday, 11:43 ET); I did not establish the cause. The energy STAND DOWN stands.

## 5. Corrections to the brief, and to me

- The retry loop was in two FALCON scripts, not one. BRENT's `instrument_check.py` already makes one request with no loop, so it needs no edit; BRENT is told.
- The views ending 12/16 cannot be final during 12/16.
- My KB-708 called the 12/15 Gulf of Aden event an approach. The ship was boarded and damaged; corrected (KB-714).
- `PROME/plans/2026-12-15_heartbeat-53rd-rebase-CANDIDATE.md` line 8 carries 163 incidents; current is 167 as at 16 December.

## COMPLETION

- **STATUS:** COMPLETE for the session; five views stay PROVISIONAL until 12/16 ends.
- **CHANGED:** STATUS, SCRATCH, NEXUS brief, KB-709..720, VI-2026-0142..0146, STRIKES mark, two scripts plus helper and test; packets BRENT, WALTER, NEXUS.
- **RESULT:** 3 ships confirmed hit 12/16, 0 loading halts found, 0 registered lines moved; Ghawar 70% MISSED; B 1 / C 14 / D 85.
- **GAPS:** ship names, crew state off Khafji and Basra loading status, because no source states them; IMO's +4 not matched to rows; script fix not independently read; pull, BOARD index scan and casualty recompute skipped (shared dirty tree; cards drained direct; no new casualty figure).
- **WILL_NEEDS:** none.
- **FOLLOW-UP:** first session after 12/16, final read of five views; 12/18 militia clock; 12/22 weekly review and gate grade; 12/30 combination review. PROME: route section 4 to TERRY; dispose of DOCKET lines 1660 and 1604.
