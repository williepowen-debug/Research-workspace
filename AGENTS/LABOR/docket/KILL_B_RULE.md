# Kill B: the installed rule

**Installed:** 2026-12-23 10:47 ET (`date`), LABOR, PROME DOCKET line 1723. **Authority:** Will, WQ-945 B with bounded edits, 2026-12-19 15:34 ET (`PROME/proposals/2026-12-19_wq945-RULED.md`). **This file is the rule's only full text.** `STATUS.md` § EXIT RULES carries the count. Installed after the 12/23 headline (181,000) had been seen and before any grade of it. Changing it needs Will's word.

<!-- RULE-START -->
**1. Count.** Kill B fires when the five most recent consecutive observation weeks are all LOW. A week is LOW when national new jobless claims (Labor Department, seasonally adjusted) are 185,000 or less and part 2 does not exclude it. Any other week sets the count to zero.

**2. Outage weeks.** A week is EXCLUDED, and sets the count to zero, when both of these are true:
- (a) By grading day, the Labor Department or a state government has said publicly that a state's online claim filing was down for at least one full weekday of that week.
- (b) `P × (1 + s) > 185,000`.

`P` is the national figure for the week. `s` is the sum, over every state that meets (a), of `state claims / national claims` in the comparable week a year earlier, both unadjusted.

This adjustment is a conservative screen. It is not a measure of missing claims. A state is not exempt because its figure is an estimate, whether the Labor Department or the state made the estimate. A week that does not meet both (a) and (b) is graded on its number. Finding (a) is not reopened after grading day.

**3. Grading day and revisions.** Each week is graded on the day the next weekly report comes out, on the revised figure in that report. The fifth week waits for its revision too. If that report is late, grading is postponed until it is out, and the week does not fail for the delay. A week waits for nothing else. Weeks are graded in order: a postponed week keeps its place, no later week is graded before it, and no run passes over it.

Until Kill B fires, each new report re-reads the whole run on the latest figures, so a later revision can break or complete it. Once Kill B has fired, the firing stays on the record. If a later revision breaks the run it rested on, LABOR writes the new figure beside the firing, reassesses the claim and the scores the firing moved, and tells Will and TERRY the same day.

**4. What it retires.** One claim: that a national rise in layoffs is under way or building. Two scores go to the floor of 1, or stay there: announced job cuts (vector 2) and jobless claims (vector 13). The layoff-notice score (vector 1) does not move; WQ-764 A governs it. LABOR asks TERRY to re-grade anything resting on the claim. Nothing else moves: not stalled payrolls (vector 17), AI job cuts (vector 5), payroll data quality (vector 8) or any other score, and no alarm LABOR sends to another desk.

**5. Later evidence.** Layoffs that rise after the run do not make the firing wrong. They bring the claim back when one of these happens:
- one week of claims at 230,000 or more: vector 13 to 3
- the four-week average of claims at least 15% above its lowest level of the prior 52 weeks: vector 13 to 2
- announced job cuts above 80,000 a month, two months running: vector 2 to 4
- more than 50,000 workers under layoff notices in a completed month: the claim returns, and this line sets no score

For the two claims readings, an affected week is one that meets 2(a), or the week after one. Only affected weeks are adjusted: `A = P × (1 − s)`. Every other week enters as published: `A = P`. For the week after, `s` also covers the states that met 2(a) the week before; each state is counted once. The same screen label applies.
- One-week reading: `A ≥ 230,000`.
- Four-week reading: `(A1 + A2 + A3 + A4) / 4 ≥ 1.15 × M`. The adjustment comes before the average. `M` is the lowest published four-week average of the prior 52 weeks.

After a return, the Kill B count starts again from zero.

Layoff notices (WARN) are not a condition for firing.
<!-- RULE-END -->

## How LABOR read two points

- **"Estimated states."** It could mean states whose figure was estimated officially, or states whose share LABOR takes from last year. Both readings give this same rule: every state that meets 2(a) stays in the screen, and every share is last year's.
- **"Affected weeks" in part 5.** The approved draft also covered the week after an outage, for backlog. Kept under "Keep the rest". It matters only after a firing.

**Unchanged and untested:** the 185,000 level and the five-week length. **Draft it replaces:** `docket/DRAFT_KILL_B_RULE_20261219.md`.
