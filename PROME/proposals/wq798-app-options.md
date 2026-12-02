# WQ-798 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "798",
  "queue_terms_sha256": "23405d33459123a8f204b6650b21749f3419fb450fe3bb607e7cc5b384c88668",
  "choices": [
    {
      "id": "A",
      "label": "Set aside the full review",
      "meaning": "TERRY marks the full day-trade review dormant in its charter and freezes the metrics record with a dated banner. It restarts the day you send a full broker-activity file. Captures you post are still booked and journaled as now.",
      "consequence": "TERRY's audits stop flagging a full review with nothing complete to review. No full review happens unless you send a full activity file."
    },
    {
      "id": "B",
      "label": "Keep it standing",
      "meaning": "Nothing changes: the charter keeps calling the review standing and not optional.",
      "consequence": "The metrics record stays as it is until a full activity file arrives, and TERRY's audits keep flagging it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked for the day-trade review on 6/27 so that mistakes become visible, and TERRY's charter calls it standing and not optional. A full review runs on full broker-activity files; there has been none since 8/03, about four months. The partial captures you posted on 10/19, 10/20, 11/05 and 11/27 were journaled, with no review metrics (TERRY's day-trade record and journal).",
  "conditions": [
    "The review was your own request; setting it aside changes a line of TERRY's charter that records your 6/27 word, which is why this is yours and not TERRY's or PROME's.",
    "Corrected 12/01 evening: PROME first said no input had come for 121 days. Partial input did come four times, the last on 11/27; what is missing is a full review. That makes option A a weaker recommendation than first stated.",
    "Under either option a full review only happens if you send a full activity file.",
    "No trade, no spend, no position touched."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
