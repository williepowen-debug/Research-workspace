# WQ-837 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "837",
  "queue_terms_sha256": "5bcf02641468783c306f54e666538ff29288e5bf60bb11c7aa2c06dbf418301c",
  "choices": [
    {
      "id": "A",
      "label": "Ratio, majority of owners, band 0.02",
      "meaning": "Owners' earnings are measured as a share of the index. The test is met when more than half of the owners whose ships match an index move toward it by more than 0.02.",
      "consequence": "HAWK encodes its own draft before the fourth-quarter reports."
    },
    {
      "id": "B",
      "label": "Ratio, majority of owners, a band you name",
      "meaning": "As A, with the band set by Will in chat.",
      "consequence": "HAWK encodes with that band."
    },
    {
      "id": "C",
      "label": "Ratio, any one owner",
      "meaning": "The test is met when any one matching owner moves toward the index.",
      "consequence": "The easiest version to meet: one owner can disprove the claim."
    },
    {
      "id": "D",
      "label": "Dollar gap, majority of owners",
      "meaning": "Owners' earnings are measured as a dollar gap to the index.",
      "consequence": "A dollar gap widens whenever the index rises fast, which is when the test is run; the claim becomes hard to disprove."
    }
  ],
  "recommended_choice_id": "A",
  "context": "HAWK's claim (FLOW-21) is that shipowners are not capturing the rise in headline freight rates. Its disproof test says it is wrong if owners' next reported earnings move toward the index, and leaves open how 'toward' is measured and how several owners are combined.",
  "conditions": [
    "The band of 0.02 is HAWK's judgment, not a measured error, and it was chosen with the one dissenting owner in view: Dorian moved toward the index by 0.012 last quarter, and a 0.02 band reads that as flat.",
    "HAWK says the bookings it already holds make the test plausibly met at the next reports, so the rule may count against its own claim.",
    "A fleet-day weighting was considered and is not offered: HAWK lacks the data.",
    "Last quarter's grade is not re-done under any option. No gate, position, card or score is attached."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
