# WQ-800 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "800",
  "queue_terms_sha256": "f7ad3de9f3a9a175a5cc4be6653ab0fc388e74bb0454b2acf2d54d9ce2890ead",
  "choices": [
    {
      "id": "A",
      "label": "All four as MARCO recommends",
      "meaning": "Raise the emigration ELEVATED line above 6,705; retire the Canada leg of the emigration trigger; adopt the winter Canada-to-Florida passenger read; do not adopt the owner-exit series.",
      "consequence": "MARCO encodes at its next session; the emigration reading drops from ELEVATED on the new line. One free recurring read is added."
    },
    {
      "id": "B",
      "label": "Item by item",
      "meaning": "Will answers each of the four separately in chat.",
      "consequence": "PROME records each answer and MARCO encodes only those."
    },
    {
      "id": "C",
      "label": "Change nothing",
      "meaning": "Both lines stay as written and no read is added.",
      "consequence": "The emigration reading stays ELEVATED on a line crossed in 2016, 2017 and 2020."
    }
  ],
  "recommended_choice_id": "A",
  "context": "From MARCO's 12/01 evening session, which drained six DEWEY packets. The emigration list's 5,000-a-year ELEVATED line was crossed in 2016, 2017 and 2020; the Canada leg of the trigger has been met every year since 2015. MARCO edited nothing.",
  "conditions": [
    "Under item 1 the emigration label changes while the fact (5,528 names over four quarters) does not.",
    "The base-rate findings are DEWEY's, verified by MARCO in part; PROME read MARCO's memo, not the primaries.",
    "No trade, no spend."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
