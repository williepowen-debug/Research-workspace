# WQ-908 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "908",
  "queue_terms_sha256": "fb4ffe558940730c4dfcece7cdbb147da459e641a500c881a85d7cd6dc9eb8c6",
  "choices": [
    {
      "id": "A",
      "label": "Withdraw order 2",
      "meaning": "The breakdown order is no longer approved. Order 1 is untouched.",
      "consequence": "TERRY marks order 2 withdrawn on the card. The practice record still enters it on paper on its first eligible day."
    },
    {
      "id": "B",
      "label": "Keep, any eligible up day",
      "meaning": "Order 2 stays approved and may be placed on any eligible up day through 12/31.",
      "consequence": "About a 14% chance it fills in TERRY's model; planned gain $105 against $145 risked."
    },
    {
      "id": "C",
      "label": "Keep, one chance only",
      "meaning": "Order 2 may be placed only on the first up day after the first close under $61.99.",
      "consequence": "About a 1% chance it fills in TERRY's model."
    }
  ],
  "recommended_choice_id": "A",
  "context": "TERRY re-ran its model on the terms as you approved them. Order 2 fills about 14% of the time, not about 46%; a fill reaches the $2.50 exit about 20% of the time; the model's average per fill is about minus $44. No order exists.",
  "conditions": [
    "Model figures, not measurements: fixed option volatility, random-walk paths, assumed costs; no independent read of the model.",
    "If put prices cheapen by 4 volatility points the fill odds rise to about 37%, still with a negative average.",
    "X1 is closed; the approval was a per-card exception."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
