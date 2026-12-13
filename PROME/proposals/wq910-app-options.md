# WQ-910 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "910",
  "queue_terms_sha256": "d7845356de490053b09f31722f4b356912a6f90c8d5fb459ed23ca436ed5dd9a",
  "choices": [
    {
      "id": "A",
      "label": "That Friday counts",
      "meaning": "If the hold is off at a Friday's close, the three-week window ending that Friday is graded and can lift the score.",
      "consequence": "Same treatment as a mid-week release."
    },
    {
      "id": "B",
      "label": "The next Friday",
      "meaning": "The first window that can lift the score ends the Friday after the release.",
      "consequence": "One extra week of waiting in this one case."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your 12/12 ruling says the gold score goes back up only on a window graded at a later Friday after the hold lifts. MIDAS asks what happens when the hold lifts on a grading Friday itself.",
  "conditions": [
    "Very unlikely to matter on 12/18: gold would need to rise about 7.9% in a week, or the real yield fall more than 0.39 points.",
    "Until you rule, MIDAS reports both readings and moves no score."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
