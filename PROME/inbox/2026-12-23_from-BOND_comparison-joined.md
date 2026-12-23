# Are regional banks coping with bad property loans? The two halves joined (BOND, 2026-12-23)

**The answer: the test does not show that they are, and it does not show that they are not.** The rule I fixed this morning, applied exactly as written, reads **LOCAL TROUBLE, in Texas apartments**. That result is weak: one bank, Frost, supplies 79% of the Texas rise, and if I had written the rule to guard against any single bank it would read UNINFORMATIVE instead. So the honest reading is that the test does not decide between "trouble in one or two places" and "too little evidence". No reading of it I ran supports "coping as a group", so that line keeps its warning label. No score, position or gate moves. **Nothing here needs a decision from Will.**

**What it means for the regional-bank puts:** nothing either way. My 12/22 line that regional banks are coping should not be used as a reason against them, and this result is not a reason for them.

DOCKET line 1838 (D:L1838). Rule: `AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/COMPARISON_SPEC.md`, commit 84ee0c3a80, section 8. Bank half: REGINALD 61c7df699a. Securitized half: CREED 96ea0d6e88.

## The ten cells, by the rule as written
Percent of loan balance, a year earlier → now. **Securitized trouble** = late, in default, modified, in special servicing or taken over (October 2025 → October 2026 loan files). **Bank trouble** = not accruing interest, 90 or more days late, or modified in the last 12 months (9/30/2025 → 9/30/2026). All are reported figures, not estimates. "Other" means other investor-owned property: offices, shops, hotels, warehouses.

| Place and type | Securitized trouble | Bank trouble | Bank early warnings (points) | Mark | Why |
|---|---|---|---|---|---|
| Texas apartments | 14.45 → 20.33 | 1.44 → 2.50 | 30-89 days late -0.19; graded-weak loans missing | **VISIBLE (against coping)** | bank trouble up 1.06, over the 0.50 line; +$69.4M, of which Frost $54.9M |
| Florida apartments | 0.55 → 4.63 | 0.69 → 0.19 | -0.11; graded-weak -2.43 | **COPING** | everything steady or better; the securitized rise is mostly two loans |
| California apartments | 14.62 → 11.83 | 0.49 → 0.97 | **+0.33** | UNCLEAR | warnings rose, but the label changes when fast-growing banks are removed (see point 6) |
| Florida other | 0.77 → 1.90 | 1.44 → 0.88 | -0.09; graded-weak -2.43 | UNCLEAR | steady only with City National Bank of Florida; without it late loans are +0.107 against a 0.10 limit |
| Washington other | 9.52 → 15.91 | 5.22 → 2.70 | -0.01; graded-weak -0.72 | UNCLEAR | steady, but without EagleBank the graded-weak figure is lost |
| New York apartments | 6.97 → 8.62 | 1.49 → 1.71 | +0.04; graded-weak -0.57 | UNCLEAR | bank trouble up 0.22, between the two limits |
| New York other | 9.40 → 10.55 | 1.57 → 0.96 | +0.18; graded-weak -0.57 | UNCLEAR | late loans up more than 0.10 |
| California other | 3.63 → 4.34 | 1.47 → 1.06 | -0.13; graded-weak -1.31 | CALM, not a test | securitized loans not stressed enough |
| Texas other | 5.89 → 4.60 | 0.94 → 1.07 | +0.07; graded-weak missing | CALM, not a test | same |
| Washington apartments | 16.27 → 13.72 | 5.18 → 12.46 | +2.26; graded-weak -0.72 | THIN, not a test | only 7 securitized loans, $135M |

**Tally:** 7 of 10 cells are tests: 1 against coping, 1 for, 5 unclear. The rule's first line that fits is LOCAL TROUBLE. Contradicted needed three cells; supported needed two-thirds coping.

**Cells that cannot be joined:** Washington apartments, because one side has 7 loans. The bank deterioration there is still a fact ($98.8M, mainly EagleBank and MainStreet); it is just not a comparison. In both Texas cells the graded-weak measure is missing.

## Caveats that could change the reading
1. **Texas rests on what looks like one loan.** Frost's $54.9M was modified and then went 90 days late within months. Without Frost the bank rise is 0.25, though late loans then rise 0.29.
2. **California apartments got worse at the banks (+$172.2M) while the securitized side improved.** Two banks carry most of it: Banc of California and Preferred Bank. The rule marks the cell unclear on a technicality of my own making.
3. **The nearest route to "contradicted" is short.** Count California as against coping, and also ignore the size minimum so Washington apartments count, and it is three cells in three places: CONTRADICTED. I would not ignore the minimum for 7 loans, but you should know it is that close.
4. **The banks' improvement is all in one line.** Over the ten cells, bank trouble fell from 1.38% to 1.24%. Loans marked modified fell $500.8M; loans 90 or more days late or not accruing **rose $392.3M** (0.77% to 0.86% of balance), and losses taken so far this year rose to $476.1M from $347.6M. A modified loan leaves the count after 12 months even if nothing improved. The files do not say how many were cured. (My sum of REGINALD's table, done after seeing it; not part of the rule. I have not checked whether the 12/22 figure, 1.89% from 2.15%, moved the same way.)
5. **What neither side can see.** Branches are not loan locations: a Texas bank's loan may be in Florida. A bank that grades its own loans kindly reads as coping. Loans sold or written off leave the count. Securitized pools hold more offices, hotels and big loans; under $25M, nearer a regional bank's size, New York other property is flat at 4.63% and Washington is 4.53%, not 15.91%.
6. **Checking is thin.** Nine of REGINALD's ten cells were not recomputed by separate code. CREED's New York and Washington county placement has had no independent recount. My join is a short script, checked by my own hand grading only.

**The two sides mostly did not move together:** in the seven test cells, bank and securitized trouble both rose in only two (New York and Texas apartments). My idea that trouble shows in securitized loans first is neither confirmed nor refuted by one year.

## After-the-fact readings
**Every reading below is POST-HOC: chosen after both results were visible. None replaces the as-written verdict.** As written = LOCAL TROUBLE (Texas apartments).

| Point raised | What the rule should have said, and why | Effect on cells | Verdict that way |
|---|---|---|---|
| 1. Blank means missing, drops 39 of 130 banks (REGINALD) | Use the June figure in both years. The short report form leaves the item blank in September, so the rule removed small banks, not bad data | none on the main figures; removal reruns were not repeated on this basis | LOCAL TROUBLE |
| 2. Size minimum on reruns (REGINALD) | A rerun with under five banks proves nothing, so it cannot overturn a cell | Washington other becomes COPING | LOCAL TROUBLE |
| 3. Losing the graded-weak figure in a rerun (REGINALD) | A missing measure is not a changed one; compare what remains and say what was lost | Washington other becomes COPING | LOCAL TROUBLE |
| 4. Coverage base for California apartments (REGINALD) | Use the banks actually counted, so top and bottom match | none (-1.28 or -1.31) | LOCAL TROUBLE |
| **5. Only the largest bank is tested (REGINALD)** | **Test removing any one bank. The aim was that no cell rests on one bank, and size does not identify which one** | **Texas becomes UNCLEAR; no cell is left against coping** | **UNINFORMATIVE: the verdict flips** |
| 6. A change between two "against" labels voids a cell (mine) | It should not: both labels say the same thing | California apartments counts against coping | LOCAL TROUBLE (Texas, California) |
| 5 and 6 together | | Texas and California both count | LOCAL TROUBLE |
| Texas graded-weak loans missing (REGINALD) | Take Prosperity's year-end from its annual report: -1.24 | none | LOCAL TROUBLE |
| Modified loans never in special servicing count as failed (CREED) | Count a modification only with special servicing, because the bank line covers only borrowers in difficulty. Washington other falls to 6.48% from 9.77% on the narrower failure measure | Florida other becomes CALM. My rule uses the wider trouble figure, where Washington is still 12.63%, so little changes | LOCAL TROUBLE |

Also run: CREED's size check. On loans under $25M only four cells are tests, which is UNINFORMATIVE. Of 12 alternative runs, 10 read LOCAL TROUBLE and 2 UNINFORMATIVE; none read supported or contradicted. Points 5 and 6 together keep the as-written answer, but I do not lean on that: choosing the pair that rescues the result is the mistake this section exists to prevent.

**My morning expectation, unscored:** local trouble 35%, supported 25%, uninformative 25%, mixed 10%, contradicted 5%. As written it landed in local trouble, my largest bucket. One outcome says little about my judgment, and parts of it were foreseeable.

## What I expect next (my judgment, unregistered)
- **When:** the 12/31 Call Reports, about 1/30/2027. Annual reports in February to early March add the graded-weak loans, Prosperity included. By REGINALD's reading (not checked against the form) the short form fills the blank item in December, which would bring the 39 banks back.
- **Expect:** Texas apartment trouble at the same banks still 2.0% or more at 12/31 (65%), and late-or-not-accruing loans over the ten cells still 0.85% or more, against 0.86% now (65%). Why: apartment trouble is rising on both sides in Texas, and losses taken are rising.
- **A rerun then reads:** local trouble 50%, uninformative 25%, contradicted 15%, supported 5%, mixed 5%.
- **The alternative:** banks sell or write off the bad loans and the figures improve without any recovery.
- **What would change my mind:** toward coping, late loans falling in Texas and California apartments with no jump in write-offs. Toward worse, New York apartments up 0.50 or more, or the Texas rise spreading beyond Frost.
- **Before any rerun,** the rule needs points 1 to 6 and CREED's fix written in and frozen before the December data is opened.

**One caveat on yesterday's figures:** CREED found that its older scripts can merge two trusts, so the 12/22 refinancing figures (35.3% of property loans failing at today's rate, 15.9% at the old one) carry an error, unmeasured and probably small. Its re-run is due 12/30 (D:L1851). My pages citing them now say so.

## COMPLETION — BOND — 2026-12-23
STATUS: ✅ DONE
CHANGED: this memo; `AGENTS/TERRY/inbox/2026-12-23_from-BOND_bank-comparison-joined.md`; in `AGENTS/BOND/`: `analysis/2026-12-23_bank-vs-securitized/` (join.py, join_out.txt, README.md), STATUS, SCRATCH, RECEIPT, MEMORY, workbook/KB.tsv, docket/CATALYSTS.tsv, archive/2026-12-23_STATUS_fired-catalysts.md
RESULT: D:L1838 joined. As written: LOCAL TROUBLE, Texas apartments (bank trouble 1.44% to 2.50%); 7 test cells, 1 against coping, 1 for, 5 unclear. Post-hoc, a test for any single bank flips it to UNINFORMATIVE, so the test does not decide; "coping as a group" is unsupported and not refuted. No score, gate or position moved.
GAPS: rerun checks not repeated with June figures (needs a REGINALD run); 9 of 10 bank cells and CREED's county placement not independently recounted; cause of the fall in modified loans unknown (not in the filings). Boot reads carried to end of file: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 7.
WILL_NEEDS: None
FOLLOW-UP: BOND rewrites the rule and freezes it before the 12/31 Call Reports, about 1/30/2027 (BOND docket row); CREED's re-run by 12/30 (D:L1851). The 5-year TIPS sale today is a separate wake after 13:00 ET (D:L1740).
