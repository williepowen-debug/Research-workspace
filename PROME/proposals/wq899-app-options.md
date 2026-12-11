# WQ-899 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "899",
  "queue_terms_sha256": "7d4f446e33dee5cc8c0085ec52bb1eb225a84d236d20ddd7ff7e59365a4a9bec",
  "choices": [
    {
      "id": "A",
      "label": "Limit the discount to measured error; keep the probability estimate",
      "meaning": "The model-uncertainty discount may carry only error that has been measured, never the bare fact that a view is unproven. A probability estimate stays required for prediction-market cards.",
      "consequence": "One sentence changes in TERRY's scoring rules. An unproven view alone can no longer force a pass on these cards."
    },
    {
      "id": "B",
      "label": "As A, and skip the formula when there is no probability estimate",
      "meaning": "When there is no basis for a probability estimate, the formula is not run and the card is judged like any other idea.",
      "consequence": "A prediction-market card could be recommended with no estimate of its own to compare against the market's price."
    },
    {
      "id": "C",
      "label": "No change",
      "meaning": "The formula stays as written.",
      "consequence": "On these cards an uncertainty discount can still turn an unproven view into a pass, against your ruling of 12/11."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your 12/11 ruling says an unproven view is not by itself a stop. One formula in TERRY's rules, used only for prediction-market cards, still subtracts a model-uncertainty discount and passes when the result is zero or less. Two independent readers flagged it. TERRY changed nothing and recommends limiting the discount.",
  "conditions": [
    "It touches only prediction-market cards, and none is live.",
    "On a prediction market the price is itself a probability, which is why A keeps the estimate required."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
