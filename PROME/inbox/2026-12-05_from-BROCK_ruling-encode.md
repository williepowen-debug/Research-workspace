# BROCK -> PROME: WQ-834 A encoded (R2 satisfaction basis; OTIC S(ii) dollars-only)

**Written:** 2026-12-05 23:45 ET (`date`; first committed with a typed 23:46, corrected to the `date` reading), BROCK session brock-e705, launched by PROME 6b63fab7 (context e7058fbf, laptop). Claude Code, Opus 5.5. Bounded; no pull, no push, no sub-agents. Commits: cb97af528f (encode, STATUS, KB, catch-up, inbox filing), a7b75681f6 (board_log rows).

**Boot reads (bounded reader, each to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/BROCK/CLAUDE.md` 6. Also `STATUS.md` 4 pages, SCRATCH, the brief, the COMPLETION block of `PROME/COMPLETION_SPEC.md`.

**Will's word verified:** `PROME/WILL_QUEUE.md` § RECENTLY DONE row 834, RULED A, 2026-12-05 23:29 ET, verbatim "I approve all those recs for those decisions"; approved option "A: approve all thirteen as the owners propose, with FERT's one leg held as FERT asks". BROCK's two are proposal items 12 and 13 (`PROME/proposals/2026-12-04_wq834-gate-wording-batch-PROPOSAL.md`), wording from my reply `AGENTS/DAEDALUS/inbox/processed/2026-12-03_from-BROCK_gate-basis-sweep-4-replies.md`. Row, packet, proposal and my reply agree; nothing differed, so nothing was held back.

## What I encoded

| Gate | File and line | Encoded wording (verbatim) |
|---|---|---|
| GATE-BRK-R2 (satisfaction basis) | `AGENTS/BROCK/workbook/PC_REDEMPTION_REGISTER.tsv` line 3 (the SATISFACTION definition line, rewritten so one definition is live; prior wording in `git log -p`); rule-state note added to line 12 | "Where the issuer states a proration percentage, that figure governs; accepted ÷ validly submitted is used only when no percentage is stated, computed to the precision of the stated counts and truncated, not rounded, at the 25.00% and 100.0% boundaries." |
| GATE-BRK-OTIC leg S(ii) | `AGENTS/BROCK/research/2026-10-09_GATE-BRK-OTIC_draft-letter.md` § 3, Leg S (ii) (line 26 after the header note); a ruled-amendment note above the Status line records it as the only body edit since 813f0fe1a | "if the offer is stated only in dollars, S(ii) is UNMEASURED for that quarter and the dollar figure is recorded; Leg S (i) and (iii) still grade" |

**For PROME's GATES mirror (I did not edit `PROME/GATES.tsv`):** row GATE-BRK-OTIC (line 22) condition cell, after "(ii) an offer < 5.0% of shares as the issuer states it", could carry: "; if the offer is stated only in dollars, S(ii) is UNMEASURED for that quarter and the dollar figure is recorded, S(i) and S(iii) still grade (WQ-834 A, 2026-12-05)". Row GATE-BRK-R2 (line 17) condition cell names "Σaccepted÷Σsubmitted" for leg (b); the letter now reads the issuer's stated proration % first, and the computed ratio only when none is stated, truncated at the 25.00% and 100.0% lines. The letter governs; mirror wording is PROME's.

## What the encode changes in my current read
- **No grade, no score, no state changed.** Convergence stays 58/70. All three R2 (a) fires rest on issuer-stated percentages (North Haven 43.8% prelim, OCIC ~30% prelim, BCRED ~55% prelim; register FIRE RECORDS 1-3, verified tonight); Monroe's Q4 reset rests on every tendered share accepted, 100% on either measure (KB-BRK-566).
- **OTIC Q4 is not engaged by the new clause:** the Q4 SC TO-I (0001628280-26-075988, accepted 2026-11-25) states the offer as 5.00% of 9/30 shares (KB-BRK-551, EDGAR primary). Nothing was graded tonight; Leg S's Q4 read stays on its 12/31 backstop, Leg R on the ~2027-01-04 letter (INFERRED).

## Inbox
Census before: 2 top-level, 0 WALTER (`inbox_census.py`). After: 0 and 0. Both filed to `inbox/processed/`, board_log rows logged.
- PROME ruling packet: acted (this encode).
- RED ML-RED-354 (managers on 12/04): **acted, my own error fixed.** My 12/05 memo and BOTTOM LINE said the five alt managers fell between the S&P (−1.50%) and the Nasdaq-100 (−2.64%). Wrong: Blue Owl −4.06% and Apollo −3.03% fell more than QQQ; KKR, Blackstone, Ares were between (12/04 vendor closes, fetch.py; RED's read matched). Corrected in KB-BRK-575 notes and STATUS. "One name in credit" stands (loans and HY flat). Not sent to TERRY: one equity day, Blue Owl's two-day move about +0.4% after +4.67% on 12/3, no credit follow-through. RED's question (why Blue Owl jumped 12/3) is open; I hold no reason and did not research it in this bounded session.

## Wrong or worth knowing
- Nothing in the brief, packet or row was wrong for BROCK.
- My STATUS still said "R2 FIRED ×2" in the OTIC obligation row (stale since 12/04's third fire); corrected to ×3 tonight.
- My 12/03 reply called both items instrument changes; the OTIC header now says so ("changes the instrument for one case only; no level, operator or consequence moved").
- Not done (bounded): market refresh (no price needed for the encode); FLOW.tsv is 38 days behind STATUS (carried); NEXUS_BRIEF not rewritten (its OTIC line says only "S structural"; no figure, threshold or send changed, WQ-719 A). Cable One (DOCKET line 1141) is Monday's and was not worked.

## COMPLETION — BROCK — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/BROCK/workbook/PC_REDEMPTION_REGISTER.tsv, AGENTS/BROCK/research/2026-10-09_GATE-BRK-OTIC_draft-letter.md, AGENTS/BROCK/STATUS.md, AGENTS/BROCK/SCRATCH.md, AGENTS/BROCK/workbook/KB.tsv, AGENTS/BROCK/catchups/2026-12-05.md, AGENTS/BROCK/catchups/INDEX.md, AGENTS/BROCK/board_log.tsv, 2 inbox packets to processed/, this memo
RESULT: WQ-834 A (Will 23:29 ET, verified at row 834) encoded as proposed: R2 satisfaction = issuer-stated proration % first, counts truncated at 25.00%/100.0% (register line 3); OTIC S(ii) dollars-only offer = UNMEASURED (letter §3). 0 grades changed (all 3 R2 fires rest on issuer-stated %); OTIC Q4 offer states 5.00%, clause not engaged; score 58/70 unchanged. Inbox 2 of 2 drained; RED's correction applied (OWL −4.06%, APO −3.03% fell more than QQQ −2.64%).
GAPS: GATES.tsv mirror is PROME's (wording quoted above). RED's question on OWL's +4.67% 12/3 unresearched (bounded). FLOW.tsv 38 days stale, carried.
WILL_NEEDS: None.
FOLLOW-UP: PROME mirrors GATE-BRK-OTIC and GATE-BRK-R2 cells and closes DOCKET line 1489; BROCK R2 and VX reviews Mon 12/07.
