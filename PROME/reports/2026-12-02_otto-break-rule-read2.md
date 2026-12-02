# Independent read 2: OTTO break-rule DRAFT, Addendum 2 consolidated block

Artifact: `AGENTS/OTTO/research/2026-12-02_break-rule/DRAFT.md` at 7308c1a023 (read via `git show`; "D:n" = its line n). Live text compared: `AGENTS/OTTO/thesis/THESIS.md` at 7308c1a023 ("T:n"). Read-only. Earlier reader's ledger and PROME/CATO/DAEDALUS reviews were NOT read; only the disposition table (D:94-114).

Scope: D:116-119 (M1-M3), D:121-137 (consolidated block), D:139-147 (leaves), D:155-156 (encode plan). Superseded sections checked only to see whether they could be mistaken for live text.

Count: **7 ❌ · 13 ⚠️**

---

## ❌ findings

**X1. The case that anchors the clock sits outside the perimeter the block writes.** VERIFIED
- Claim: D:130 F1 test "sits inside this thesis's perimeter (auto lenders and their warehouse or ABS financing, auto-parts suppliers)"; State cell D:130 "Latest record MFS 2026-02-26 → test date 2027-08-26"; M2 D:118 "inside the case table's perimeter (auto lenders and their warehouse/ABS financing, auto-parts suppliers as with First Brands)".
- Checked: `AGENTS/OTTO/STATUS_COLD.md:30` "MFS (UK), CONFIRMED Feb 26: **mortgage-finance**"; `archive/STAGE2_FINDINGS_2026-03-16.md:82` "Failed lender MFS exposes regulatory black hole in UK mortgages"; `:81` "Pearl Bridging unit". PrimaLend's first insolvency record is `archive/sources/RP-OTT-3.1_February_2026_Developments_Output.md:12` "filed Chapter 11 on October 22, 2025".
- Observed: under the block's own perimeter, MFS (a UK mortgage/bridging lender) is not a counting case. A literal grader re-anchors on PrimaLend 2025-10-22 → fire date 2027-04-22, four months before the State cell's 2027-08-26. A second grader keeps MFS because it is one of "the four confirmed cases" (D:126). M2's "the case table's perimeter" includes MFS while its own parenthetical leaves it out, so M2 contradicts itself. F4's "a jurisdiction where a counted case occurred" (D:133) depends on the same question, since the UK is in only through MFS.
- Proposed change: state the perimeter so that it includes or excludes MFS by name (for example "non-prime consumer and specialist lenders and their warehouse/ABS financing, and auto-parts suppliers, any country"), and put the choice to Will as part of M2.

**X2. Two clock rules in one cell disagree when a case is found late or out of order.** VERIFIED (text); futures walked
- Claim: D:130 "on the day 18 months have passed since **the latest case's** first public record" vs, in the same cell, "Each new case restarts the clock **from its record date**", plus "If it fails" column "a case whose record is dated on or before the fire date voids the fire".
- Future A (two cases on either side of the fire): F1 fires 2027-08-26. Case Y, record 2027-09-05, is confirmed 09-06, which reinstates the forecast and sets the clock to 2029-03-05. On 10-01 case X turns up with a record dated 2027-08-20. Read as "restarts from its record date", the test date becomes 2029-02-20. Read as "latest case's record", it stays 2029-03-05. Two honest graders end up two weeks apart on the 2029 fire date.
- Future B (late-found case dated BEFORE the anchor): after the 2027-08-26 fire, a sixth case surfaces whose first public record is dated 2025-12-01. Its record is "on or before the fire date", so the letter says it "voids the fire". But the latest record is still MFS, so the test is still met. Literally, "restarts the clock from its record date" also gives 2027-06-01, which has already passed. One grader voids the fire. Another holds that the fire stands because the latest record did not move. A third voids it and re-fires at once. The text gives no tiebreak.
- Proposed change: one clock sentence, "the clock runs from the latest first-public-record date among counted cases", and limit the void to "a case whose record is dated after the then-latest record and on or before the fire date".

**X3. "A case counts" never says what the record must document. That makes F1, and with it the whole-thesis line, practically unfireable, and it hides an unflagged change of meaning.** VERIFIED (text) / INFERRED (practical frequency)
- Claim: D:130 "A case counts when it meets line 7's standard (charges, guilty pleas or insolvency records; an allegation does not) and sits inside this thesis's perimeter ..., **whatever its mechanism**". M2 D:118 "any mechanism". Disposition 8 D:104 "archetype recorded, not a gate".
- Checked: T:7 defines "Confirmed" for the four FRAUD cases ("publicly documented by charges, guilty pleas or insolvency records"). T:133, the live bullet, reads "18 months with no new case discovery **under any of the four archetypes**". T:119: "each surfaced case re-priors ... under the same archetype".
- Future: an ordinary US buy-here-pay-here lender files Chapter 11 in 2027-05 with no fraud allegation. It has an insolvency record, sits inside the perimeter and counts "whatever its mechanism", so the clock restarts. Non-prime auto lender insolvencies recur (the risk table's own interim step counts "lender failure", T:44), so while lenders keep failing for ordinary credit reasons F1 may never fire. A second grader reads "case" as "fraud case" (T:7 context) and does not count it. Variant: an involuntary petition whose fraud content is creditor allegations. Is that an "insolvency record" (counts) or "an allegation" (does not)?
- Also: dropping the four-archetype gate (T:133) widens what counts. That is a change of meaning, yet M2's stated alternative (D:118, "the first public allegation") covers only allegation versus confirmed. The ruler cannot see the archetype or mechanism alternative.
- Proposed change: "a record that documents fraud by the company or its insiders (charges, pleas, or an insolvency record that describes fraud)", and put the archetype-gate removal to Will as its own lettered choice or inside M2 with its alternative stated.

**X4. F3 can reach a final state in which it can neither retire nor close.** VERIFIED (text); future walked
- Claim: D:132 retirement "or Tricolor **and** First Brands funded creditors at ≥35¢ (4 → 3, which retires this claim)"; "**Closed** instead when final distributions are filed below both steps".
- Future: final distributions are filed with Tricolor ABS noteholders at 20¢ (15¢ step met), Tricolor funded creditors at 20¢ and First Brands at 8¢. Because these are final, the 35¢ step can never be met. "Below both steps" is false because Tricolor noteholders are above 15¢. F3 stays "Live" for good with no event left that can move it. One grader writes "Closed" (all finals are in). The letter says Live.
- Also undefined: "final distributions" for which classes and which case. First Brands' Chapter 7 (T:127) may finish years after Tricolor's. "Below both steps" has no 15¢ step defined for First Brands.
- Proposed change: "Closed when final distributions are filed in both cases and the 35¢ step is not met; the 15¢ step, if met, is recorded."

**X5. Repair 5 landed in the block, but the sentence it repaired stays live in the risk table.** VERIFIED
- Claim (block): D:131 F2 "FALSIFIED: the counterparty-expansion leg is retired; F1 and F3 stand."
- Live text left untouched: T:49 (risk row "DOJ/Trustee discovery surfaces no new corporate counterparty by Dec 31", Mitigation column): "**If this one also falsifies, the thesis is a fraud-magnitude call and nothing else** — say so plainly rather than reframing." The encode plan (D:156) does not list T:49, and neither does the leaves table (D:139-147).
- Observed: when OTTO-33 is graded FALSIFIED, two live instructions in one file conflict. The pattern/F1 leg either stands (block) or is gone ("nothing else", T:49). This is the same defect disposition 5 fixed, one table down.
- Proposed change: add T:49's last sentence to the encode list (replace it with a pointer to F2).

**X6. The Carvana counting rule has two live homes with different standards.** VERIFIED
- Claim (block): D:130 "a Carvana re-promotion counts only on such a record" (charges, pleas or insolvency).
- Live text left untouched: T:59 (STRENGTHEN table) "Carvana discovery production surfaces specific manipulation evidence | Sub-thesis re-promotes to primary (**case-count → 5 confirmed**)"; T:18 "Re-promotion triggers are unchanged."
- Observed: a civil discovery production, which is neither a charge nor a plea nor an insolvency record, makes Carvana "5 confirmed" under T:59. That count feeds the F1 clock under one reading and not under the other, so a grader can restart or decline to restart the 18-month clock on the same event. Not in the encode plan (D:156).
- Proposed change: edit T:59's impact cell to "re-promotes; counts for F1 only on a line-7 record", and add it to the encode list.

**X7. A fourth change of meaning to the ruled whole-thesis line is not flagged.** VERIFIED
- Claim: D:92 "The three changes of meaning (M1 to M3) are put to him as one decision".
- Ruled text: D:86 Will "A" at 01:08 ET "which includes Addendum 1". D:76: "When F1 fails, the primary thesis stops being a forecast, whatever F2 and F3 did: the ONE-LINER and STATUS say 'historical fraud record, no forward call'".
- Consolidated: D:135 "the primary thesis stops being a forecast **on new cases**, whatever F2 and F4 did. **F3 stays live**"; D:130 ONE-LINER token "historical fraud record, no forward call **on new cases**". Disposition 10 (D:106) files this as a FIX, not as an M.
- Observed: under the ruled text, a fired F1 ended every forward call. Under the block, the thesis keeps forecasting near-zero recoveries after F1 fires, and the Will-facing state token changes wording. Will would rule on M1-M3 without seeing this fourth change.
- Proposed change: flag it as M4 with its alternative ("F1 ends all forward calls, F3 included").

---

## ⚠️ findings

**W1. The MFS date basis is OTTO's resolution date, not a dated first public record.** INFERRED
D:130 "Latest record MFS 2026-02-26"; disposition 9 cites "per THESIS case table". T:128 says "CONFIRMED Feb 26 2026", and `research/2026-10-19_forecast-repair/91c301279-seed.tsv:2` shows OTTO-01 resolved CONFIRMED on 2026-02-26 (a desk grading date). OTTO's own `archive/STAGE2_FINDINGS_2026-03-16.md` records "AlixPartners appointed as Joint Administrators (Feb 25)". On M1's basis the anchor may be 2026-02-25, giving a fire date of 2027-08-25. What a stranger needs: the record and its date, not the case table's "CONFIRMED" date. (The bigger question about MFS is X1.)

**W2. The V2 rung keeps a dead pointer and duplicates F3.** VERIFIED
T:62 "(OTTO-29's 15¢ ..., **break condition (c)'s 35%**)" and "(**break condition (c)'s line**)". After the encode, condition (c) exists only in THESIS_HISTORY. T:62 is not in the encode plan. This is the same class as disposition 13 (dangling T:65/T:69 pointers). The test also lives twice: T:62 and D:132 differ in wording (D:132 adds "which retires this claim" and a Closed state). Proposed: T:62 points at F3, or F3 points at T:62, never both in full.

**W3. "line 7" is a bare line number.** VERIFIED
D:130 "meets line 7's standard". The encode bumps the header to v1.7 (D:156). Any added header line moves T:7, and the pointer would then land on the Secondary mechanism line. Name the anchor: § Conviction, "Pattern / direction".

**W4. A dismissed filing or dropped charge has no rule.** UNKNOWN
Future: a perimeter lender's insolvency filing on 2027-03-01 restarts the clock, and the filing is dismissed on 2027-10-01. Does the case un-count, and does the clock revert? D:126 "The four confirmed cases ... stay confirmed" covers only the four. Graders can disagree.

**W5. When a fire is voided after the ONE-LINER is rewritten, F4's lapse is not undone.** VERIFIED (text)
Future: F1 fires 2027-08-26, the ONE-LINER is rewritten, and F4 "Lapses when F1 fires" (D:133). The fire is voided 10-01. D:126 covers the ONE-LINER and STATUS rewrite ("Any change of state is written the same session"). It does not say whether F4 revives, or whether the CHANGELOG records a retirement or a void. Low stakes because F4 is advisory.

**W6. F3 retirement on a trustee estimate cannot be reversed.** VERIFIED (text)
D:132 counts "a court-filed distribution **or trustee estimate**". Future: a 2027 estimate of 36¢ retires F3, and the 2029 final is 8¢. Nothing restores the claim. M1's reversibility covers F1 only. State whether that is intended.

**W7. Who decides the perimeter, and its geography, is unstated.** UNKNOWN
Future: a US dealer-group fraud is first classed as a "dealer" (outside), then reclassified as a "lender" after the fire, with a record dated before the fire. The void rule would apply, but who reclassifies, and on what test? The block names no grader for fire, void or perimeter.

**W8. Month-end arithmetic is undefined.** VERIFIED (text)
D:130 "on the day 18 months have passed". A record dated 2026-08-31 gives 2028-02-31, which does not exist, so graders can pick 2028-02-29 or 2028-03-02.

**W9. F4 gains an unflagged jurisdiction limit and an undefined "adopted".** VERIFIED
T:134 bullet: "A confirmed structural change to one of the four mechanism features". D:133 adds "in a jurisdiction where a counted case occurred" and "enacted rule or adopted industry practice" (adopted by whom, and how widely?). F4 is advisory and changes no grade, so this is ⚠️ only.

**W10. The interim step sits in F1's "If it fails" column.** VERIFIED
D:130 "Interim step, unchanged: no new lender failure through 2026-12-31 → surfacing conviction −25% (risk table)". The home matches T:44. A stranger can read it as a consequence of F1 failing, though it is a separate dated trigger. "Lender failure" (T:44) is also a different object from "case".

**W11. The encode plan's STATUS V1 cell may drop the interim leg.** VERIFIED
STATUS.md:37 now reads "↓ no new case for 18 months, ~8/2027 (THESIS falsifier); no new lender failure through 12/31 (risk row, −25%)". D:156 quotes the new cell as only "↓ F1: 18 months after the latest case's record (now 2027-08-26)". It does not say whether the second leg is kept or dropped.

**W12. The header placeholder names "its follow-up".** VERIFIED
D:124 "(Will, WQ-807 and its follow-up)". Commit fe5825d539 registers WILL_QUEUE 808 for exactly this decision. Name WQ-808 at encode.

**W13. Superseded text that could still read as live.** VERIFIED
"Options for Will" (D:61-64, "A (recommended): adopt as drafted") has no SUPERSEDED banner. In Addendum 1, D:78 and D:80 come after the banner at D:74, so it is unclear whether the banner covers them. D:76 and D:80 say F2 "resolves once, at 2026-12-31", while the block says "the grade may land later" (D:131). D:3 still says "no independent read yet". Banner D:61-64 and D:78-80 explicitly.

---

## Futures walked (M1 and the rest), summary
| Future | What the text does | Can two honest graders disagree? |
|---|---|---|
| Two cases either side of the fire date (record 9/05 found first, record 8/20 found later) | Reinstates, then voids. The clock lands on 9/05 or 8/20 depending on which sentence governs | Yes (X2) |
| A late-found case dated before MFS | "voids the fire", yet the latest record is unchanged, so the test is still met | Yes (X2) |
| First record is an insolvency filing, later dismissed | Counts at filing; dismissal unaddressed | Yes (W4); and whether a non-fraud insolvency counts at all (X3) |
| Fire voided after the ONE-LINER rewrite | ONE-LINER and STATUS rewritten back (D:126); F4 lapse unaddressed | Minor (W5) |
| Case record dated the same day the clock fires (2027-08-26) | "on or before the fire date" voids it, and the clock restarts to 2029-02-26 | No: both readings reach the same end state |
| Case outside the perimeter later reclassified inside | Void applies on the record date; no named decider | Yes (W7), and MFS itself is already outside (X1) |
| Finals with Tricolor noteholders ≥15¢ and the 35¢ step unmet | F3 neither retires nor closes | Yes (X4) |

## Answers to the six questions (short)
1. Repairs landed in the block as the disposition rows say (1, 2, 3, 5, 7, 10, 11, 12, 15, 16, 17, 18 visible at D:124-137 and D:139-147). Repair 5 and repair 8 opened same-kind holes outside the block: X5 and X6 (two live homes), X1 (the perimeter excludes the anchor case), X3 (the "any mechanism" widening). M1 has a clock conflict (X2).
2. Yes. F3 has a permanent dead state (X4). F1 may be practically unfireable if any perimeter insolvency counts (X3).
3. No, not exactly one home after the plan as written: T:49 (X5), T:59 (X6) and T:62 (W2) keep second, differently worded versions.
4. M1 and M3 show their alternatives clearly. M2 hides the archetype/mechanism widening (X3). A fourth meaning change is unflagged: the whole-thesis line narrowed to "on new cases" (X7).
5. "First public record" (W1), "confirmed" (X3, W4), "perimeter" (X1, W7), "closed" (X4), "adopted industry practice" (W9) and "who decides" (W7) are all under-defined.
6. 2027-08-26 is the right arithmetic on 2026-02-26. The 2026-02-26 basis is OTTO's grading date (W1), and MFS's eligibility fails the block's own perimeter (X1). OTTO-33's window to 2026-12-31 is VERIFIED (PREDICTIONS.tsv). Frost's 8/21 and 2/26 dates are VERIFIED in the OTTO-33 note. 27.58% on the 10-D filed 2026-06-30 is VERIFIED (`archive/MAINTENANCE_2026-06-02_to_2026-08-27.md:202`). The −25% interim step is VERIFIED (T:44). The M3 homes are VERIFIED (T:45; `AGENTS/OTTO/CLAUDE.md:483`).

POINTERS tested: THESIS_HISTORY.md, CHANGELOG.md, PREDICTIONS.tsv (OTTO-33), STATUS V1/V2/V3 rows, PROME/reports/...read1.md (existence only, not read), case table T:124-130, risk table T:44-49 all resolve. Dead after encode: "break condition (c)" at T:62 (W2).

## Verdict
No, do not encode as it stands. The single most important reason: the rule that decides the whole-thesis line, F1's case-counting and clock, is mis-gradeable in three ways. The written perimeter excludes the very case (MFS, a UK mortgage lender per STATUS_COLD.md:30) that sets the 2027-08-26 date, which moves a literal fire date to 2027-04-22. "Whatever its mechanism" plus "insolvency records" lets ordinary lender failures keep F1 alive forever. And the cell's two clock sentences disagree on late or out-of-order cases. Two further live instructions (T:49 "nothing else", T:59 Carvana "5 confirmed") would survive the encode plan and contradict the block.
