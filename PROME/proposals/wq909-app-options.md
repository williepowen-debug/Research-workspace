# WQ-909 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "909",
  "queue_terms_sha256": "39cd5118b3381176d2d1a3c373b01262a013e1832f13972b2cec0b64bdec993d",
  "choices": [
    {
      "id": "A",
      "label": "Keep order 1",
      "meaning": "Order 1 stays approved as ruled on 12/12.",
      "consequence": "About a 50% chance it fills; planned gain $145 against $105 risked; the model's average per fill is about minus $37."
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
  "recommended_choice_id": "B",
  "context": "In TERRY's corrected model order 1 fills only after KRE rallies to about $63.30 to $64.60, and the card's stop at $65.00 then sits $0.50 to $1.70 above the fill. A fill reaches the $2.50 exit about 6% of the time. No order exists.",
  "conditions": [
    "Model figures, not measurements, and unreviewed by an independent reader.",
    "Keeping it is a bet that KRE falls faster than a random walk; the model cannot rule that out.",
    "PROME's recommendation is B or C, not A as it stands; the card allows one recommended choice and B is marked."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
