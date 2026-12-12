# WQ-905 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "905",
  "queue_terms_sha256": "acaf78d295783152acd232ca8176a8eb809bc9cb23e8564d382383b55b8ba3d3",
  "choices": [
    {
      "id": "A",
      "label": "Charter rewrite first",
      "meaning": "WALTER's charter rewrite on Sun 12/13 comes first, then the Gmail trial starts.",
      "consequence": "The charter is edited once. The trial starts later and has less than a week before its ruled end on Fri 12/18."
    },
    {
      "id": "B",
      "label": "Start the trial now",
      "meaning": "WALTER starts reading the Gmail label named WALTER at its next session.",
      "consequence": "The trial as ruled still ends Fri 12/18, about one week. WALTER's charter is edited twice."
    },
    {
      "id": "C",
      "label": "Re-date the trial",
      "meaning": "You name new start and end dates for the two-week trial.",
      "consequence": "The trial keeps its full length; DOCKET lines 1490 and 1454 move to your dates."
    }
  ],
  "recommended_choice_id": "B",
  "context": "You approved WALTER's Gmail newsletter trial on 12/05 and created the label. It has not started. WALTER asked you when to start on 12/11 and the machine went down before an answer was recorded. WALTER recommends starting now and PROME agrees.",
  "conditions": [
    "Started now, the trial as ruled ends Fri 12/18, about one week, not two. If you want the full two weeks, say so with B and the end moves to Mon 12/28.",
    "Still your hands: the four newsletter subscriptions, re-aiming the Google Alerts and filing the three sign-ups. An empty label gives an empty trial.",
    "No money is involved and nothing is sent from your mailbox."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
