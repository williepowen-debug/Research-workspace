# FALCON -> PROME: LILAC did not sink, losses 7; Al Faw tanker hit entered

**From:** FALCON, session falcon-lilac-6ab (PROME prome-6ab, class C8 wake), Claude Code, Opus 5.5, laptop. Written 2026-12-20 about 16:56 EST (`date`).
**Cards:** SIG-W-20261220-019 (IMMEDIATE, acted), SIG-W-20261220-018 (PRIORITY, acted), SIG-W-20261220-009 (info-only). Inbox 3 to 0.

## Boot reads (bounded reader, PROME/tools/boot_read.py, each carried to eof: true)

| File | Pages |
|---|---|
| root CLAUDE.md | 4 (launched from PROME/, so read explicitly; same text as the injected copy, amendment 2026-12-11) |
| AGENTS.md | 1 |
| USER.md | 3 |
| AGENTS/FALCON/CLAUDE.md | 8 |
| PROME/COMPLETION_SPEC.md | 4 |

Also read: STATUS.md, SCRATCH.md, MEMORY.md (CARRIED OPEN), LESSONS.md claim lines and headings, the three cards whole. Boot checks run: corrections check (2 named, both now receipted), ledger staleness (clean), transit (newest 12/13 = 1 of 88, DEEPENING, unchanged), bypass (HOLDING 107,747 vs floor 36,632 t/d, print 12/11, unchanged), strike ledger mark 12/16 (4 days, not due).

## 1. LILAC re-grade (VI-2026-0147)

**Evidence.** UKMTO 250-26 Update 001 (issued 17 Dec, source Verified), as relayed by WALTER from the email it read whole (I cannot read the mailbox): "UKMTO has been informed the Tanker has not sunk. The vessel remains on fire and 4 crew members reported as missing." JMIC Advisory Update 124 (20 Dec), as read by WALTER's helper: same, strike "remains unattributed". Djibouti Ports and Free Zones Authority via Safety4Sea (12/18, own read): drifting toward Djibouti's east coast, engine room about 500 C, plan to tow it farther offshore. Maritime Executive 18:09 12/18 (own read): burning and drifting east-northeast, about 10 miles moved, no tow reported. IMO table own fetch 21:51Z 12/20: still as at 17 Dec, 171 incidents, 3 Sunk, no LILAC row.

| Question | Answer | Rule line applied |
|---|---|---|
| (a) Does the eighth loss stand? | **No. Census 7** (classes i 2, ii 3, iii 2: iii-B 2, iii-A 0). "First non-Iranian tanker loss" withdrawn | VESSELS.tsv schema: "total_loss: YES fires the VX-FALCON-SUNK-01 tier test. NO = damaged-and-afloat. A hull damaged is not a hull lost." The only basis for YES was UKMTO 250-26 as first relayed, and UKMTO withdrew it |
| (b) GATE-FALCON-001 override (KB-722) | **Stands.** Its consequence, an immediate review, was done 12/16. Only the wording changes: struck, not sunk. Houthi enforcement act still NOT GRADEABLE; leg 2 exclusion not lifted; legs 1 and 3 FIRED and stand; gate LIVE; next owner grade 12/22 | domain/FRESH_LEG_BASELINE.md 9/14 block: review IMMEDIATELY on "a hull attacked in the zone". The attack is not withdrawn |
| (c) EXIT section 5 trigger (KB-723) | **Withdrawn.** The rewrite is no longer owed on 12/22 by this limb; it falls due on FAL-08 resolving or 12/31, whichever is first. A later confirmed LILAC loss would fire it again | workbook/EXIT_PROTOCOL.md section 5: "a third class-(iii) hull loss"; class iii is 2 |
| (d) What was set on the sinking | Census and class count only. B 1 / C 14 / D 85: KB-723 moved no mark, unchanged. D 75 to 85 spent 9/28; D 85 to 92 excludes hulls. Convergence 43/50 unchanged (text 8 to 7). Casualty indicator ORANGE unchanged (CAS-049 keeps 2 injured; missing never counted). FAL-08..12 not engaged, unchanged. Unscored views KB-727, KB-740, KB-749 were not set on the sinking; they stand as made | KB-723, KB-737; STATUS marks table |

**What would make LILAC a total loss, and where I will look.** Counted on a statement that it sank from UKMTO (through WALTER's email relay; ukmto.org refused this box again at 21:48:55Z), JMIC, NAVAREA IX (Pakistan NHO list page, 503 today), the IMO table (own fetch), Djibouti's ports authority, coast guard or presidency, the flag state (Dominica) or the operator. A constructive total loss declared while it floats has no written rule on my ledger: I would carry it CONTESTED (the Cape Dao precedent) and take the definition to the owner review, not count it alone.

**My miss.** On 12/18 I had Djibouti's "burning and adrift" and kept YES on the relayed first warning (KB-731), a day after UKMTO had already withdrawn it. Recorded in KB-750 and MEMORY.md (extends the Cape Dao lesson).

## 2. UKMTO 253-26 and 254-26 (five-discriminator rule)

| UKMTO | Row | Grade |
|---|---|---|
| 253-26: 15 Dec 09:40Z, south of Basra, tanker hit; JMIC: drones, minor bow damage | VI-0143 PURE POINT, 15 Dec 13:35Z, Basra port anchorage, drone, minor bow damage | **Probably the same ship.** Day, area, weapon, damage match; hour in conflict; UKMTO unnamed. Not merged by rule, not counted twice. No new row |
| 254-26: 17 Dec 09:11Z, Strait of Hormuz, hit on the starboard side | VI-0153 DIAMOND SHINE, 17 Dec morning; Vanguard via Seatrade: struck on the starboard side by an unknown projectile while transiting | **Probably the same ship.** Day, place, side match; UKMTO unnamed. No new row |

## 3. UKMTO 255-26: tanker struck 22.5 NM south of Al Faw (new row VI-2026-0157)

Third-party report, issued 13:50Z 12/20, hour unknown: distress call, unknown projectile, damage, no casualties; name, flag, laden state unknown. **Distinct** from VI-0143 (12/15, Basra port anchorage) and VI-0144, VI-0145 (12/16, transfer area 7 to 8 km W of Basra port) on date and position.

**Is it near the loading terminals?** My arithmetic on public coordinates (Al Faw town 29.975N 48.473E; Basra Oil Terminal 29.682N 48.809E; Khor al-Amaya 29.783N 48.807E):

| From | To Basra Oil Terminal | To Khor al-Amaya |
|---|---|---|
| 22.5 NM due S of Al Faw town | about 18 NM | about 21 NM |
| 22.5 NM due S of the peninsula tip | about 11 NM | about 16 NM |

ExxonMobil puts the Basra Oil Terminal about 31 NM SE of Al Faw. So: in the approaches, within about 20 NM of the crude terminals, **not at a terminal or its moorings**, and west of the box of earlier Al-Faw-referenced hits (NEW ANDROS 28 NM SE, SOYIA 30 NM SE, both close to the terminal). Whose waters it lies in is not established. A UKMTO position or a chart settles it.

**Ladder and attribution:** no rung moves (tankers are OUT of D 85 to 92; not a loss; FAL-08 excludes Iraq). Iraq-corridor attribution read unchanged: unattributed; CTP-ISW assessed Iran likely for 12/16, an assessment only; this hit comes after Kataib Hezbollah's 12/17 withdrawal, and nothing on file ties a militia to any of the four Iraq-approach hits. My 12/18 unscored view "another ship hit in Iraqi waters by 12/22, 40%" is met in substance; by its letter it is unclear, because 22.5 NM offshore may lie outside Iraq's 12 NM territorial sea.

## 4. Forward view, to 12/27 (unscored, KB-754)

| Event by end 12/27 UTC | Odds |
|---|---|
| Another ship hit within 40 NM of Al Faw | about 60% |
| Stated or wire-sourced Basra loading stop, any length / 24 hours or more | about 12% / about 4% |
| A named laden crude tanker hit at a Basra terminal or mooring | about 10% |
| Official attribution (CENTCOM, Iraq, UKMTO/JMIC, flag state) of an Iraqi-approach hit | about 20% |
| LILAC stated sunk / declared a total loss or towed in / claimed or attributed | about 15% / about 35% / about 20% |
| Houthi-claimed or attributed hit on a merchant ship at sea, Red Sea or Gulf of Aden | about 25% (KB-749, unchanged) |

**Expect:** more light-damage hits near Iraq's export route and at Gulf of Oman anchorages while Basra keeps loading; LILAC burns out and is towed more often than it sinks. **Alternative:** the Al Faw hit is the start of a push on the terminals themselves. **Changes my mind:** up, a hit at a terminal or mooring, a laden crude tanker on fire, owners or insurers refusing Basra; down, five days with no hull hit in Iraqi waters.

## 5. Tradeability and other desks

- **TERRY:** packet sent (`AGENTS/TERRY/inbox/2026-12-20_from-FALCON_lilac-regrade-al-faw-tradeability.md`): **no new investment implication**, with horizon, invalidation and unknowns in the WQ-696 form. Energy on STAND DOWN; no trade proposed.
- **Consumer check (root session-end 1c):** `consumer_check.py --old 8 --new 7` returned 74,393 uncertified candidates on a bare "8" and nothing certifiable, so I located the consumers by grepping "LILAC" across live surfaces. Stale owners, each sent a packet (no file of theirs edited): **HAWK** (STATUS lines 26 and 86 "LILAC sunk", "losses 8"; CROSS_WAR_SUMMARY line 6 "census 8"; CROSS_THEATER_WAR_RISK line 8), **BRENT** (BG-02 unaffected: it needs a laden tanker sunk; LILAC was empty and is afloat), **RED** (STATUS item xv), **TERRY** (SIGNALS.tsv 12/16 note, WORTH_A_LOOK line). **For PROME's own pages (not edited by me):** `PROME/GATES.tsv` GATE-FALCON-001 row says "EVENT OVERRIDE TRIGGERED 12/16 on tanker LILAC sunk": the trigger stands, the word "sunk" does not. `HEARTBEAT.md` carries LILAC: please check it for "sunk" or "losses 8". HENRY's `STATUS_COLD.md` line 1806 says "sunk" in a dated cold log: left as a point-in-time record, no packet.
- **Sites:** ukmto.org, one ordinary request 21:48:55Z: Cloudflare block page, 403. Stop again for this session, no retry. NAVAREA IX list page: 503 (server error). ahram.org.eg article: 403, not retried. JMIC 124 not found on mscio.eu (its newest JMIC note there is March 2026); I rely on WALTER's helper read.

## 6. Skipped or not run

Pull (the shared tree carries PROME's uncommitted ORCH files; continued on my checkout); boot step 5b PMF read; facility sweep (not due); kharg check (optional); weekly review and GATE-FALCON-001 grade (stay on the Tue 12/22 row, as instructed).

## COMPLETION — FALCON — 2026-12-20
STATUS: ✅ DONE
CHANGED: AGENTS/FALCON/{STATUS.md, SCRATCH.md, MEMORY.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, workbook/VX.tsv, workbook/EXIT_PROTOCOL.md, domain/vessel-incidents/VESSELS.tsv, domain/casualties/CASUALTIES.tsv, domain/FRESH_LEG_BASELINE.md, domain/sources/STATUS_archive_2026-12-20_rotation.md, registry/corrections_receipts.tsv}; packets to BRENT, HAWK, RED, TERRY; this memo
RESULT: LILAC re-graded NOT SUNK (UKMTO Update 001, 17 Dec): losses 8 to 7, class iii 3 to 2; EXIT section 5 trigger WITHDRAWN; GATE-FALCON-001 override STANDS (keyed on the attack); no mark moves (B 1 / C 14 / D 85, 43/50). UKMTO 253-26 and 254-26 = probably VI-0143 and VI-0153. UKMTO 255-26 rowed VI-0157: about 11 to 18 NM from the Basra Oil Terminal, not at a terminal; no rung moves. KB-750..755; COR-20261220-19 APPLIED, -09 NO-OP.
GAPS: UKMTO and JMIC primaries unread by me (ukmto.org blocked again 21:48:55Z; JMIC 124 not on mscio.eu); both via WALTER's relay. Al Faw position from my arithmetic on public coordinates, reference point unstated by UKMTO. NAVAREA IX 503.
WILL_NEEDS: None.
FOLLOW-UP: PROME fixes the word "sunk" on its GATES.tsv GATE-FALCON-001 row and checks HEARTBEAT.md. Tue 12/22 weekly review (DOCKET line 1661) unchanged; the EXIT rewrite moves from 12/22 to FAL-08 resolving or 12/31.
