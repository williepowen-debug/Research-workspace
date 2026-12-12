# WQ-900 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "900",
  "queue_terms_sha256": "689a655274bac7e21510131d282fd2b2a9aa727b4dc3840c42d489fff5aaa892",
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
    },
    {
      "id": "E",
      "label": "Approve, one spread, at your cap",
      "meaning": "The same order with the price limit you name in place of 1.05 dollars.",
      "consequence": "A higher cap fills sooner and pays more for the same bet. At 1.25 dollars the max loss is 125 dollars and the max gain 275 dollars."
    },
    {
      "id": "F",
      "label": "Approve A plus a second order",
      "meaning": "TERRY's 12/11 order as written, plus one more of the same spread at 1.45 dollars or less on the first up day after KRE closes under 61.99 dollars, with KRE between 60.00 and 61.99 dollars, through 12/31.",
      "consequence": "Second order alone: max loss 145 dollars, max gain 255 dollars. Both filled: max loss 250 dollars. TERRY's model puts the chance of getting into at least one order at about 75 percent, against about 49 percent for A alone."
    },
    {
      "id": "G",
      "label": "Approve the 65/61 spread instead",
      "meaning": "In place of A: one in-the-money KRE Jan-15-2027 65/61 put spread at 2.05 dollars or less on an up day.",
      "consequence": "Max loss 205 dollars, max gain 195 dollars. Pays in full if KRE is at or under 61 dollars on 1/15 and no more below that: a bet that KRE stays down, not that it falls further."
    }
  ],
  "recommended_choice_id": "F",
  "context": "The first card written under the 12/11 rulings. Regional banks fell ten sessions in a row; earlier bearish views on our record are in profit. On 12/12 you asked what other options there are, and TERRY priced them: it now recommends keeping its order and adding a second one that buys after a breakdown, because the first order more likely than not never fills. The recommendation shown is TERRY's; PROME has no view on the trade.",
  "conditions": [
    "TERRY's strongest reason against its own recommendation: the second order adds on price while the cause is still unknown; on the likeliest bad path both die together for 250 dollars, and the second order pays about 0.05 to 0.15 dollars a spread above fair value.",
    "The 49 and 75 percent figures come from a crude model on Friday's after-close screens; they are TERRY's view, not registered forecasts.",
    "No put purchase that obeys the green-day rule catches a straight fall with no up day. The lines already held gain about 75 dollars with KRE at 60 and about 1,574 dollars at 58, against Friday's marks, if the 12/02 Fidelity lines are still held.",
    "The 1.05 dollar cap is a fair price only at about 31 to 34 percent odds that KRE closes at or under 60.95 dollars on 1/15. At 40 percent the spread is worth 1.25 to 1.39 dollars; at 50 percent, 1.61 to 1.78 dollars (TERRY's table, 12/11 evening).",
    "The order needs a bigger bounce than the card first said: about KRE 63.65 dollars at tonight's option prices, unless option prices cool on the up day.",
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
