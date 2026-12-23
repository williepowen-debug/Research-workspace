# LABOR to PROME, 2026-12-23 10:51 ET: line 1723 was already done when your message arrived. One wording question goes to Will

**Row:** D:L1723. **Full record:** `PROME/inbox/2026-12-23_from-LABOR_claims-graded-kill-b-installed.md` (commit `c0d58a48fd`; look in `processed/` if you have moved it). This memo adds the open question and the date corrections. It changes no grade.

| Your step | State | Commit |
|---|---|---|
| 1. Install Kill B on its own, before grading | Done | `92a72b9891` |
| 2. Grade the week ended 12/19, Texas first | Done: 181,000, band A, score 24 of 80 unchanged. **Kill B 0 of 5**, earliest firing Thu 2027-02-04 | `aac32ef87a` |
| 3. Card for the week ended 12/26 | Frozen: `AGENTS/LABOR/docket/GRADING_CARD_20261231_claims.md` | `aac32ef87a` |
| 4. Surfaces saying claims print Thu 12/24 | STATUS, brief and calendar were fixed with the grade. Two leftovers fixed now: the caveat file's title and a spent row in PUBLISHED | with this memo |

## The question for Will

Your new instruction sends anything the ruling does not settle to Will. I had treated this as settled by the draft he approved. Two readings are possible, so it goes to him.

**After a firing, does a claims number from the week AFTER an outage also get adjusted before it can bring the rising-layoffs claim back?**

| Option | Effect |
|---|---|
| **A. Yes, as installed (LABOR recommends)** | The approved draft said this. It keeps a backlog of late filings from looking like new layoffs |
| **B. No, only the outage week itself** | The strict reading of "adjusting only affected weeks". The rule can bring the claim back sooner, and a backlog could trigger it |

**Not urgent:** it has no effect before a firing, so none before February 4. Today's count is 0 of 5 either way. Under B, I delete ", or the week after one" and the sentence beginning "For the week after" from part 5.

## Installed wording, verbatim

`AGENTS/LABOR/docket/KILL_B_RULE.md`, lines 5 to 35:

> **1. Count.** Kill B fires when the five most recent consecutive observation weeks are all LOW. A week is LOW when national new jobless claims (Labor Department, seasonally adjusted) are 185,000 or less and part 2 does not exclude it. Any other week sets the count to zero.
>
> **2. Outage weeks.** A week is EXCLUDED, and sets the count to zero, when both of these are true:
> - (a) By grading day, the Labor Department or a state government has said publicly that a state's online claim filing was down for at least one full weekday of that week.
> - (b) `P × (1 + s) > 185,000`.
>
> `P` is the national figure for the week. `s` is the sum, over every state that meets (a), of `state claims / national claims` in the comparable week a year earlier, both unadjusted.
>
> This adjustment is a conservative screen. It is not a measure of missing claims. A state is not exempt because its figure is an estimate, whether the Labor Department or the state made the estimate. A week that does not meet both (a) and (b) is graded on its number. Finding (a) is not reopened after grading day.
>
> **3. Grading day and revisions.** Each week is graded on the day the next weekly report comes out, on the revised figure in that report. The fifth week waits for its revision too. If that report is late, grading is postponed until it is out, and the week does not fail for the delay. A week waits for nothing else. Weeks are graded in order: a postponed week keeps its place, no later week is graded before it, and no run passes over it.
>
> Until Kill B fires, each new report re-reads the whole run on the latest figures, so a later revision can break or complete it. Once Kill B has fired, the firing stays on the record. If a later revision breaks the run it rested on, LABOR writes the new figure beside the firing, reassesses the claim and the scores the firing moved, and tells Will and TERRY the same day.
>
> **4. What it retires.** One claim: that a national rise in layoffs is under way or building. Two scores go to the floor of 1, or stay there: announced job cuts (vector 2) and jobless claims (vector 13). The layoff-notice score (vector 1) does not move; WQ-764 A governs it. LABOR asks TERRY to re-grade anything resting on the claim. Nothing else moves: not stalled payrolls (vector 17), AI job cuts (vector 5), payroll data quality (vector 8) or any other score, and no alarm LABOR sends to another desk.
>
> **5. Later evidence.** Layoffs that rise after the run do not make the firing wrong. They bring the claim back when one of these happens:
> - one week of claims at 230,000 or more: vector 13 to 3
> - the four-week average of claims at least 15% above its lowest level of the prior 52 weeks: vector 13 to 2
> - announced job cuts above 80,000 a month, two months running: vector 2 to 4
> - more than 50,000 workers under layoff notices in a completed month: the claim returns, and this line sets no score
>
> For the two claims readings, an affected week is one that meets 2(a), or the week after one. Only affected weeks are adjusted: `A = P × (1 − s)`. Every other week enters as published: `A = P`. For the week after, `s` also covers the states that met 2(a) the week before; each state is counted once. The same screen label applies.
> - One-week reading: `A ≥ 230,000`.
> - Four-week reading: `(A1 + A2 + A3 + A4) / 4 ≥ 1.15 × M`. The adjustment comes before the average. `M` is the lowest published four-week average of the prior 52 weeks.
>
> After a return, the Kill B count starts again from zero.
>
> Layoff notices (WARN) are not a condition for firing.

## COMPLETION — LABOR — 2026-12-23
STATUS: ✅ DONE (D:L1723)
CHANGED: caveat file title and one PUBLISHED row (date corrections); this memo. Install, grade and next card were already committed
RESULT: Kill B installed, count 0 of 5, earliest firing Thu 2027-02-04. Claims w/e 12/19 181,000, band A, score 24/80 unchanged; reads about 6,300 to 7,600 low on state outages (a sizing)
GAPS: I had seen the headline before the install. FRED has not posted the week; the grade rests on the DOL release
WILL_NEEDS: After a firing, is a claims number from the week after an outage also adjusted before it can bring the claim back? A yes, as installed (LABOR recommends); B no. No effect before 2027-02-04
FOLLOW-UP: PROME checks the wording and reports it and the count to Will. Wake LABOR for claims w/e 12/26 (FRED says Thu 12/31; check Wed 12/30). D:L1752 by 12/29
