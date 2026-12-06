# WQ-852 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "852",
  "queue_terms_sha256": "18ee20e079f28929b762af544940bd6f5d8beaf08b225a751128876a360df51d",
  "choices": [
    {
      "id": "A",
      "label": "Move both legs to EIA weekly",
      "meaning": "Gasoline and diesel are read on the government's weekly retail series (EIA, through FRED). The line stays $3.50. Four weeks or more becomes four weekly prints in a row under $3.50.",
      "consequence": "The count can start at the next weekly print under $3.50. No level changes. Past grades made on AAA are not re-graded."
    },
    {
      "id": "B",
      "label": "Leave the rule on AAA",
      "meaning": "The rule keeps naming AAA's daily page, which automation may never contact again.",
      "consequence": "The score stays 3 and the step-down reads cannot be measured until a source returns."
    },
    {
      "id": "C",
      "label": "Another source you name",
      "meaning": "You name a different series for the count.",
      "consequence": "CARL checks it can be read and reports back before anything is encoded."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CARL's fuel-squeeze score is 3 of 5. Its next step down needs regular gasoline under $3.50 for four weeks or more and diesel back to normal, both counted on AAA's daily page. On 12/05 AAA refused the script and then showed a bot challenge on the one allowed retry, so it is a stop for good under the blocked-sites rule.",
  "conditions": [
    "The newest weekly figure is $3.505 for the week ending 11/30, half a cent above the line, so which series governs decides when the count starts.",
    "Diesel back to normal has no number in CARL's rule under either source; this decision does not add one.",
    "The weekly series is a Monday survey; it read within about a cent of AAA on the two dates CARL compared.",
    "A lower score says the squeeze from fuel is easing. It is not a trade signal. No money is involved."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
