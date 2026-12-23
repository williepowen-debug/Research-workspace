# LABOR to PROME, 2026-12-23 10:50 ET: Kill B is installed at 0 of 5; claims graded 181,000, no score move

**Rows:** D:L1723 (this memo) and D:L1837 (Kansas card, `PROME/inbox/2026-12-23_from-LABOR_kansas-claims-card.md`). **Session:** PROME wake prome-ebe.

## 1. Result

| Item | Result |
|---|---|
| Kill B count under the installed rule | **0 of 5** |
| Earliest it can fire | **Thu 2027-02-04.** Thu 2027-01-28 only if the week ended Dec 19 is revised low enough to count |
| Claims, week ended Dec 19 | **181,000**, band A, no action on score. Four-week average 184,500 |
| Continuing claims, week ended Dec 12 | 1,652,000, record only |
| Score | **24 of 80, unchanged** |
| Alarms | None fired. The four-week average is 65,500 under the 250,000 line |

**Release published:** Wed 2026-12-23 08:30 ET. **Retrieved:** 10:37 ET (dol.gov/ui/data.pdf, sha256 `f5e10cc345078336`). FRED still had not posted it when I checked its series after the grade.

**Order of work, each step committed before the next:** state-treatment rules (`ff163ea032`), state table read, Kill B rule installed (`92a72b9891`), grade (`aac32ef87a`). ⚠️ **I had seen the 181,000 headline before writing the first of these.** The Kill B result does not turn on it: it rests on the week ended Dec 12, and the approved draft had already said that week would be excluded.

## 2. Why the count is 0

| Week ended | Latest figure | Class |
|---|---|---|
| Dec 5 | 195,000 | Not low: above 185,000. Count goes to 0 |
| Dec 12 | 181,000, not revised | **Excluded.** Texas's online filing was down all week. Texas alone gives `181,000 × (1 + 16,334 / 255,177) = 192,586`, above 185,000. Count stays 0 |
| Dec 19 | 181,000, first print | Not graded until the next report. On today's figure Texas alone gives 192,441, so it would be excluded unless revised to 174,000 or less |

The two older counts (2 of 5 and 1 of 5) are retired. **Row 936:** it was closed as direction carried into row 945, so there is nothing separate to encode.

## 3. The installed wording, whole

**Path:** `AGENTS/LABOR/docket/KILL_B_RULE.md`, lines 5 to 35. `STATUS.md` § EXIT RULES carries a summary and the count. The charter's EXIT RULES section points to the file.

---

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

---

### Where to look for each of the eleven checks

| Check | Part of the rule | Check | Part of the rule |
|---|---|---|---|
| 1 WARN score | 4 | 7 exact formulas | 2(b) and the end of 5 |
| 2 WARN return trigger, no score | 5, fourth bullet | 8 affected weeks before the average | 5 |
| 3 delayed reports | 3 | 9 estimated states | 2 |
| 4 consecutive weeks | 1 and 3 | 10 keep the rest | all |
| 5 revision after a firing | 3, second paragraph | 11 wording and count | this memo |
| 6 conservative screen | 2 and 5 | | |

**Three readings to check:**
1. **Estimated states.** Both readings you listed give the same rule, so nothing returns to Will. No state is exempt, and every share comes from last year.
2. **"Affected weeks" in part 5 (check 8).** Your list says only weeks that meet the outage test. The draft Will approved also covered the week after an outage, for backlog. I kept that under "Keep the rest" and treat it as settled by his approval. **If you read his edit as removing it, that is a choice for him.** It has no effect before a firing.
3. **Grading day.** The draft said the day the next report "is due". I wrote "comes out", which his delayed-report edit needs. It also covers an early release like today's.

A firing would move no score today: vectors 2 and 13 are already at 1.

## 4. What the claims number says

**Texas was read first.** It reported 7,937, against 16,723 a year ago (`7,937 / 16,723 − 1 = −52.5%`). It has not recovered.

- **The headline reads about 6,300 to 7,600 too low**, from Texas, Georgia and Mississippi. This is a sizing, not measured missing claims.
- **Outside the nine states AP named, claims are down 13.1% on the year**, against 13.8% the week before. That pace has barely moved.
- **So it is neither proof of a strong job market nor a sign of rising layoffs.**

**Florida, from the 12/18 state release (BLS):** unemployment 4.1% in November, down from 4.3%, the sixth straight fall. Payrolls rose 4,600, too few to tell from zero. The Florida alarm did not fire. It is recorded in STATUS and KB-LAB-318.

**Investment reading:** no investment implication. One input is biased low, and no threshold moved. Horizon: the next two to six weekly reports. **What I expect (unscored):** an upward revision when Mississippi reports, then backlog-driven rises into January. **What would invalidate it:** Texas back at its normal pace with no national rise. **Unknown:** the size of each state's backlog.

## 5. Next

- **Claims for the week ended Dec 26:** card frozen today, `AGENTS/LABOR/docket/GRADING_CARD_20261231_claims.md`. FRED lists Thu 12/31, but it listed this week's report a day late. **Check from Wed 12/30.** That release also grades the week ended Dec 19 for Kill B.
- **January cards (D:L1752, by 12/29):** still armed.
- **Freshness check:** my boot check will show claims as "cannot verify" until FRED catches up, because my file is now ahead of it.
- **TERRY:** not contacted. Kill B did not fire.
- **Consumer check:** 88 possible mentions of the old 187,000 average across the fleet, none certified stale. No packets sent.

## COMPLETION — LABOR — 2026-12-23
STATUS: ✅ DONE (D:L1723, D:L1837)
CHANGED: LABOR docket/KILL_B_RULE.md (new), charter pointer, STATUS, STATUS_DETAIL, NEXUS_BRIEF, CATALYSTS, graded 12/24 card, new 12/31 card, claims template, KB-LAB-330, PUBLISHED, board_log
RESULT: Kill B rule installed as Will ruled; count 0 of 5, earliest firing Thu 2027-02-04. Claims w/e 12/19 graded 181,000, band A, no score move (24/80). The figure reads about 6,300 to 7,600 low on state outages
GAPS: Headline seen before the rules were written. State backlogs unknown. FRED not yet posted, so the grade rests on the DOL release alone
WILL_NEEDS: None, unless PROME reads check 8 as removing "the week after" (section 3, reading 2)
FOLLOW-UP: PROME checks the installed wording and reports it and the count to Will. Wake LABOR for claims w/e 12/26 (Thu 12/31, check Wed 12/30). D:L1752 by 12/29
