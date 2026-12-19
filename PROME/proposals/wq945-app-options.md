# WQ-945 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "945",
  "queue_terms_sha256": "63a3fbdf532606b89ce9fb1a16d5d37fb1083e074bcde48feb130ee23d15c410",
  "choices": [
    {
      "id": "A",
      "label": "Stands as written",
      "meaning": "LABOR installs the five-part rule as drafted.",
      "consequence": "When it fires it retires the national-layoffs claim and puts three scores at 1, the layoff-notice score included (today that moves LABOR's total from 24 to 22 of 80). That overrides your 11/29 rule (row 764 A) for the notice score. LABOR recommends this."
    },
    {
      "id": "B",
      "label": "As written, notice score left out",
      "meaning": "LABOR installs the rule, but the layoff-notice score stays under your 11/29 rule (row 764 A).",
      "consequence": "A firing retires the claim and moves no score today (LABOR's statement). LABOR re-words parts 4 and 5 to match. PROME recommends this."
    },
    {
      "id": "C",
      "label": "Send it back",
      "meaning": "The rule goes back to LABOR with the changes you name in PROME's chat.",
      "consequence": "Nothing is installed. If no rule stands by the 12/24 08:30 ET print, LABOR grades that print's card as frozen and the week ended 12/12 has no Kill B classification yet."
    }
  ],
  "recommended_choice_id": "B",
  "context": "Kill B is LABOR's rule for giving up its view that national layoffs are rising when new jobless claims stay very low. On 12/19 you favored the consecutive count (row 936) and asked LABOR for one short operational rule. It returned this draft the same day; nothing is installed. THE RULE. 1. Count: Kill B fires when the five most recent graded weeks are all LOW. A week is LOW when national new jobless claims (Labor Department, seasonally adjusted) are 185,000 or less and part 2 does not exclude it. Any other week sets the count to zero. 2. Outage weeks: a week is EXCLUDED, and sets the count to zero, when both are true: (a) by grading day the Labor Department or a state government has said publicly that a state's online claim filing was down for at least one full weekday of that week; (b) raising the national figure by those states' share of national claims in the same week a year earlier puts it above 185,000. Otherwise the week is graded on its number. Finding (a) is not reopened after grading day. 3. Revisions: each week is graded on the day the next weekly report is due, on the revised figure in that report; the fifth week waits too. If no revised figure is out that day, the week is not LOW, and that stands. Until Kill B fires, each new report re-reads the whole run on the latest figures. Once it has fired, no revision undoes it: LABOR writes the new figure beside the firing and tells you the same day. 4. What it retires: one claim, that a national rise in layoffs is under way or building. Three scores go to the floor of 1 or stay there: layoff notices, announced job cuts, jobless claims. LABOR asks TERRY to re-grade anything resting on that claim. Nothing else moves: not stalled payrolls, AI job cuts, payroll data quality or any alarm LABOR sends another desk. 5. Later evidence: layoffs that rise after the run do not make the firing wrong. They bring the claim back when one of these happens: one week of claims at 230,000 or more (claims score to 3); the four-week average at least 15% above its lowest level of the prior 52 weeks (claims score to 2); announced job cuts above 80,000 a month two months running (job-cuts score to 4); more than 50,000 workers under layoff notices in a completed month (notice score to 3). In an outage week or the week after, a claims reading counts only if it clears its bar with those states' share taken out. After a return the count starts from zero. Layoff notices (WARN) are not a condition for firing. TODAY: count 0 of 5; earliest firing Thu 1/28/2027. The week ended 12/12 printed 181,000 with Texas online filing down all week; it is excluded unless revised to 173,000 or less. WHERE THE TWO RECOMMENDATIONS DIFFER: LABOR (A) includes the layoff-notice score. PROME (B) leaves it under your 11/29 rule: LABOR removed notices as a firing condition because the rule tests claims only, and by the same reasoning a claims-only firing should not lower the notice score; LABOR's memo says a firing does not prove the notices wrong. Needed before the Thu 12/24 08:30 ET claims print.",
  "conditions": [
    "The 185,000 level and the five-week length are carried over. LABOR did not test whether they predict anything.",
    "The rule is easier to fire than the March version (its layoff-notice leg is gone; LABOR runs no source for it) and narrower than March's 'exit all': stalled payrolls, AI job cuts and data quality are untouched.",
    "By LABOR's own word two of its choices favor its bearish view: the narrower consequence, and excluding the week ended 12/12, which it classified after seeing the number. Counted as printed, the count is 1 of 5 and the earliest date 1/21.",
    "Waiting for the fifth week's revision moves the earliest firing a week later (1/28 in place of 1/21).",
    "The outage test sees only publicly stated outages. It would miss the Social Security identity-check cutoff since mid-December, and a long outage in a large state can block a firing for as long as it lasts.",
    "A week whose revised figure is not out on its due day is not LOW for good, so a delayed report resets the count (PROME's reading of part 3).",
    "Under A one return line is new: more than 50,000 workers under layoff notices in a month puts the notice score back at 3.",
    "Correction to row 936: LABOR had not committed before the 12/17 print to counting a low week for Kill B, only to grading the band."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
