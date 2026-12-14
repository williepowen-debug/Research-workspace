# WQ-911 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "911",
  "queue_terms_sha256": "b2740699e013956b24f1c8d5115c64ed6481ea386d8452cdc32acd116097a570",
  "choices": [
    {
      "id": "A",
      "label": "Count a quote once",
      "meaning": "One price quote is subtracted once, as trading cost. The uncertainty discount may use a spread only when it is a different measurement from the one already subtracted.",
      "consequence": "TERRY adds one sentence to its scoring rule; it already works this way."
    },
    {
      "id": "B",
      "label": "The same quote may count in both",
      "meaning": "A quoted spread may be subtracted as trading cost and again as measured uncertainty.",
      "consequence": "Prediction-market cards score lower; more of them read PASS."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your 12/12 ruling (row 899 A) lets the uncertainty discount carry only measured error, such as a quoted spread. TERRY's formula already subtracts the quoted spread as trading cost, so the wording could be read as subtracting one quote twice.",
  "conditions": [
    "No card is waiting on this and no position is involved.",
    "Until you rule, TERRY never counts one quote in both terms."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
