# WQ-900 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "900",
  "queue_terms_sha256": "4d296002fd061812fe23804a8ed19a841d4510bed852c0d0480afc060a8774ea",
  "choices": [
    {
      "id": "A",
      "label": "Approve, one spread",
      "meaning": "TERRY's order as written, one KRE Jan-15-2027 62/58 put spread at 1.05 dollars or less on an up day, 12/14 to 12/31.",
      "consequence": "Max loss 105 dollars, max gain 295 dollars. TERRY puts the odds it ever fills at 45 percent."
    },
    {
      "id": "B",
      "label": "Approve, two spreads",
      "meaning": "The same order, two spreads.",
      "consequence": "Max loss 210 dollars, max gain 590 dollars."
    },
    {
      "id": "C",
      "label": "Reject",
      "meaning": "No order.",
      "consequence": "The card is closed and graded on paper only."
    },
    {
      "id": "D",
      "label": "Rework",
      "meaning": "Send it back to TERRY with what to change.",
      "consequence": "TERRY re-prices at its next session."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The first card written under today's rulings. Regional banks fell ten sessions in a row; earlier bearish views on our record are in profit. TERRY recommends following through, but only at a fair price on an up day, because tonight the puts cost about double what KRE has actually been moving. The recommendation shown is TERRY's; PROME has no view on the trade.",
  "conditions": [
    "All prices are after-close screens; every leg is re-priced at the broker before an order.",
    "The fall is stocks only so far by the bank-credit desk's read; cause unknown.",
    "About 4,500 dollars already rides on regional banks with this piece, if the 12/02 Fidelity lines are still held.",
    "The standing sizing restriction is closed; approving is your exception for this card only."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
