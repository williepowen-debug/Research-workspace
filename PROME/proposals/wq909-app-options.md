# WQ-909 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "909",
  "queue_terms_sha256": "cd4b10284212700493723d61fe87eedca9077921db5d40c024824b394f1380f1",
  "choices": [
    {
      "id": "A",
      "label": "Keep order 1",
      "meaning": "Order 1 stays approved as ruled on 12/12.",
      "consequence": "The approval stands. PROME suggests placing nothing until TERRY reads a live quote on Monday. Planned gain $145 against $105 risked."
    },
    {
      "id": "B",
      "label": "Withdraw order 1",
      "meaning": "Order 1 is no longer approved.",
      "consequence": "TERRY marks it withdrawn. The practice record still enters it on paper on its first eligible day."
    },
    {
      "id": "C",
      "label": "Send back for a new shape",
      "meaning": "TERRY reworks the entry or the stop and brings a new card.",
      "consequence": "Nothing is approved until you see the new card."
    }
  ],
  "recommended_choice_id": "A",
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
