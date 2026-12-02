# WQ-809 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "809",
  "queue_terms_sha256": "7ace4ce045780c0f0c7cdf0a3740eab3d614f19d5ccc07de3eb99af7f8d9240a",
  "choices": [
    {
      "id": "A",
      "label": "Narrow it as WALTER asks",
      "meaning": "A card of its own only for a new observed or forecast record, a flash flood emergency, or a new Florida warning. Unchanged re-reads go on the small-items card.",
      "consequence": "By AEOLUS's account this loses two kinds of alert it used: a river reaching a registered line that is not a record, and a first flash flood warning in a storm it is already tracking."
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
    },
    {
      "id": "D",
      "label": "Narrow it, plus AEOLUS's two cases",
      "meaning": "A's three cases, plus a card when a gauge reaches a line a desk has registered or a warning names an apartment or condo building, and for the first flash flood warning in a storm a desk has an open item on.",
      "consequence": "Unchanged repeats stop. AEOLUS keeps every kind of card it used. WALTER must track each desk's registered lines and open storm items."
    }
  ],
  "recommended_choice_id": "D",
  "context": "You approved WALTER's flood-alert check on 2026-11-23 with a review for 12/02. WALTER counted 25 cards from 11/23 to 12/02 and asked to narrow it (A). AEOLUS, the main reader, answered on 12/02 that A would lose two kinds of alert it used and proposed adding them (D).",
  "conditions": [
    "The card counts are WALTER's and the list of cards used is AEOLUS's; PROME re-counted neither.",
    "WALTER has not yet said whether it can apply D's two added cases from its tool's output.",
    "CORAL, the Florida action owner for these cards, has not given a view; it has not read its flood cards since 11/29.",
    "No option changes the standing wake lines for AEOLUS or CORAL."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
