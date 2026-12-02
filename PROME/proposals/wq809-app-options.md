# WQ-809 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "809",
  "queue_terms_sha256": "5523284627252606131e4f3a01e4a6fe8c53bb64cb8ef6c0828bec04eb782c6e",
  "choices": [
    {
      "id": "A",
      "label": "Narrow it as WALTER asks",
      "meaning": "Keep the flood-alert step. A card of its own only for a new observed or forecast record, a flash flood emergency, or a new Florida warning. Unchanged re-reads go on the small-items card.",
      "consequence": "WALTER edits its step 7j on your word. An ordinary flash flood warning outside Florida no longer gets its own card."
    },
    {
      "id": "B",
      "label": "Keep it as written",
      "meaning": "No change to the step. Review again on 2027-01-06.",
      "consequence": "Unchanged repeats keep arriving as separate cards for CORAL and AEOLUS."
    },
    {
      "id": "C",
      "label": "Drop the step",
      "meaning": "WALTER stops checking flood alerts.",
      "consequence": "A new Florida flood record or warning reaches the fleet only if a desk or a news search finds it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You approved WALTER's flood-alert check on 2026-11-23 with a review for 12/02: drop it if it sends more than it catches. WALTER's review: 25 cards from 11/23 to 12/02; real catches through 11/29, mostly unchanged repeats since.",
  "conditions": [
    "The counts are WALTER's own and were not re-counted by PROME.",
    "Under A, an ordinary flash flood warning outside Florida, like the Los Angeles ones of 12/01 that WALTER counts as a catch, becomes a line on the small-items card.",
    "Neither CORAL nor AEOLUS has read its flood cards since 11/29 (9 and 15 unread).",
    "No option changes the standing wake lines for AEOLUS or CORAL."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
