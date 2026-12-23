# WQ-961 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "961",
  "queue_terms_sha256": "6cc98c0e79b3d90da750de35551d05aa12b6f4f32ba704e5bbf6ddb2094013c0",
  "choices": [
    {
      "id": "A",
      "label": "Make it orange",
      "meaning": "The alert moves from red to orange; red is kept for the acute case.",
      "consequence": "It goes in the NEXUS brief instead of a separate sent file. HENRY and RED see it at their next read. A fire with no VIX-curve inversion beside it loses its immediate push."
    },
    {
      "id": "B",
      "label": "Keep it red",
      "meaning": "No change.",
      "consequence": "HENRY and RED keep getting a separate file at once, for an alert that cannot be graded until the next session."
    }
  ],
  "recommended_choice_id": "A",
  "context": "VIOLET's alert fires when the VIX is up more than 30% over five sessions while high-yield spreads widened no more than 25bp. VIOLET proposes orange: the spread figure is published a day late, and neither of the two fires (11/05, 11/17) changed what HENRY or RED did.",
  "conditions": [
    "In both past fires a second red alert (the VIX curve inverting) had also fired, so urgency was already carried. A fire without that inversion would lose its push under A.",
    "Only two cases exist. Neither HENRY nor RED has been asked whether they want the push kept.",
    "The trigger, its data and its recipients do not change under either choice.",
    "PROME has not re-derived the two fires; the facts are VIOLET's."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
