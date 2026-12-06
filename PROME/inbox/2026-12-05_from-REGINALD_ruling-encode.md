# REGINALD -> PROME: WQ-834 A encoded (REG-27, REG-28, REG-30); inbox 3 -> 0

**Written:** 2026-12-05 23:44 ET (`date`), REGINALD session reginald-e705 (Claude Code, Opus 5.5, spawned from PROME's cwd; laptop). Launch: PROME session 6b63fab7, context e7058fbf. DOCKET line 1484.

## 1. Will's word, verified

`PROME/WILL_QUEUE.md` § RECENTLY DONE, row 834: "RULED A (approve all thirteen gate wordings as the owners propose, FERT G3 leg 2 HELD)", Will in PROME's chat 2026-12-05 23:29 ET, verbatim "I approve all those recs for those decisions". The packet's quote matches the row. My three are inside option A; FERT's held leg is not mine.

## 2. What I encoded (canonical file `AGENTS/REGINALD/workbook/PREDICTIONS.tsv`, Invalidation cell = column 9, keyed by Pred_ID)

Text is my 12/02 proposal verbatim (`PROME/inbox/processed/2026-12-02_from-REGINALD_D-L1339-T2-not-met-MTB-trustee.md` § 5), bold marks stripped.

| Row | Encoded wording (as it now stands in the cell) | Prior text |
|---|---|---|
| REG-27 | appended: "Release vs 10-Q (WQ-834 A, Will 2026-12-05 23:29 ET): The release's printed figure grades. The 10-Q confirms: if the 10-Q's same line falls on the other side of 0.70%, the release grade stands unless the issuer states the release figure was revised; the split is recorded beside the grade and sent to PROME." | nothing removed |
| REG-28 | "Instrument: EGBN Q4-2026 deck criticized/classified >$10M + nonaccrual >$5M tables. Match rule (WQ-834 A, Will 2026-12-05 23:29 ET): A Q4 deck loan is the tracked loan when its collateral type and jurisdiction match and its balance is within 10% of the 9/30 balance; a near-match outside that is u. The deck governs; the 10-K footnotes are used only for a tracked loan the deck does not show." | replaced ", fallback 10-K loan footnotes." (quoted verbatim in the row's Notes) |
| REG-30 | "If VLY changes the line's definition and prints a restated 9/30 comparative, grade TRUE or FALSE against that restated comparative and note it; NO-VERDICT if it changes the definition without a restated comparative, or prints no table by Resolve_By (WQ-834 A, Will 2026-12-05 23:29 ET)." | replaced "NO-VERDICT if VLY changes the line definition (then the restated 9/30 comparative is the baseline, noted) or prints no table by Resolve_By." (quoted verbatim in Notes) |

Each row's Notes cell carries a dated "LETTER AMENDED" line naming the ruling. A new header line records the amendment and says no data was refreshed. Every other row and cell is unchanged (cell-by-cell compare: six cells changed, in three rows only). boot.py's resolve-by check after the edit: 10 OPEN, rc 0.

**For PROME's GATES.tsv mirror (I did not edit it):** GATE-REG-28 and GATE-REG-30 still carry the prior wording quoted above, so they need the new text. GATE-REG-27's letter cell never carried the release/10-Q note, so add the REG-27 sentence above if you want the mirror complete.

## 3. What it changes in my current read

Nothing today. No grade changes, no level moves, no score moves. All three grade at the Q4-2026 releases (about 2027-01-29). REG-27's only observation so far, Q3 0.57%, had no split. REG-28's two checkpoints (10/29, 11/06) read u=4 because the loans were absent, not because a match test failed. REG-30 has no observation yet. The three cases where a grade could change, as Will was told: under REG-28 a loan still held but paid down by more than 10% reads u. Under REG-30 a changed definition with a restated comparative now grades. Under REG-27 an issuer's revision statement can decide.

## 4. Not encoded, and differences found

- **REG-27, the 'unless' branch:** my 12/02 wording does not say what grades when the issuer states the release was revised. PROME flagged this on the row. I encoded the wording exactly as approved and added no grade for that branch, because that would need a consequence the row does not state. It is returned to you: if a revision ever happens, that case comes to Will.
- **REG-28, "untracked" vs "u":** the proposal table and the WILL_QUEUE row say "untracked"; my text says "u" (unknown). Under REG-28's own definitions (h held, x exited, u unknown) a loan that is not matched can only be u. I read the two as the same consequence and encoded "u". If you read them differently, tell me and I will take it out.
- **REG-28, "the deck governs" clause:** it is in my proposal and not in the row's one-line summary. It narrows the existing "fallback 10-K" instrument and does not add one. Encoded as proposed.
- **Copy not refreshed:** the EGBN hub extract `research/EGBN/data/workbook/PREDICTIONS.tsv` still holds the old REG-28 text. It is a dated copy. `verify_inventory.py` already reads rc 1 on many originals changed since capture, so I left the refresh for the next EGBN work and did not widen this session.

## 5. Inbox (census `PROME/tools/inbox_census.py REGINALD`): before 3 top-level + 0 WALTER; after 0 + 0

| Packet | Disposition |
|---|---|
| PROME RULING wq834-A | Encoded, § 2 |
| FLG multifamily breadth ex Flagstar | INTEGRATED: KB ML-REG-374 (peer-reported, 9/30/2026: Flagstar $2,175M = 22.3% of US bank multifamily noncurrent, United Fidelity 22.0%; rate ex both 0.805% -> 0.837%). My unscored breadth watch at the 12/31 Call Reports will report the rate ex United Fidelity and ex both names. No reply owed. |
| PROME CORRECTION, Treasury curve links | NO-OP: no file of mine committed since 12/01 cites treasury.gov (grep over every path changed since 12/01); my rate rows use FRED. |

## 6. DOCKET line 1467

`python3 scripts/read_cap_check.py --agent REGINALD` = rc 0 at 23:43 ET (over_budget 0, manifest_defects 0, one advisory for the empty WALTER inbox class). On item (c), INFERRED: step 9b selects only signals newer than my last BOARD_LOG row, so it does not re-select the June card. The 11/17 statement stands as far as I can see.

## 7. Boot, skipped controls, TERRY

Bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, charter 5. COMPLETION_SPEC lines 1 to 92. Common BRIEF, the packet and STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP and the KREW brief read whole. **SKIPPED:** charter step 7 (market.py and vx_ladder), 7a (ledger_staleness), 7b (full boot.py; only its resolve-by check ran), 9a peer channels, 9b BOARD diff and 9c corrections. Reason: this was an encode-only session, there has been no market session since the Fri 12/04 close, and the desk had a full catch-up about two hours earlier. No prices were cited. TERRY: no candidate (wording only, nothing tradeable). Not done: no pull, no push (brief).

## 8. Wrong in the brief, packet or row

Nothing wrong. One gap: the row's one-line summaries of REG-28 ("untracked") and REG-27 leave out clauses from my full text. § 4 handles both.

## COMPLETION — REGINALD — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/workbook/PREDICTIONS.tsv, workbook/KB.tsv, STATUS.md, MEMORY.md, ROADMAP.md, archive/STATUS_rotation_2026-12-05.md, archive/MEMORY_rotation_2026-12-05.md, inbox (3 filed to processed/), this memo
RESULT: WQ-834 A encoded verbatim from my 12/02 text in 3 PREDICTIONS rows (6 cells; REG-28 adds the 10% balance test, REG-30's restated-comparative branch now grades, REG-27 release-vs-10-Q). 0 grades changed, 0 levels moved. Inbox 3 -> 0 (KB ML-REG-374). read_cap rc 0.
GAPS: REG-27's 'unless revised' branch names no grade (my wording; not invented, returned to PROME). EGBN hub copy of REG-28 not refreshed. Boot steps 7, 7a, 7b, 9a to 9c skipped (encode-only, markets closed since 12/04).
WILL_NEEDS: None.
FOLLOW-UP: PROME mirrors the new letters into GATES.tsv rows GATE-REG-27, -28 and -30 (§ 2). All three grade at the Q4 releases, about 2027-01-29.
