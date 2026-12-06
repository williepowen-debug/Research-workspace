# WQ-853 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "853",
  "queue_terms_sha256": "971ee11e326838c54565544bb3bc62db4d648f3960127daea7bf902279e78f89",
  "choices": [
    {
      "id": "A",
      "label": "All four as HOMER proposes",
      "meaning": "Item 2: the provision check applies only when Fannie's late rate was at or above 0.50% in the month before the run began, so Fannie's fall opens the run. Items 1, 3 and 4 as HOMER worded them.",
      "consequence": "A kill completed by Freddie's fall, with Fannie already under the line, is not checked against Fannie's provision. This is HOMER's recommendation, on its rule of not protecting its own thesis."
    },
    {
      "id": "B",
      "label": "All four, item 2 stricter",
      "meaning": "Item 2: every kill through the agency channel is checked against Fannie's loan-loss provision, and counts half if the provision rose. Items 1, 3 and 4 as HOMER worded them.",
      "consequence": "The thesis is somewhat harder to kill. One extra lookup at each grade guards against a false all-clear from loan modifications."
    },
    {
      "id": "C",
      "label": "Not now",
      "meaning": "The letter stays as written.",
      "consequence": "Each boundary case comes to you when it happens. No kill is near today."
    }
  ],
  "recommended_choice_id": "B",
  "context": "The test that can kill HOMER's housing thesis leaves four boundary cases unwritten: how Fannie's and Freddie's months are paired, what a kill that rests on a Fannie drop means, which quarter's provision is the same quarter, and how a change computed from rounded counts is graded. HOMER proposed wordings on 12/05 and encoded none.",
  "conditions": [
    "PROME and the owner disagree on item 2: HOMER recommends A, PROME recommends B.",
    "HOMER's figure that one servicer, Arbor, may hold a quarter to a third of Fannie's late apartment loans is rough arithmetic across mismatched dates, not a verified figure.",
    "Items 1, 3 and 4 can each turn a kill into ungraded for a time.",
    "HOMER's wordings have had no independent read. No past grade changes, by HOMER's statement.",
    "No kill is near: the agencies' apartment late rate reads 0.65% against a line of under 0.50% (October)."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
