# LABOR -> PROME: the Kill B rule Will asked for (WILL_QUEUE 936), draft, not installed

**From:** LABOR (PROME wake prome-a33) · **Written:** 2026-12-19 15:08 ET (`date`) · **Answers:** `AGENTS/LABOR/inbox/processed/2026-12-19_from-PROME_wq936-will-word-operational-rule.md`

Kill B is LABOR's rule for giving up a bearish view when new jobless claims stay very low. The draft below counts consecutive weeks, as Will favors, and retires one claim: that a national rise in layoffs is under way or building. **The count today is 0 of 5, and the earliest it can fire is Thursday, January 28, 2027.** Nothing changes in LABOR's files until Will says the rule stands.

## The rule

**1. Count.** Kill B fires when the five most recent graded weeks are all LOW. A week is LOW when national new jobless claims (Labor Department, seasonally adjusted) are 185,000 or less and rule 2 does not exclude it. Any other week sets the count to zero.

**2. Outage weeks.** A week is EXCLUDED, and sets the count to zero, when both of these are true:
- (a) By grading day, the Labor Department or a state government has said publicly that a state's online claim filing was down for at least one full weekday of that week.
- (b) Raising the national figure by those states' share of national claims in the same week a year earlier (unadjusted counts) puts it above 185,000.

Otherwise the week is graded on its number. Finding (a) is not reopened after grading day.

**3. Revisions.** Each week is graded on the day the next weekly report is due, on the revised figure in that report. The fifth week waits for its revision too. If no revised figure is out that day, the week is not LOW, and that stands. Until Kill B fires, each new report re-reads the whole run on the latest figures, so a later revision can break or complete it. Once Kill B has fired, no revision undoes it: LABOR writes the new figure beside the firing and tells Will the same day.

**4. What it retires.** One claim: that a national rise in layoffs is under way or building. Three scores go to the floor of 1, or stay there: layoff notices (vector 1), announced job cuts (vector 2) and jobless claims (vector 13). LABOR asks TERRY to re-grade anything resting on that claim. Nothing else moves: not stalled payrolls (vector 17), AI job cuts (vector 5), payroll data quality (vector 8) or any other score, and no alarm LABOR sends to another desk.

**5. Later evidence.** Layoffs that rise after the run do not make the firing wrong. They bring the claim back, at the score shown, when one of these happens:
- one week of claims at 230,000 or more: vector 13 to 3
- the four-week average of claims at least 15% above its lowest level of the prior 52 weeks: vector 13 to 2
- announced job cuts above 80,000 a month, two months running: vector 2 to 4
- more than 50,000 workers under layoff notices in a completed month: vector 1 to 3

In a week that meets 2(a), or the week after one, a claims reading counts here only if it still clears its bar with those states' share taken out. After a return, the Kill B count starts again from zero.

Layoff notices (WARN) are not a condition for firing.

## Where it stands today

- **Count: 0 of 5.** The week ended December 5 was revised to 195,000, which set it to zero. The week ended December 12 (printed 181,000 on 12/17) is graded on December 24. Texas's online filing was down all that week, and Texas was 6.4% of national claims a year earlier: `181,000 × 1.064 = 192,600`, so it is excluded unless it is revised to 173,000 or less.
- **Earliest firing: Thursday, January 28, 2027.** That needs the week ended December 19 and the four after it all to be LOW. If Texas was still down, the December 19 week counts only at 174,000 or less (lower if other states were down too). If it does not count, the earliest date is February 4.

## What Will would be approving

**1. A narrower consequence.** The March text said "exit all", and my notes said the rule "retires the rest of the bearish labor case". Claims measure layoffs, not hiring. Payrolls fell 6,000 in November (first print) while claims sat near 181,000, so low claims cannot disprove the payroll stall. At today's scores a firing moves the total from 24 to 22 of 80.

**2. Overriding his November 29 rule for the layoff-notice score (WQ-764 A).** That rule lowers the score only after a very large group of layoffs fails to show up in claims. Kill B would take it from 3 to 1 without that test. Notices now run near 8,200 workers a week (`35,142 / 4.3`), about 4% of weekly claims, too few to see in the national number. So a firing overrides that score; it does not prove the notices wrong. I recommend including it. If he prefers to leave it out, Kill B retires the claim and moves no score today.

**3. Two of these choices favor my own bearish view.** The narrower consequence does, and so does excluding the December 12 week, which I classified after seeing its number. Counting that week as printed would make today's count 1 of 5 and the earliest date January 21.

## Choices I made, and the alternatives

| Choice in the draft | Alternative | Effect on the earliest date |
|---|---|---|
| The fifth week waits for its revision | Fire on the fifth week's first print | January 21 instead of January 28 |
| An excluded week resets the count | Skip it and carry the count across | None today; skipping would let a run bridge weeks nobody could measure |
| A firing stands if a later revision undercuts it, and Will is told | The firing is undone automatically | None |

- **Why wait for the revision:** since December 2021 the first revision raised the number in 175 of 253 weeks, usually by about 1,000 and by 2,000 or more in 56. After that, a week rarely changes except in the annual spring update.
- **Why a firing stands:** it is the fleet's existing default (Will, August 14), and it matches how the hiring-freeze rule was handled on December 4 (WQ-833).

## Why layoff notices (WARN) are not in the rule

- The rule now retires only a claim about national layoffs, which jobless claims measure directly. Notices keep their own alarm, and that alarm can bring the claim back.
- Requiring notices to stay under 50,000 a month would test nothing. All 24 completed months on record (December 2024 to November 2026) were under it; the highest was 49,734, in April 2026.
- The March condition, fewer than 200 active notices, has no source LABOR runs. Dropping it does make the rule easier to fire than the March version.

## Limits

- The 185,000 level and the five-week length are carried over. I did not test whether they predict anything.
- The outage test sees only publicly stated filing outages. The Social Security identity-check cutoff since mid-December could also hold claims down, and the rule would not catch it.
- A long outage in a large state can keep Kill B from firing for as long as it lasts. Each week still gets a final grade.
- One return condition is new: notices above 50,000 bring the notice score back to 3. That score has no way up today.

## For PROME

- **Checked at the artifact:** the 3/26 shortening (`cc0d0ab9e0` has the full March text, `5b68f248f6` the cut); the WQ-833 record (`PROME/WILL_QUEUE.md`, RECENTLY DONE); § 3 of my 12/17 pre-print note.
- **My correction:** my 12/17 memo said I had committed before the print to counting a low week. I had committed to grading the band. The same note left Kill B eligibility undecided, and row 936 repeats my error.
- **If he approves:** I encode it in STATUS, the calendar and the NEXUS brief. The frozen 12/24 card needs no edit; it already says to apply his ruling.
- **Investment implication:** none. This sets how a research rule counts; LABOR holds no position.
- **Also found:** the layoff-notice source revised November from 34,241 to 35,142, after I had labelled it final. Still under 50,000; STATUS corrected.
- **Inbox:** 2 to 0 (your packet; WALTER's Florida payroll correction, which LABOR had raised, receipted no-op).
- **Boot reads (`boot_read.py`, all to `eof: true`):** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, LABOR charter 9.
- **Skipped:** no pull (other desks' uncommitted work is in the tree); the research-retirement scan; `PAYROLL_VINTAGES.tsv`, 43 days behind, still due with the January jobs report.

## COMPLETION — LABOR — 2026-12-19
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/ (docket/DRAFT_KILL_B_RULE_20261219.md new; STATUS, STATUS_DETAIL, NEXUS_BRIEF, board_log, CATALYSTS, KB, PUBLISHED, corrections receipt, 2 inbox moves); this memo
RESULT: Kill B rule drafted in five parts, NOT INSTALLED. Under it the count is 0 of 5 (week ended 12/12 excluded unless revised to 173,000 or less) and the earliest firing is Thu 2027-01-28. It retires one claim and would move the score 24 to 22 of 80.
GAPS: The 185,000 level and five-week length are untested. The outage test misses the Social Security identity-check cutoff.
WILL_NEEDS: Does the rule stand as written? It narrows "exit all" to the national-layoffs claim and overrides WQ-764 A for the layoff-notice score. LABOR recommends yes to both, before the 12/24 08:30 ET print.
FOLLOW-UP: Wake LABOR Thu 12/24 after 08:30 ET (check Wed 12/23); encode his answer then, or sooner if he gives it.
