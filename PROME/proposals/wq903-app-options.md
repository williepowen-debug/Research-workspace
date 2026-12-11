# WQ-903 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "903",
  "queue_terms_sha256": "8cd981db17b3661ea093ba3917c5c9d95773bddae4931c18396c39589db29619",
  "choices": [
    {
      "id": "A",
      "label": "Approve",
      "meaning": "TERRY adds its sentence to the practice-record design: every WAIT card also gets one paper entry bought at once at the asking price and closed on the card's own exits.",
      "consequence": "The KRE and CoreWeave cards get their paper entries at TERRY's first quote on Mon 12/14. No money moves."
    },
    {
      "id": "B",
      "label": "Decline",
      "meaning": "The practice record stays as ruled under row 896.",
      "consequence": "A WAIT card that never fills leaves no record of what waiting cost or saved."
    },
    {
      "id": "C",
      "label": "Rework",
      "meaning": "Send it back with what to change.",
      "consequence": "TERRY rewrites the sentence at its next session."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked what waiting costs or saves. Today the practice record holds only the order as written, so a WAIT card that never fills shows nothing. DAEDALUS proposed one extra paper entry per WAIT card, bought with no conditions; TERRY recommends it and PROME agrees. Paper only.",
  "conditions": [
    "Slow to say anything: about a dozen WAIT cards a year, and ten closed pairs are needed before a comparison counts.",
    "The entry price is TERRY's first observed quote, not the open, and is flagged late when so.",
    "A paper entry that buys at once will sometimes win. That is evidence about waiting as a policy, never a reason to chase or size up.",
    "Nothing is edited before your word."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
