# WQ-806 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "806",
  "queue_terms_sha256": "8a021cc98ff3a669c8154e7eec84249f8c25689a2e868f4513e3198c89bed20e",
  "choices": [
    {
      "id": "A",
      "label": "Adopt both",
      "meaning": "The core-inflation watch closes after two consecutive final prints under 2.5%. The Saudi-crude test's second leg is graded on liquid fuels (CP0722) instead of the whole energy index.",
      "consequence": "HANS encodes both before the 12/17 final print; PROME verifies at its files. No level moves and no trade rests on either today."
    },
    {
      "id": "B",
      "label": "The exit rule only",
      "meaning": "The core-inflation watch gets its two-print exit rule. The crude test keeps reading the whole energy index.",
      "consequence": "A gas-driven or electricity-driven energy rise can still fire the crude test, with the liquid-fuels figure recorded beside it."
    },
    {
      "id": "C",
      "label": "Leave both as written",
      "meaning": "No change to either test.",
      "consequence": "The core-inflation fire stays open with no defined close; HANS says so each time it reports."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Both are HANS's own recommendations. The November flash core print is 2.4% (Eurostat, published 12/01); the final is 12/17 and is the first print either change could affect.",
  "conditions": [
    "The two-print exit can keep a warning open one print longer than a one-print rule would.",
    "Under the liquid-fuels reading, a gas-driven energy rise no longer fires the crude test.",
    "The liquid-fuels recommendation was first made 11/26 and was not registered then."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
