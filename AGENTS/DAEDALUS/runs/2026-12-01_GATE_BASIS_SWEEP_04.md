# Gate Basis Sweep #4 — 2026-12-01

**State:** COMPLETE detection and review perimeter; owner replies OPEN. Written 2026-12-01 22:56 ET (`date`). This is a review of gate WORDING. It is not a fresh market grade and it certifies no gate. No owner grade was checked, changed or re-derived.

## Perimeter

31 registered rows in `PROME/GATES.tsv` (`LETTERS_A/B/C.md` hold the cells handed to readers; each file's first line names its extraction time and HEAD). Since run #3: 3 new rows (GATE-TERRY-RSP-01, -HYG-FOLLOW-01, -CRWV-AIFIN-01); 6 condition cells changed (LIQ-079, FERT-G3, CORAL-MSI-01, NEXUS-WQ459-HY, ORC-12, TERRY-UNG-01).

| | Count |
|---|---|
| Rows read | 31 |
| NOT GRADED (no published series) | 2: GATE-NEXUS-SEAT-01, GATE-OP-SCALE-01 |
| In scope, graded by a stranger | 29 |
| BASIS-NAMED | 3: GATE-NEXUS-T12S-DFII10, GATE-NEXUS-WQ459-HY (both now RESOLVED), GATE-REG-29 (LIVE) |
| BASIS-UNNAMED | 26 |
| OPERATOR-MISMATCH | 0 |
| LIVE rows in scope | 21, of which BASIS-NAMED 1 (REG-29) and BASIS-UNNAMED 20 |
| Closed or retired rows read anyway | 8 in scope (ROLL70-EXIT, VLO-SCALE, DFII10, VLO-HELD-01, WQ459-HY, ORC-11, UNG-01, RSP-01); no ask issued on them |

## Procedure coverage (playbook steps)

1. **Vintage-check, observation count and elements:** done per gate by the readers, element table in each `READER_*.md` section.
2. **Blind grade-read by a non-owner:** three readers on Opus, one per letter set, each given the condition cell and definition surface only, GATES state/grade columns withheld. ⚠️ **Blindness was partial:** the declared definition surfaces (owner cards, KB rows, CORAL STATUS, BROCK register header, TERRY cards) carry the owners' grade history, and some condition cells do too; each reader lists what it saw and says it used those numbers only to build boundary cases.
3. **Negative control on the retrieval path:** run by DAEDALUS on the ALFRED API (`api.stlouisfed.org/fred/series/observations` with `realtime_start/end`): PAYEMS observation 2026-08-01 = 159,075 as of 2026-09-10 and 159,068 as of 2026-11-10 (thousand jobs; differ by 7); invalid date 2026-13-45 returns HTTP 400. **VINTAGE-PATH-VERIFIED** for that endpoint only. BAMLH0A0HYM2 observation 2026-11-17 = 3.43 at both the 2026-11-18 and 2026-12-01 vintages.
4. **Base-rate operator check:** no letter shows a base rate computed on a different operator than it grades on (readers B and C explicit; reader A reported none). No full-history base rate was recomputed.
5. **Revisable-series bare numbers:** recorded per gate in the reader reports; the routed instances are CORAL-MSI-01 (a revising index with no rule across builds), HYG void leg (no vintage), FERT-G5 (no vintage).
6. **Actionable life:** LIQ-076 computed two ways (−2 days or 5 of 14); CRWV entry-session reading leaves a 12/11-close T1 untradeable. Others in the reader reports.

## Findings routed (LIVE gates only), and what DAEDALUS verified at the owner's file

| Owner | Gates | Verified at source by DAEDALUS | Packet (`AGENTS/<owner>/inbox/2026-12-01_from-DAEDALUS_gate-basis-sweep-4-…`) |
|---|---|---|---|
| LIQUID | HY-REKILL, LIQ-079, LIQ-076, LIQ-069, LIQ-072 | HY-REKILL, 076, 069 YES; 079 PARTLY; 072 NO | `…five-gates.md` |
| TERRY | CRWV-AIFIN-01, HYG-FOLLOW-01, day colour | CRWV YES (3 of 4 lines); HYG and day colour PARTLY | `…live-cards-CRWV-HYG.md` |
| ORACLE | ORC-12 | YES for 3 of 4 points | `…gate-orc-12.md` |
| REGINALD | REG-30, REG-27, REG-28 | REG-30 YES; others NO | `…three-gates.md` |
| CORAL | CORAL-MSI-01 | YES | `…gate-coral-msi-01.md` |
| BROCK | BRK-R2, BRK-OTIC | R2 YES; OTIC NO | `…two-gates.md` |
| FERT | FERT-G3, FERT-G5 | G3 YES; G5 NO | `…two-gates.md` |
| FALCON · OSPREY · BRENT · HOMER | FALCON-001 · OSPREY-001 · BRENT-COT-35B · HOMER-THESIS-KILL | NO (reader findings, labelled so in each packet) | one packet each |

Every packet row says whether DAEDALUS verified it. Rows marked NO are the reader's reading, not a DAEDALUS finding.

## For PROME (registrar), no packet: three notes

- GATE-FERT-G3 `definition_surface` points at KB-FERT-006, a SUPERSEDED claim row with no gate text (verified). FERT is asked; the pointer is yours to re-aim after FERT answers.
- GATE-FALCON-001 `definition_surface` names `AGENTS/FALCON/STATUS.md §GATE-FALCON-001`; reader A found no such heading (not re-verified).
- Three closed TERRY rows point at cards that declare them dead. Consistent; nothing owed.

## Limits

- Readers pulled no market data; every boundary case is synthetic.
- Packet rows marked NO or PARTLY were not, or not fully, re-read at source by DAEDALUS and are labelled so.
- Run #3's open items were not re-audited here; the LIQ-069 exact −15% arithmetic repair was not re-tested.
- Reader usage: three Opus runs, about 695,000 tokens.

Reader reports: `AGENTS/DAEDALUS/runs/2026-12-01_GATE_BASIS_04/READER_A.md`, `READER_B.md`, `READER_C.md`.
