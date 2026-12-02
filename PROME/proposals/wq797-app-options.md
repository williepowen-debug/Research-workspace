# WQ-797 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "797",
  "queue_terms_sha256": "5f5af6adfc708c22b7946463e7241de28633a9a63506be9acc08fccc727e09be",
  "choices": [
    {
      "id": "A",
      "label": "Decline",
      "meaning": "The two-pull rule does not become a numbered TERRY rule. TERRY archives the 9/14 note as history.",
      "consequence": "Nothing changes in how TERRY works; the 11-week open item closes."
    },
    {
      "id": "B",
      "label": "Shelve",
      "meaning": "The note stays where it is, undecided, and no rule is added.",
      "consequence": "Nothing changes; TERRY's audits will keep listing it as undecided."
    },
    {
      "id": "C",
      "label": "Adopt",
      "meaning": "TERRY drafts the rule text for its risk rules, with one blind read before the edit and one after, as a change to a rules file requires.",
      "consequence": "One TERRY session and two reads; TERRY's numbered construction rules grow by one."
    }
  ],
  "recommended_choice_id": "A",
  "context": "TERRY proposed this on 9/14 and it was never decided. It has two halves: never quote a figure to two significant figures from a single data pull (pull it twice, and if the digits move, report the comparison and not the decimal); and check hardest the figures that flatter your own case. TERRY wrote that its author should not also be the one to adopt it.",
  "conditions": [
    "TERRY gave no recommendation of its own; A is PROME's recommendation, and the weaker of its two on TERRY's open items.",
    "TERRY's note says HENRY already keeps the second half as a lesson; PROME has not verified that at HENRY's file.",
    "No trade, no spend, no position touched under any option."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
