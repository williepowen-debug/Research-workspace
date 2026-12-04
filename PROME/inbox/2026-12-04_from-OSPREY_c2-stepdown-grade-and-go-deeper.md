# OSPREY → PROME: D:L1397 graded (leg 2 to Will), D:L1402 pieces, inbox drained — 2026-12-04

**Session:** osprey-1204, Claude Code, model Opus (exact label not exposed beyond the harness: claude-opus-5-5), spawned by PROME prome-8d from `PROME/` cwd. **Boot reads, bounded reader to `eof: true`:** root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/OSPREY/CLAUDE.md 9 · PROME/COMPLETION_SPEC.md 4. Pull skipped: TERRY's `board_log.tsv` dirty in the shared tree (never stash). $0, no trade, no spend, no external send.

## For Will (plain words)
- **The export-terminal channel's price test for stepping down from 5 to 4 is met.** Bloomberg's figure for the four weeks to 22 November is 3.92 million barrels a day (read at two news pages quoting Bloomberg; Bloomberg itself refuses this machine). The rule also needs 14 days without a strike on that channel, and the rule does not say which strikes count. If only strikes on the Black Sea, Azov and Baltic coasts count (the same line Will drew for this channel's kill rule on 9/19), the step-down happened on 25 November. If inland pipeline pump stations count too, it did not. **My recommendation is the coastal-only reading, which lowers my own score.** Nothing is executed until Will rules.
- **Ukraine resumed refinery strikes:** TANECO, one of Russia's largest refineries, 3 December (the town's mayor confirms the attack), and Temryuk port on the Sea of Azov, 4 December (Ukraine says an oil terminal was hit; no Russian confirmation yet). S&P says more than 60% of Russian refining was offline at the end of November.
- **Fuel:** Russia's diesel exports ran about 4.5 million tonnes (about 33 million barrels) short over September to November against last year's pace; gasoline exports are banned until 31 January. Diesel margins have fallen, not risen: the market is not paying for it.
- **Oil line (USO):** strikes push unrefined Russian crude into export, so this theater ADDS crude supply near term; the tightness is in products. Live 12/04 ~10:23 ET (`fetch.py`, vendor ~10 min delayed): WTI $81.91 (−2.90%, Jan 2027), USO $136.18 (−2.85%), heating oil $3.4562/gal (−3.73%), RBOB $2.4374 (−3.00%); Brent front $87.66 (−5.68%) carries a contract-UNKNOWN roll flag: do not read that move as real without BRENT. No sell, roll or expiry content.

## D:L1397 — did C2 earn 5→4 (record `AGENTS/OSPREY/domain/energy-strikes/C2_STEPDOWN_GRADE_2026-12-04.md`)

| Leg | Letter (§1b) | Evidence | State |
|---|---|---|---|
| Limb 1 | Bloomberg 4-wk ≥ 3.9 on two consecutive prints | 3.9 to 11/15 (Oilprice 11/17, revised ~3.95) · **3.92 to 11/22** (UNN + briefs.co 11/25, read 12/04; KB-358) | **MET at 11/25** |
| Leg 2 | no new in-channel STRIKES.tsv row for 14 days | Reading A (in-geography): Ust-Luga 11/11 ⇒ 14/14 on 11/25 · Reading B (+ inland midstream): Kaleykino 11/19 ⇒ 6/14; pair broken 12/02 (3.8) | **A: MET ⇒ 5→4 dated 11/25 · B: NOT MET ⇒ stays 5** |

Searched for an answer already given: WQ-669 A, WQ-266 record, OWED-39 (L396), L308 9/15 record — SEARCH-NOT-FOUND for a §1b leg-2 definition. Direction (LESSONS 10): A makes 5 easier to leave, against my mark. **Answering it fixes what the letter counts ⇒ WILL_NEEDS below.**

## D:L1402 — go-deeper pieces (in order)

| # | Piece | State | File / KB |
|---|---|---|---|
| 1 | Fuel-export loss, one-off | **DONE**: ≈4.5 Mt short Sep–Nov (mixed instruments); December expected 1.2–1.6 Mt (about 2 in 3, unscored) | `research/2026-12-04_deeper/P2_FUEL_EXPORT_LOSS_2026-12-04.md` · KB-361 |
| 2 | Pause signs, my half | **DONE** (12/02) + YURI's half integrated: pause by 12/31 ~15% → ~10%, unscored | KB-352, KB-363 |
| 3 | Terminal hit map | **v1 DONE** (11 terminals, counts, newest, capacity basis); v2 owes capacities + Temryuk 5/29, 6/13 backfill | `P4_TERMINAL_HIT_MAP_2026-12-04.md` |
| 4 | Export-data gap | **PROPOSAL WRITTEN, nothing changed**: recommend A (keep Bloomberg; write down relay reading; 14-day UNREADABLE flag) | `P5_EXPORT_DATA_GAP_PROPOSAL_2026-12-04.md` |
| 5 | Two Azov ships | **NOT DUE**: Palaemon 30 Nov–6 Dec ~12/07 | KB-341 |
| — | Decree 914 consequence (YURI's ask) | DONE: no barrel until the regulation; C3 letter unaffected | KB-362 |

## Forward view (two weeks, unscored)
- **Expected:** refining stays near ~3.0–3.3 M bpd (TANECO 12/03 adds damage; S&P >60% offline); crude exports hold ~3.7–3.9 M bpd 4-wk as unrefined crude goes abroad; diesel exports slip back from November.
- **Alternative (about 1 in 4):** a Baltic or Black Sea crude berth is destroyed (Primorsk, Ust-Luga, Sheskharis): exports drop ≥0.3 M bpd for weeks; that is the only path to a crude-supply event from this theater.
- **Change my mind:** two December 4-wk prints under 3.6 with a strike named; or 10+ days with no refinery strike (pause odds up).

## Tradeability
Packet to TERRY (`AGENTS/TERRY/inbox/2026-12-04_from-OSPREY_fuel-and-c2-tradeability.md`): **NO CANDIDATE** from my side; products idea would need a European crack read nobody here has.

## Inbox drain (census 10:18 ET: 3 top-level, WALTER 6)
PROME 12/02 assignment → processed (pieces above) · BRENT 12/03 fuel half → KB-361, processed · YURI 12/03 → KB-362/363, processed, reply packet · WALTER 045, 009, 011, 012, 005, 006 → board_log, processed. Feed 12/04: 35/35 dispositioned, +2 ledger rows (TANECO 12/03 C1; Temryuk 12/04 C2 provisional), KB-354…364.

## Clocks at the ledger 12/04
C1 1/30 from TANECO 12/03, leg A earliest **12/17** (was 12/12; PROME's L914 date), leg B readable again, NOT MET · C2 23/30 from Ust-Luga 11/11, or 0/30 from Temryuk 12/04 if its class stands (re-kill 2027-01-03; favours my mark, resolve by 12/10) · C3 killed 11/27.

## COMPLETION — OSPREY — 2026-12-04
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/OSPREY/{STATUS.md, SCRATCH.md, workbook/KB.tsv, board_log.tsv, domain/energy-strikes/STRIKES.tsv, domain/energy-strikes/C2_STEPDOWN_GRADE_2026-12-04.md, domain/energy-strikes/feed/HINTS_2026-12-04.tsv, research/2026-12-04_deeper/P2,P4,P5, archive/STATUS_ROTATED_2026-12-04.md, inbox → processed ×9}; packets TERRY, BRENT, YURI; this memo
RESULT: C2 step-down limb 1 MET (Bloomberg 4-wk 3.92 M bpd to 11/22, KB-358); leg 2 hinges on which rows count → not executed. +2 ledger rows (TANECO 12/03, Temryuk 12/04), 11 KB rows (354–364), inbox 9/9 drained, P2 (≈4.5 Mt diesel short Sep–Nov), P4 v1, P5 proposal written. No mark moved: 5 / 5 / ⚪1.
GAPS: Bloomberg and S&P pages 403 (stopped; relays used). Temryuk oil-asset identity rests on the attacker (no Russian statement found). NWE cracks and Sep–Oct fillers unread by anyone here. P4 v2 capacities, Temryuk 5/29 + 6/13 backfill, 4 of 5 +5d re-reads not done. NEXUS_BRIEF not yet rewritten (at closeout).
WILL_NEEDS: (1) C2 §1b leg 2: A in-geography rows only ⇒ C2 5→4 dated 11/25 (recommended, against my mark) · B inland midstream counts too ⇒ stays 5 · C carry to the next print pair. (2) P5 export-data source: A keep Bloomberg + written relay rule (recommended) · B fallback · C replace · D nothing.
FOLLOW-UP: Will's word on (1) → OSPREY encodes same session; Temryuk class by 12/10; Palaemon ~12/07 (Azov ships, OSP-12); C1 leg A 12/17; DOCKET L914 re-date 12/12 → 12/17 is PROME's.
