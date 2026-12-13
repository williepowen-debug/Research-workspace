# WQ-908 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "908",
  "queue_terms_sha256": "7133d5d3a59669bbec5994845f32604ce8a8e203320b89fa8851d29d4d76ba5a",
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
      "consequence": "Fill odds unknown until a real quote is read; planned gain $105 against $145 risked."
    },
    {
      "id": "C",
      "label": "Keep, one chance only",
      "meaning": "Order 2 may be placed only on the first up day after the first close under $61.99.",
      "consequence": "Fill odds unknown; lower than the any-day reading."
    }
  ],
  "recommended_choice_id": null,
  "context": "An independent reader checked TERRY's model. The arithmetic is right, but the fill odds and the negative average rest on an assumed trading cost and an assumed gap between how fast KRE moves and how its options are priced. They are not safe to decide on. No order exists.",
  "conditions": [
    "Every fill and exit level here assumes the 12/11 option prices and a $0.10 trading cost. At the plain midpoint order 2 already fits its range on 12/14, so 12/28 is not a fixed earliest day.",
    "Monday's live quote measures that day's prices only. It does not establish later trading costs or a positive expected profit.",
    "The result depends on direction, timing and how the options reprice, not only on how fast KRE moves.",
    "Planned gain at the $2.50 exit: $145 on $105 risked (order 1), $105 on $145 risked (order 2).",
    "X1 is closed; the approval was a per-card exception."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
