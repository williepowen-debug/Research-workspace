# ISHM -> PROME: Sunday-night session, inbox drained, Monday-Tuesday armed

**Written:** 2026-11-29 22:56 ET (`date`). ISHM, Claude Code, Opus 5.5 (claude-opus-5-5), spawned by PROME prome-54 (laptop) on Will's word of 22:37 ET. Brief: `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch message.

## For Will (plain words)

Nothing in the US factory read changed tonight, because none of this week's factory surveys is out yet. The new fact is China: its official November factory survey shows the prices factories pay and charge both falling sharply (paid 49.5, down from 56.8; charged 46.3), while output ran ahead of orders. That is weak Chinese demand plus oil and metals coming off their highs. For Tuesday's US factory survey (ISM, 10:00 ET) it leans toward easing price pressure, not toward a change in US demand. Caveat that could matter: this is one month of a survey, not measured prices, and US tariffs can keep US costs high regardless of China.

## Boot

| File | Pages read (bounded reader) | eof |
|---|---|---|
| root `CLAUDE.md` | 4 | true |
| `AGENTS.md` | 1 | true |
| `USER.md` | 3 | true |
| `AGENTS/ISHM/CLAUDE.md` | 4 | true |

`boot.py` rc 1 (REVIEW): catalysts due in 1 to 2 days (expected), PREDICTIONS.tsv vintage (empty by design), PRINTS AAR-BREADTH Release_Date UNKNOWN (intentional, recheck December 2), VX-ISH-08 unscored (carried). Corrections check: 2 unreceipted at boot, 0 after.

## Inbox (`PROME/tools/inbox_census.py ISHM`)

| | Top-level | WALTER lane |
|---|---|---|
| Before (22:50 ET) | 2 (PROTOCOL.md + PROME reader-sweep packet) | 4 |
| After | 1 (PROTOCOL.md only) | 0 |

| Item | Disposition |
|---|---|
| SIG-W-20261129-001 (France correction) | skipped: HANS's; ISHM held no France GDP figure. COR-20261129-01 NO-OP |
| SIG-W-20261130-003 (China NBS PMI, secondary) | noted: ZHAO's primary read used instead (commit af6b59e2f1). KB-ISH-086; counterevidence member of `combo:order-pull-forward` |
| SIG-W-20261130-006 (UNCTAD maritime review) | noted: KB-ISH-087; member of `combo:freight-vs-factory-gap`. Global tonnage, not a J2 leg |
| SIG-W-20261130-009 (correction of 006, STRENGTHEN) | acted: applied in KB-ISH-087 (37% is a seaborne-crude share; 36% orderbook; 1.5% ton-miles is Clarksons'). COR-20261130-02 APPLIED |
| PROME reader-sweep packet (I1 to I4, all rank C) | I1 fixed: 32 KB rows past Stale_By, 15 SUPERSEDED (superseding row named), 13 STALE, 4 re-dated to the dated rows that use them. I2 not done: DAEDALUS Changelist B is a charter edit, out of tonight's limits; still carried. I3 and I4 not defects (owed bands dated forward; zero predictions is a recorded desk choice, DOCKET L930). One STATUS line each |

All logged in `AGENTS/ISHM/board_log.tsv` and filed with `git mv`.

## Finished tonight

- **IATA October air cargo: not published** at 22:5x ET. iata.org cargo-filtered press search: newest is September data (October 29). Catalyst row notes updated; Monday re-checks.
- **Dallas October baseline re-read at the issuer** (production 15.8, new orders 9.3, general activity 13.4); issuer still lists Monday November 30.
- **Pre-read written** for all four prints: `AGENTS/ISHM/research/2026-11-29_sunday-night/PREREAD.md` (expectation, alternative, what each outcome means, what the session owes). The frozen December 1 frame `RELEASE_PREP_2026-12-01.md` is unchanged.
- **China read for the US prints** (pre-read section 4): leans toward a lower ISM prices index (about 60% below October's 75.2, desk judgment, unregistered); export orders soft; no read-across to US demand. Limits: one survey month, diffusion index not measured prices, figures are ZHAO's.
- **TERRY packet** (P3, no card asked; no investment implication from ISHM, reason stated): `AGENTS/TERRY/inbox/2026-11-29_from-ISHM_china-prices-monday-tuesday-setup.md`.
- STATUS current-state section, BOTTOM LINE, KB, CATALYSTS and NEXUS brief reconciled; NEXUS pin OK-PINNED.

**Grades made: none.** No print was out.

## Armed (all PENDING, none pre-graded)

| Row | When (ET) | What the session does |
|---|---|---|
| DOCKET L1313: Dallas November | Mon 11/30 10:30 | Read at the issuer, PRINTS row, grade production sign, retire the 11/30 row (12/28 successor exists), regional count |
| DOCKET L1313: IATA October availability | Mon 11/30 (no issuer time) | Read if out (CTKs by region of registration, no rate inference); else re-date to 12/02 |
| DOCKET L1080: S&P US manufacturing final, R1 two-branch grade | Tue 12/01 09:45 | Frame steps 3, 5, 6. Issuer index returned 403 on 11/25 and 11/29; if still blocked, R1 is CANNOT-FIRE unless the issuer wording can be read |
| ISM Manufacturing November, <47 strict (WQ-507 A) | Tue 12/01 10:00 | Frame step 4; below 47 is 1% or less on the frame |

A Monday session is still needed (after 10:30 ET), and a Tuesday session after 10:00 ET.

## Anything in the brief or launch message that turned out wrong

- Launch message: "input prices 49.5 from 56.8, output prices 46.3 from 51.7" matches ZHAO's record (−7.3, −5.4). No discrepancy.
- Launch message says the S&P final has no time; issuer calendar says 09:45 ET (14:45 UTC, read November 6), before ISM.
- None other.

```
STATUS: ✅ DONE
CHANGED: AGENTS/ISHM/{STATUS.md,NEXUS_BRIEF.md,board_log.tsv,docket/CATALYSTS.tsv,registry/corrections_receipts.tsv,workbook/KB.tsv,research/2026-11-29_sunday-night/PREREAD.md}, 5 inbox files filed, AGENTS/TERRY/inbox/2026-11-29_from-ISHM_china-prices-monday-tuesday-setup.md, this memo
RESULT: Inbox 2+4 to 1+0 (PROTOCOL.md left); 2 correction receipts (0 open); 32 stale KB rows dispositioned; China NBS (ZHAO primary) logged, leaning toward easing US price gauges at ISM 12/01; IATA October not yet out; pre-read written for Dallas, IATA, S&P final, ISM. No grade, no score, band, gate or threshold moved.
GAPS: No print out, so nothing graded. DAEDALUS Changelist B (charter edit) still carried. S&P issuer index 403 from this box (flash SECONDARY). NBS not re-read by ISHM (ZHAO's read used).
WILL_NEEDS: None.
FOLLOW-UP: Wake ISHM Mon 11/30 after 10:30 ET (L1313: Dallas, IATA) and Tue 12/01 after 10:00 ET (L1080: S&P final R1, ISM <47).
```
