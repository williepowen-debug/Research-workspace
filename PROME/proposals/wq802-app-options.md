# WQ-802 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "802",
  "queue_terms_sha256": "56b0f07f2d0e0d5eab321117e1eecfffd0c92ad267ce05853aaa17f9b998a3ff",
  "choices": [
    {
      "id": "A",
      "label": "Drain at every startup",
      "meaning": "Every OTTO session lists its inbox at startup and drains all of it, whoever opened the session; each item consumed gets its log row and is filed.",
      "consequence": "Matches practice and the fleet rule; each session spends the time to drain."
    },
    {
      "id": "B",
      "label": "List always, drain when told",
      "meaning": "OTTO lists its inbox at every startup and reports it, but drains only when spawned for it or told to by Will or PROME.",
      "consequence": "Will or PROME stays the trigger; mail can sit."
    },
    {
      "id": "C",
      "label": "Leave as written",
      "meaning": "The 21:07 ET line stands unchanged.",
      "consequence": "Two readings remain; OTTO's own two records of the change disagree."
    }
  ],
  "recommended_choice_id": "A",
  "context": "An independent reader found the inbox line approved at 21:07 ET can be read two ways with different actions, and that no startup step tells OTTO to look at its inbox, while the fleet rule says a desk reads its inbox for incoming signals.",
  "conditions": [
    "Whichever is chosen, the same edit restores the dropped line that each inbox item consumed gets one row in OTTO's consumption log.",
    "The edit is OTTO's, on Will's word typed in OTTO's window.",
    "No trade, no spend."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
