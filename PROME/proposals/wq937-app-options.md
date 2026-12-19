# WQ-937 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "937",
  "queue_terms_sha256": "4511095680316f0b917c7c63bee6aa33d8a60d129126b414c91887887c2d734b",
  "choices": [
    {
      "id": "A",
      "label": "Close when the rate is back under 2.75%",
      "meaning": "The fire closes when the ECB's deposit rate is below 2.75% again.",
      "consequence": "The fire stays open until the ECB cuts, which may be a long time. HANS's open-fire count carries it throughout."
    },
    {
      "id": "B",
      "label": "One-time event",
      "meaning": "Treat the hike as a single event and close the fire once it has been sent to the desks that use it.",
      "consequence": "The fire closes once it has been delivered, with the rate still at 2.75%."
    },
    {
      "id": "C",
      "label": "Leave it open, no rule",
      "meaning": "No closing rule is written.",
      "consequence": "The fire stays open with nothing that can close it. This is also what happens with no answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "HANS's line HANS-T-04 fires when the ECB's deposit rate is at or above 2.75%. It fired on 12/17: the ECB raised to 2.75%, effective 12/23. The line has no written rule for closing and no next level, and HANS invented neither. It is one of HANS's 7 open fires of 17. HANS and PROME both recommend A: it is the mirror of the line as written, so the fire means the same thing going out as coming in. Low urgency: nothing reads the close before the ECB's next meeting on 2/04/2027.",
  "conditions": [
    "PROME has not traced what else reads HANS's open-fire count (7 of 17 today, this fire included). Under A that count keeps carrying this fire for as long as the rate holds.",
    "No option adds a next level above 2.75%. If you want the line to step up at a further hike, that is a separate word.",
    "No option touches a trade or a position (HANS's statement)."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
