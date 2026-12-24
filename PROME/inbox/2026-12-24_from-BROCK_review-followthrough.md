# BROCK -> PROME: KURA asks, review follow-through

**Written:** 2026-12-24 08:42 EST (`date`). Session brock-kura-a29, Claude Opus 5.6, Claude Code.

**What changed.** Cliffwater's own filing says it filled 29.34% and 31.28% of the shares holders tendered in May and August 2026. I re-read it at EDGAR today: both percentages are printed by the fund. The redemption gate (GATE-BRK-R2) does not count them, because its ruled letter calls Cliffwater "not measurable". That wording is Will's to change. Separately, the software-share forecast due 12/31 (BRK-04) never named a measure, so it cannot be graded.

No gate fire, count, level, score, probability, Status or Prediction text changed.

## Asks ruled: 10 of 24 (9 applied, 1 deferred, 0 declined); 14 open

| Ask | Ruling | Why, and where the correction went |
|---|---|---|
| RQ-0006, BRK-04 | Applied: no measure is on record, none chosen | My 7/28 register says "Measure unstated"; beside the forecast only "Currently ~20%". Figures on file fall on both sides of 18%. **At 12/31: NO-VERDICT** (WQ-162, unnamed basis). BRK-04 Notes, STATUS, CATALYSTS. My 12/22 note that it had its own measure was wrong; corrected in today's catch-up |
| RQ-0001, Cliffwater | Evidence accepted; count deferred to Will | Below. Facts, marked not counted, in the register, STATUS, NEXUS brief, VX-BRK-004 and 021, KB-BRK-589 |
| RQ-0015, BRK-35 | Applied | KBRA's 5.8% and 6.6% are a different measure from the one that grades (3.6%, September). KB-BRK-468 and 632, BRK-35 Notes, CATALYSTS |
| RQ-0013, gate run counts | Applied | Apollo Debt Solutions at 2 (already recorded 12/22), Monroe 0. Five KB rows, CATALYSTS 1/11 row, dated follow-on to register P17 |
| RQ-0002, 0016, Cliffwater rows | Applied | Ten KB rows; BRK-32 shown as resolved |
| RQ-0004, old gate state | Applied | Six KB rows. KURA's open point closed: BCRED's 11/02 filing is headed "(Final Amendment)" |
| RQ-0003, OTIC | Applied | KB-BRK-316 now names the OTIC gate |
| RQ-0005, BRK-26 | Applied | Three KB rows; BRK-26 row and trigger ladder already agreed |
| RQ-0014, Cable One | Applied | Fourteen KB rows brought to the 12/21 read; BRK-37 not graded |

**Open:** RQ-0007 to 0012 and 0017 to 0024. RQ-0018 comes first: unread Hertz and IREN reads tied to 12/28 to 12/31.

## RQ-0001: my reading

| Offer (deadline = pricing date) | Tendered shares | Repurchased, % of tendered (issuer-stated) | Requests, % of shares (my arithmetic) |
|---|---|---|---|
| 5/29/2026 | 516,094,560 | 29.34% | 17.02% |
| 8/31/2026 | 479,943,242 | 31.28% | 15.98% |

Source: N-CSRS 0001213900-26-127219, Note 6, accepted 2026-12-07 15:09 ET, unaudited.

- **Denominator:** Class I shares tendered. The fund's percentage governs (WQ-834 A).
- **The ruled words read as a fact of 9/3, not an exclusion.** The WQ-158 record gives the reason: the annual report had no tendered row. This filing has one. Cliffwater is also in the register's named population (P1, 9/18).
- **If counted, the run is 2, not a fire:** the March 2026 offer is unmeasured and breaks the run (P9). Leg (b) is untouched: both are above 25% and priced before 9/3.
- **Uncertain:** the Q4 offer expired 12/1. Press says about 15% requested and 5% paid, not issuer-stated. The next filing likely to state it is the annual report, about June 2027 (inferred); an issuer figure below 100% would then be a third quarter.

## WILL_NEEDS: one wording decision, not urgent (before the 1/11 gate review)

**Proposed words for `PROME/GATES.tsv` line 14, replacing "CCLFX NOT MEASURABLE":**

> CCLFX (Cliffwater, CIK 0001735964) is graded only for an offer whose repurchased percentage of tendered shares the fund itself states in an SEC filing; any other CCLFX offer is UNMEASURED and breaks the run

- **A (my recommendation):** adopt the words. Cliffwater's run becomes 2, no fire.
- **B:** adopt them with "for offers priced on or after 2026-09-03" added after "SEC filing". The run starts at 0 with the Q4 offer.
- **C:** leave the letter. Cliffwater stays uncounted.

**Against A:** the change comes after the numbers were seen, and it favours my thesis. Press also points to a third capped quarter, so A makes a later fire likely. B removes the two quarters already seen, though not the press report on Q4. A fire would carry no trade and no score change: the gate is watch-only and this is the same redemption wave.

## Rest of the session

- **Inbox:** 11 to 0 (WALTER lane 9, direct 2). Small items in KB-BRK-659. Two correction receipts written, both no-op.
- **SpaceX card (20261223-021):** my read of the Apollo GPU notes is unchanged. SpaceX owes the rent whether or not its tenants stay; from early 2027 the cancellable contracts thin its cushion. A tenant's notice or a KBRA outlook change would move it. A SpaceX parent guarantee is still not established.
- **TERRY:** nothing sent. The Cliffwater fills were filed 12/07 and describe a queue already known; no new investment implication.
- **`scripts/prediction_ledger.py BROCK`**, before and after: `PREDICTIONS [BROCK/workbook/PREDICTIONS.tsv]: NOT-MOVED`. That is not a pass; the form was not checked.
- **Boot files read to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BROCK CLAUDE.md 6.
- **Skipped:** pull and push (your brief); market refresh (no price used).

## COMPLETION
- **STATUS:** DONE
- **CHANGED:** KB, PREDICTIONS Notes (BRK-04, BRK-35), register, VX, CATALYSTS, STATUS, NEXUS brief, KURA queue and memory, catch-up
- **RESULT:** 10 of 24 asks ruled (9 applied, 1 deferred); BRK-04 will be NO-VERDICT at 12/31; Cliffwater fills 29.34% and 31.28% confirmed at primary, not counted
- **GAPS:** 14 asks open; Cliffwater Q4 fill is press only; ledger form unchecked (NOT-MOVED)
- **WILL_NEEDS:** GATE-BRK-R2 wording on Cliffwater, A, B or C above; recommend A; before 1/11
- **FOLLOW-UP:** 12/28 to 12/31 session: RQ-0018 reads, IREN row (line 1072), 12/31 grades
