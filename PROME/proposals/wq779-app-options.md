# WQ-779 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "779",
  "queue_terms_sha256": "03fdf977fc797483b9cdaa8a3490fbe589cbeb53354e97769ea70ed82bce47f4",
  "choices": [
    {
      "id": "A",
      "label": "Fill both gaps now",
      "meaning": "A final price up to 0.49 point wider than the launch terms reads NOT FIRED and is recorded as a small sweetening. A final price 1.01 to 1.49 points wider reads ORANGE. Red still needs 1.50 points or a pulled deal.",
      "consequence": "Every possible result has a grade before the result exists. No level in VULCAN's test changes."
    },
    {
      "id": "B",
      "label": "Leave the gaps",
      "meaning": "If the pricing lands in an unnamed stretch, VULCAN records the number and the grade comes to you afterwards.",
      "consequence": "You would choose after the result is known, as with the Volta loan in October."
    }
  ],
  "recommended_choice_id": "A",
  "context": "VULCAN's pre-stated test for CoreWeave's Meta-backed loan names three outcomes against the launch terms: at or inside means not a stress sign; 0.50 to 1.00 point wider is orange; 1.50 points wider or a pulled deal is red. It names no grade for up to 0.49 point wider, or 1.01 to 1.49 points wider. Measured on the all-in yield you chose today (778 A), against a baseline of 7.619 percent.",
  "conditions": [
    "This deal only; it moves no trade and no card.",
    "All loan terms rest on one Bloomberg story repeated by other sites.",
    "With no answer by Thu 12/03 17:00 ET, B applies."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
