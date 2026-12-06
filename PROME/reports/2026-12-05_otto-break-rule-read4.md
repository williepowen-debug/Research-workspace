# OTTO break rule: read 4 (the one further read under WILL_QUEUE 808 A)

**Filed:** 2026-12-05 22:11 ET (`date`) by PROME (session 6b63fab7, context 47292ba5, desktop). One Sonnet reader, read-only, bounded to the three repairs of read 3 in `AGENTS/OTTO/research/2026-12-02_break-rule/DRAFT.md` at OTTO 4c90cf2acb; the reader devised its own counterexamples. PROME verified after the read that the draft is byte-identical to that commit (`git diff --stat 4c90cf2acb` empty; sha256 552b3f11...db5778 as the author stated). The ledger below is the reader's, verbatim; PROME has not re-derived its findings. reads: 4 of 4 authorized (three under the budget, the fourth by Will's named word, 2026-12-04 19:50 ET).

---

# Read 4 ledger: OTTO break rule, the three repairs of read 3 (WQ-808 A)

Read: ruling `AGENTS/OTTO/inbox/processed/2026-12-04_from-PROME_RULING-wq808-A.md`; read 3 `PROME/reports/2026-12-04_otto-break-rule-read3.md`; DRAFT.md consolidated block (D:214-242 working file), Addendum 4 (D:291-317); diff 72afcf6346..4c90cf2acb. Read-only; nothing edited. Run: Sat 2026-12-05 22:06 ET (`date`).
Integrity: `git diff --stat 4c90cf2acb -- DRAFT.md` = empty (unchanged). `sha256sum` = 552b3f110a9493ed67d951228dfd63c0e476f5b24cd0ea56424e508218db5778 = the author's value.
Arithmetic: 2026-02-25 + 18 months = 2027-08-25 (day 25 exists in August); both dates are Wednesdays (python weekday check). Correct.
One primary check: fetched the judgment (HTTP 200, one fetch): title "AMBER BRIDGING LIMITED (IN ADMINISTRATION) / ZIRCON BRIDGING LIMITED (IN ADMINISTRATION)", "Date of hearing: 25 February 2026", "given on the day of the hearing", ¶16 "Mr Appell's evidence is that MFS had been double pledging". The block's factual description matches.

## Claim table
| # | Claim | Artifact / passage | Observed | Class |
|---|---|---|---|---|
| R1a | Start date is a constant 2026-02-25 set by the ruling, test 2027-08-25 | Block, "The four recorded cases and the start date": "F1's clock starts on **2026-02-25, a constant set by Will's ruling (WILL_QUEUE 808 A, 2026-12-04)**, not derived from any record"; F1 State "Test date **2027-08-25**" | Present; matches ruling | none |
| R1b | Closes read 3 B1 (rule no longer needs a point-1 record for MFS; description now true) | same para: "the judge reports, and does not find ... not an appointed officer ... the date stands by the ruling, not by the record" | Closed; every fact matches the judgment | none |
| R2a | No record of the four recorded cases enters the clock | "The four recorded cases are not counted or dated under this rule" and "No record about any of the four recorded cases, earlier or later, moves the start date"; F1 Test "latest of the start date ... and the record date of each new case" | Present; closes B2 (PrimaLend's date no longer matters) | none |
| R2b | Restart at each new confirmed case on author's wording | F1 Test + "Counting a new case" points 1-3 | Present, unchanged wording | none |
| R3a | Counted-in-error rule present | "**A case counted in error is different:** if the record it was counted on did not meet points 1 to 3 when it was counted ..., the case is removed from the count for every use of this rule, and F1 is recomputed as if it had never been counted. The removal is written to CHANGELOG as a correction, with the old and new test dates. A removal can only move the test date earlier. If the recompute makes or leaves F1 fired, the fire date is the recomputed test date, even one already past ..." | Present; covers read 3's three examples (proposed officer, creditor filing, perimeter) | none |
| R3b | "A removal can only move the test date earlier" is true | Remaining set's maximum <= old maximum; start constant is a floor | True (re-adding is a separate event) | none |
| D1 | Diff changed nothing beyond the three repairs | see section D | no meaning change outside repairs | none |

## My own counterexamples (against the consolidated text)
**C1 (R1/R2). New case dated exactly on the start date, and two new cases on one day.** Case A record 2026-02-25, found 2027-01; case B and C both 2027-03-10, found same day. Text: A "dated on or before the clock's current start changes nothing". B and C: "latest of ..." gives 2027-03-10 once; test 2028-09-10. One answer.
**C2 (R1/R2). A new fraud charge against another Tricolor insider, 2027-03-01.** "No record about any of the four recorded cases, earlier or later, moves the start date." Answer: no move, one answer. (A related entity that is arguably a separate company goes to Will under "A classification the record does not settle goes to Will", the pre-existing sentence.) One answer.
**C3 (R1/R2). Constant vs day-18-month edge.** Start moved by a new case dated 2027-08-31: test "that month's last day where the day does not exist": 2029-02-28. One answer (2029 not a leap year).
**C4 (R3). Case X counted on 2027-05-10 record; fire passes 2027-08-25? No: X keeps clock to 2028-11-10. In 2028-12 X found counted in error.** Removal: clock reverts to 2026-02-25, test 2027-08-25, past. "makes ... F1 fired, the fire date is the recomputed test date, even one already past": fire date 2027-08-25; CHANGELOG correction with old 2028-11-10 and new 2027-08-25; ONE-LINER/STATUS rewritten. One answer. (No VOID/REINSTATED label is needed: those labels cover only fired-to-live.)
**C5 (R3). Removal reverses an earlier VOID.** Fire 2027-08-25; X dated 2027-06-01 found 2027-09-10 -> VOID, test 2028-12-01. X later found in error: recompute -> fired, test 2027-08-25, fire date 2027-08-25. One answer; the earlier VOID entry stands in the log, the correction supersedes it.
**C6 (R3). Two cases, remove the earlier-found one.** X dated 2027-05-10 (counted first), Y dated 2027-03-01 (counted second, "changes nothing"). X removed. "as if it had never been counted": Y is counted and now sets the clock: 2027-03-01 -> test 2028-09-01. One answer, provided Y counts as "counted" although it changed nothing at the time; the text's "counted" is defined by points 1-3, not by effect, so yes.
**C7 (R3). Removal after the test date of a case that kept F1 live.** Covered by C4; answer retroactive. One answer. Interim period: F1 was reported live between 2027-08-25 and the removal; the text says the fire date is retroactive, so the final record is one answer.
**C8 (R3). Case counted in error, then the same case has an EARLIER qualifying record.** X counted 2027-05-10 on a creditor filing; trustee sworn statement dated 2027-04-01 found. Removal -> fired 2027-08-25. Then "A later record about the same case that does meet points 1 to 3 counts it again from that record's date, like any late-found case". Literal "later" = later in time would exclude the 2027-04-01 record; but the general counting rule ("A new case counts when all three hold"; record date = first qualifying record) counts it with date 2027-04-01 -> test 2028-10-01, on or before fire date -> VOID. One answer by the general rule; the word "later" is loose (read as later-found). MINOR wording.
**C9 (R3). Doubt pending.** Record leaves doubt whether X met points; "Will decides". Until he decides, is X counted? Text is silent on the interim, but the fire date is retroactive (C4), so the final answer is one answer. MINOR (same silence existed pre-repair for counting doubt).
**C10 (R3). Good record later falls away vs record retracted.** Officer's sworn statement valid when made, later withdrawn: "A case counted on a record that met points 1 to 3 stays counted" (met when counted). One answer, harsh but unambiguous.
**C11 (R3). Removal and a new case counted in one session.** Recompute is on the set, so order is irrelevant. One answer.

## D. Every changed sentence in the consolidated block (diff 72afcf6346..4c90cf2acb)
| # | Change | Class |
|---|---|---|
| 1 | Point 3: deleted "and remains the clock's anchor until a later counted case replaces it" | Repair (R1/R2) |
| 2 | New paragraph "The four recorded cases and the start date" | Repair (R1/R2; its description of the evidence is accurate) |
| 3 | "A case's record date" -> "A new case's record date" | Consequential |
| 4 | "Once counted, a case stays counted" -> "A case counted on a record that met points 1 to 3 stays counted" | Repair (R3 boundary), consequential narrowing |
| 5 | New R3 sentences (counted in error, CHANGELOG, earlier only, fire date, recount, doubt) | Repair (R3) |
| 6 | F1 Test: "latest record date among counted cases (the four ... and every new one)" -> "latest of the start date ... and the record date of each new case" | Repair (R1/R2) |
| 7 | F1 Test: "a case dated on or before the latest record date" -> "a new case dated on or before the clock's current start"; VOID "the new latest record" -> "the newly counted case's record date" | Consequential (same comparison) |
| 8 | F1 State cell: "Latest record: MFS ... the administrators' evidence" -> "Start date 2026-02-25 (the ruled constant ...)" | Repair (R1) |
Outside the block, in the same diff: status line at top (pointer), E12 STATUS-cell wording (consequential; consistent with the block), R1 declared-residue correction, Addendum 4. None changes a rule. No out-of-scope rule change found.
**"Doubt goes to Will" extension:** the pre-repair text has the sentence "A classification the record does not settle goes to Will" (unchanged, still in the block's intro). The new sentence "Where the record itself leaves doubt whether points 1 to 3 were met, Will decides" applies it to removals. Who decides what existed before: unchanged (Will decides doubt on classification). It adds a decider only to the NEW removal step, which had no pre-repair text at all. It does not take any decision from OTTO that OTTO had before; OTTO still decides when there is no doubt, as before. Not a change of who decides compared with pre-repair.

## Verdict
BLOCKING: 0. Minor: 2 (C8 "later record" wording; C9 interim state while Will decides).
VERDICT: CLEAN (0 blocking)

## Outside scope, not counted
- M1's row still says "Anchor 2026-02-25 (the judgment)" and M4's P-C text still carries 2027-04-22; the author declares these as history. They sit in the encode-adjacent tables of Addendum 3; a grader could read them. Not in the encode block.
- Addendum 3's intro line "the row goes to Will as option C" still cites the superseded Options list (read 3 W-g), unchanged this round.
