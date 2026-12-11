# WQ-901 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "901",
  "queue_terms_sha256": "e659fa8da16346f0b295954922aeb7ab3f0c5466c3333ecb603c97e3b6997093",
  "choices": [
    {
      "id": "A",
      "label": "Approve as written",
      "meaning": "One CRWV Feb-19-2027 40/30 put spread at 3.25 dollars or less on an up day through 12/31, after the loan source and the earnings date are in.",
      "consequence": "Max loss 325 dollars, max gain 675 dollars. TERRY puts the odds it becomes fillable at 15 percent."
    },
    {
      "id": "B",
      "label": "Reject",
      "meaning": "No order.",
      "consequence": "The card is closed and graded on paper only."
    },
    {
      "id": "C",
      "label": "Rework",
      "meaning": "Send it back to TERRY with what to change.",
      "consequence": "TERRY re-prices at its next session."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CoreWeave fell 25 percent since 12/03 and the 11/24 card's view is in profit on paper. TERRY recommends waiting for three things: your own loan-source condition, the earnings date, and a price of 3.25 dollars or less on an up day. The recommendation shown is TERRY's; PROME has no view on the trade.",
  "conditions": [
    "New 12/11 evening (TERRY): CoreWeave has been moving at about 130 percent a year, above what its options price in, so these puts are not expensive against recent movement. At that pace TERRY's model puts the odds of finishing past break-even near 54 percent, against the card's 40 percent.",
    "The 3.25 dollar cap is a fair price at about 36 to 39 percent odds; tonight's 4.00 dollar middle at about 44 to 48 percent.",
    "After-close screens; re-priced at the broker before an order.",
    "The standing sizing restriction is closed; approving is your exception for this card only."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
