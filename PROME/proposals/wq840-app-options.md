# WQ-840 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "840",
  "queue_terms_sha256": "dd4d3f35e3266b051396007cba2b9c7b365b2eb501c4992d30b3eafff4b423f1",
  "choices": [
    {
      "id": "A",
      "label": "Yes, a new WALTER label",
      "meaning": "You create a Gmail label named WALTER, file the free newsletters and alerts there, and WALTER reads only that label at each session you launch.",
      "consequence": "A two-week trial to Fri 12/18, then you keep it, trim it or drop it. WALTER opens nothing outside the label."
    },
    {
      "id": "B",
      "label": "Yes, the existing Markets labels",
      "meaning": "WALTER reads your existing Markets labels instead of a new one.",
      "consequence": "No label to set up, but WALTER then reads everything already filed under those labels."
    },
    {
      "id": "C",
      "label": "Not now",
      "meaning": "No standing read of Gmail.",
      "consequence": "WALTER keeps working from open pages and relays; a one-off Gmail pass on your word stays possible."
    }
  ],
  "recommended_choice_id": "A",
  "context": "WALTER's news cards today rested on relays because full articles are paid. Free newsletters arrive in full in your Gmail. You asked WALTER for this plan at 16:53 ET on 12/04; the standing read waits on your yes because it is your private mailbox and adds a step to WALTER's charter.",
  "conditions": [
    "Read-only: nothing is sent, labelled, marked, archived or deleted.",
    "The Gmail connection can read the whole mailbox; the label limit is WALTER's rule, not a technical lock.",
    "No email bodies go into the repository; WALTER keeps its own summary and short quotes.",
    "Nothing is paid. Your set-up is about 20 minutes, once.",
    "Google Alerts arrive as snippets only; the newsletters arrive in full."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
