# WQ-938 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "938",
  "queue_terms_sha256": "e5feb19e721f8a7798a81ebc9190e7a1f97f523e3a3eea63ca4c5ba4613b8a32",
  "choices": [
    {
      "id": "A",
      "label": "I look at the levels page",
      "meaning": "The levels page stays. PROME keeps rebuilding it after each settled close and looks at the rendered page before each publish.",
      "consequence": "No change to what happens today."
    },
    {
      "id": "C",
      "label": "I do not look at it",
      "meaning": "The levels page and its rebuilds are retired.",
      "consequence": "That page ends; the desks' level work behind it continues. Reversible on your word."
    }
  ],
  "recommended_choice_id": null,
  "context": "On 12/20 you said the Decisions app and its upkeep stay, so the app half of this row is answered and the two choices that would have retired the app are removed. What remains is whether you look at the levels page. This is a fact about what you use; PROME makes no recommendation.",
  "conditions": [
    "Until you answer, the levels page keeps being rebuilt after each settled close."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
