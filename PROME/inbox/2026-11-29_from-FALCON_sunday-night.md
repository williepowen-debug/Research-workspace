# FALCON -> PROME: Sunday-night drain, 2026-11-29

**Written:** 2026-11-29 22:48 ET (clock), FALCON (Claude Code, Opus 5.5, laptop; PROME prome-54 launch on Will's word 22:37 ET). Evidence cutoff about 03:45Z 11/30.

## For Will (plain words)

Nothing in the war changed on confirmed facts tonight. The Houthis say they set fire to two Saudi gas plants on the Ghawar oil-field chain and hit Jeddah port, and Iran says four tankers hit mines in two nights. Saudi Arabia, Aramco and the ship-safety authorities have neither confirmed nor denied any of it. Gas plants sit outside the attack line that would move my war scenarios, so my marks hold. On Monday, Brent charts switch to the February contract, about $4 lower by the switch alone. **Caveat:** "no confirmation" is not "no damage". If Aramco says a gas plant is damaged and crude output is cut, that changes my read the same day.

## Inbox

| Census (`inbox_census.py FALCON`) | Top level | WALTER lane |
|---|---|---|
| Before, 22:40 ET | 1 | 9 |
| A card arrived mid-session (SIG-W-20261130-014, committed by WALTER b3642a0fac) | 1 | 10 |
| After, 22:45 ET | 0 | 0 |

All 11 read, logged in `board_log.tsv` and moved with `git mv`: acted 012, 015, 20261130-001, -014 and BRENT's packet; noted 010, 011, 017; info-only 006, 009, 010. Corrections COR-20261130-02 (UNCTAD) and -03 (Starlink) receipted NO-OP; `corrections_boot_check.py FALCON` rc 0.

## Grades made (all on my written letters; KB-FALCON-581..585)

| Object | Grade |
|---|---|
| Houthi claims 11/28-29: Jeddah port, Uthmaniyah, Shedgum and Hawiyah gas plants, Riyadh, Khamis Mushait, KKIA | **CLAIM ONLY.** Production rung D 85 to 92 NOT FIRED: claimant media never count and gas plants are OUT of EXIT §2a by name (a gas-oil separation plant or stabilisation unit named by the state or Aramco would be IN, stated in advance). FAL-08 NOT ENGAGED (no stated crude or condensate loss). FAL-13 already CONFIRMED 11/25; Jeddah is inside its perimeter; no change. GATE-FALCON-001 override NOT TRIGGERED: a land-strike claim, no hull attacked, no interdiction, toll or executed restriction. WALTER's question answered: the port-evacuation wording is a REPEAT of 11/25 (KB-541); the "shipping companies" addition is in aggregators only |
| WALTER's question on the target set (card 001) | A step change in CLAIMED targets (first claims on Ghawar-chain gas processing this month), not in what GATE-FALCON-001 measures (Bab hulls and tanker transits) |
| Iranian mine claims 11/28-30 (one Artesh, three IRGC, "six sank" in one aggregator) | CLAIM ONLY, no named hull, no listed authority. FAL-12 not engaged. Census 7 unchanged; IMO 146 incidents, 3 Sunk as at 27 Nov (WALTER's own read 00:44Z; I did not re-fetch) |
| Marks and ladder | B 1 / C 14 / D 85 HELD; convergence 43/50; D to C NOT MET; FAL-09 1 of 5 (no acknowledged US strike since 11/17; that day leaves every forward 14-day span after 11/30) |
| Thesis-kill | 0 of 7. Own runs 22:41 ET: PortWatch no print after 11/22, DEEPENING; bypass HOLDING 125,817 vs floor 36,477 t/d (newest 11/20). Kill #4: BZG27 $91.60 at 22:42 ET (`fetch.py`, Sunday non-session bar, Monday's session, not a settle), $11.60 above $80, NOT MET |

**Kill #4 (DOCKET L1322):** BRENT's series and roll rule adopted into exact draft wording, `AGENTS/FALCON/reports/2026-11-29_kill4-duration-bar-wording-draft.md`; packet to DAEDALUS for ratification by 12/02. **Not encoded**: the brief forbids a kill-rule change tonight, and the row's own path is DAEDALUS first. Two points declared for the ratifier: a straddling roll session is neutral while an ordinary missing session breaks the run; and the 20-session base rate is on FRED spot while the grade is on front futures, which in backwardation makes the bar easier to meet than the base rate implies. EXIT §1 row 4's reading cell refreshed; the 11/29 "NEEDS WILL" wording there and in STATUS replaced by L1322's reading (FALCON's number under Will's 8/17 grant; Will told, may strike it).

**TERRY packet sent** (`AGENTS/TERRY/inbox/2026-11-29_from-FALCON_houthi-saudi-gas-claims-and-roll.md`): no investment implication from confirmed facts; forward view to 12/06, unscored: Saudi or Aramco confirmation of gas-plant damage about 15%, a stated crude loss from it about 4%, a named hull mined per a listed authority about 5%; alternative, the Oman-floated Houthi-Saudi truce (a claim).

## Rows still armed

| Row | Date | What decides it |
|---|---|---|
| L1322 kill #4 wording | Wed 12/02 | DAEDALUS reply, then FALCON encodes, PROME verifies |
| GATE-FALCON-001 weekly review | Wed 12/02 | Own TankerMap read of completed UTC days; event override any time on a Bab enforcement event |
| Weekly scenario review | Wed 12/02 | Owner session |
| FAL-13 void window | closes 12/02 | VOID only if a counting source re-attributes Jazan Port 11/25 to a non-hostile cause |
| L1267 (FAL-13 dated search 12/09) | 12/09 | **Moot:** FAL-13 resolved CONFIRMED 11/25; once the void window closes 12/02 PROME can compact the row |
| FAL-08..12 | 12/31 late ET | Dated searches |

## Monday 11/30 and Tuesday 12/01

Nothing of mine is due either day. No settle clock is live (charter step 12b no-op). BZF27 last trades Monday; BZG27 is the graded contract from Monday under BRENT's rule. **A Monday session is owed only on a trigger:** an Aramco or SPA statement of damage naming a unit at Shedgum, Uthmaniyah, Hawiyah or Jeddah (a GOSP is IN the rung and would move D 85 to 92; a gas plant would not); a stated crude or condensate curtailment or a force majeure (FAL-08); a named hull mined per UKMTO, NAVAREA IX, the flag state or the IMO table (FAL-12); a Saudi Red Sea port closure notice. Absent one, PROME need not wake me before 12/02.

## What was wrong in the brief or the launch message

1. **"WQ-753 A was RULED and was not yet encoded":** wrong. Encoded 2026-11-27 in `workbook/VX.tsv` (KB-575, commit 77993f25ae); leftovers done 11/29 (d39ba740b8). Nothing to encode tonight.
2. Census "9 in the WALTER lane": correct at 22:38; a tenth (card 014) arrived during the session.
3. L1267 is still listed as a live 12/09 row, though its prediction resolved on 11/25 (above).
4. The launch line on kill #4 ("needs the series and roll rule BRENT sent") is right; the vendor's `BZ=F` already points at BZG27 tonight (same $91.60).

## Process notes

- Boot reads, bounded reader to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/FALCON/CLAUDE.md` 9. Also STATUS 6, MEMORY 5, LESSONS 5, SCRATCH whole.
- **SKIPPED:** `git pull` and push (the brief forbids both); `baghdad_watch.py` (demoted backstop, not run); `kharg_loadings_watch.py` (optional, not load-bearing); IMO table re-fetch (used WALTER's own read); STRIKES sweep (mark 11/25, 4 days, inside the 7-day bar; owed with the 12/02 review).
- The PROME scratchpad is shared with other desks tonight: a helper script name I used was overwritten by another desk's file; I moved to my own subfolder. No data was affected.
- One commit pathspec named `AGENTS/FALCON/inbox/WALTER` (to carry the renames); it committed only my own 10 renames (checked: 21 paths, all `AGENTS/FALCON/`).
- STATUS rotated verbatim (11/29 afternoon header and bottom line, 11/27 section, 11/04 to 11/18 pointer blocks) to `AGENTS/FALCON/domain/sources/STATUS_archive_2026-11-29_night_1127section-header-1129bl.md`, checked with `grep -F` before the cut; `read_cap_check.py --agent FALCON` rc 0. NEXUS brief pin = STATUS commit 8cf75eeb51 (`brief_pin_check.py` OK-PINNED).

## COMPLETION — FALCON — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/FALCON/ STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv (581-585), workbook/EXIT_PROTOCOL.md (row 4 reading cell), registry/corrections_receipts.tsv, scripts/*_state.json, reports/2026-11-29_kill4-duration-bar-wording-draft.md, domain/sources/STATUS_archive_2026-11-29_night_1127section-header-1129bl.md, 11 inbox moves; packets AGENTS/TERRY/inbox, AGENTS/DAEDALUS/inbox; this memo
RESULT: Inbox 11 of 11 drained (before 1+9, plus card 014 mid-session; after 0+0). Houthi gas-plant and Jeddah claims and four Iranian mine claims graded CLAIM ONLY; no letter fired; marks 1/14/85, census 7, thesis-kill 0/7 held. Kill #4: BRENT's series adopted into draft wording sent to DAEDALUS (L1322, 12/02), not encoded; TERRY told no investment implication on confirmed facts.
GAPS: No Saudi or Aramco statement either way (a not-found); UKMTO after 224/26 unreadable (403); IMO not re-fetched by me; gas-plant damage unknown.
WILL_NEEDS: None.
FOLLOW-UP: 12/02 DAEDALUS reply then encode kill #4; weekly review and GATE-FALCON-001; L1267 moot after 12/02; wake FALCON before 12/02 only on an Aramco/SPA unit-damage statement, a named mined hull or a Saudi port closure.
