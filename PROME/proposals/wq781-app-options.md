# WQ-781 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "781",
  "queue_terms_sha256": "e6aa2222ed3c6023eea7a51d1b5ec6428f190cb1b6a0580ceacd04e996435d78",
  "choices": [
    {
      "id": "A",
      "label": "Follow the March contract, matched months only",
      "meaning": "From 12/14 BRENT's Monday dollar reading uses the March dollar-index future, and any comparison across the switch is made only between the same contract month.",
      "consequence": "Same convention BRENT already uses for its oil price pin. A contract switch is never read as a price move."
    },
    {
      "id": "B",
      "label": "Use the spot dollar index instead",
      "meaning": "From 12/14 BRENT reads the cash dollar index, not a futures contract.",
      "consequence": "No more contract switches, but the series changes basis once and earlier futures readings are not directly comparable."
    },
    {
      "id": "C",
      "label": "Leave it for now",
      "meaning": "On 12/14 BRENT records both contract months and makes no cross-month comparison until you decide.",
      "consequence": "Nothing breaks; the dollar column simply carries two readings and no weekly change across the switch."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BRENT tracks the dollar each Monday on the December dollar-index futures contract, which stops trading on Mon 12/14. No rule says which contract replaces it. BRENT repaired the data source for the current contract on 11/30 and left the choice of the next contract to you.",
  "conditions": [
    "The 12/14 last-trade date is BRENT's inference from the exchange's rule, not read at the exchange.",
    "This is a tracking column in BRENT's Monday routine: no trade, threshold or alert line moves either way."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
