# WQ-967 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "967",
  "queue_terms_sha256": "effa0de867b2be06f4fb40900bb5caea3b48ce1712e9b670d3c34707a8bff484",
  "choices": [
    {
      "id": "A",
      "label": "Keep that mail",
      "meaning": "For a sender that has a desk folder, WALTER labels and archives after reading and never trashes.",
      "consequence": "CREED and BRENT can read the source email in their folders. About one Trepp email a weekday and one rig count a week stay in your archive. Every other newsletter is trashed as now."
    },
    {
      "id": "B",
      "label": "Leave as is",
      "meaning": "WALTER keeps trashing newsletter mail after reading it, UKMTO excepted.",
      "consequence": "CREED's and BRENT's folders are empty by the time they look. They get the content from WALTER's cards, not from the email."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You told WALTER on 12/20 to trash newsletter mail once read. Your folder ruling today (row 965) feeds CREED's folder from Trepp's daily email and BRENT's from the weekly Baker Hughes rig count, and WALTER trashes both. WALTER recommends keeping them.",
  "conditions": [
    "Until you rule, WALTER changes nothing in its rule but leaves new Trepp and rig-count mail untrashed.",
    "Earlier Trepp emails are already in the trash, which Gmail empties after 30 days. Restoring them would be a separate word of yours.",
    "WALTER's trial ends 1/03. The folders work through your filters whether or not the trial continues."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
