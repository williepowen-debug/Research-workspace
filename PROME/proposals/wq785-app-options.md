# WQ-785 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "785",
  "queue_terms_sha256": "16681640933a4779eb08f147df888c2208294da7918029afeb72d43f51fd9af5",
  "choices": [
    {
      "id": "A",
      "label": "Each sliver takes the grade below it",
      "meaning": "A result under 0.500 point wider is NOT FIRED; under 1.500 is ORANGE. Orange starts at exactly 0.500 and red at exactly 1.500.",
      "consequence": "Every possible result has a grade. The test's own named lines stay where they have always been."
    },
    {
      "id": "B",
      "label": "Each sliver takes the grade above it",
      "meaning": "A result above 0.490 is ORANGE; above 1.490 is RED.",
      "consequence": "Moves the practical start of orange and red down by one basis point each."
    },
    {
      "id": "C",
      "label": "Leave them",
      "meaning": "If the result lands in a sliver, VULCAN records the number and brings it to you.",
      "consequence": "You would decide after the result is known, in a case that is very unlikely to arise."
    }
  ],
  "recommended_choice_id": "A",
  "context": "VULCAN measures the CoreWeave loan's final yield to a tenth of a basis point. The WQ-779 option you approved was written in whole hundredths of a point, which leaves two slivers one basis point wide with no stated grade: between 0.490 and 0.500 point wider, and between 1.490 and 1.500.",
  "conditions": [
    "The chance of landing in either sliver is very small.",
    "This deal only; no trade and no card.",
    "With no answer by Thu 12/03 17:00 ET, C applies."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
