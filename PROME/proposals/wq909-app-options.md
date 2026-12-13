# WQ-909 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "909",
  "queue_terms_sha256": "25f32d54aafd7d9f52a75c9f6bc2ee3cb417cd742caf07a2bcf9326195180c8f",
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
    "TERRY can measure the real quote width in Monday's session; that replaces the assumed cost.",
    "What holds either way: order 1 fills only after a rally to about $63.30 to $64.60; order 2 is hard to fill before about 12/28.",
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
