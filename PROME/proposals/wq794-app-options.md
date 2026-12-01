# WQ-794 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "794",
  "queue_terms_sha256": "e4df2123c249abb7e954c8af7cd8bf91e64381d9a420bd9dbd71cb3f78addda5",
  "choices": [
    {
      "id": "A",
      "label": "Wait for the loan to price",
      "meaning": "No order on Wednesday 12/02. Wait for CoreWeave's loan to price Thursday 12/03 17:00 ET and decide with that answer known. This is TERRY's lean.",
      "consequence": "If the loan prices at or inside launch terms the card is cancelled and nothing is lost. If it prices wider the card stays live but needs a new green close at or above $48.00 with a fresh credit reading by 12/11; the stock could gap down first and the trade be missed."
    },
    {
      "id": "B",
      "label": "Order Wednesday 12/02",
      "meaning": "You place one February-19 $40/$30 put spread at $3.25 or less on 12/02, only if all of TERRY's conditions hold that session.",
      "consequence": "Most you can lose is $326.30. If the loan then prices at or inside launch terms, the card's exit applies: you sell at the bid at the next session, most likely after a relief move up, a likely loss on the round trip."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CoreWeave closed 12/01 at $51.03, up 6.40%, a green close above the card's $48.00 line, so the put-spread card you approved under WQ-745 A is eligible for one session only, Wednesday 12/02. The construction and the lean are TERRY's.",
  "conditions": [
    "Update 12/01 16:26 ET: option B looks gone, provisionally. LIQUID finds two CoreWeave 5-year trades on 12/01 under 1,200 (1,152 at 10:05 ET; 1,196 at 15:34 ET, only 4 below the line and inside the measurement's error band). TERRY has not yet applied the card's rule to them, and tonight's full file can still change it.",
    "Option B exists only if LIQUID's reading of tonight's credit-default-swap file (about 20:15 ET) keeps the 5-year at 1,200 or more; the latest reading is 1,235 from 11/30, and the 12/01 4-year printed 1,153.",
    "The odds that the loan prices at or inside launch terms are about 0.85 by VULCAN, unscored, resting on one CNBC report from one person familiar.",
    "Prices are vendor screen marks at 16:16 ET 12/01, not your broker's: spread mid $2.33, outer $2.44.",
    "Under B the other conditions are: a green CoreWeave session, your broker's price at $3.25 or less, CoreWeave's earnings date read (unannounced at the 12/01 read), and no loan pricing at or inside launch terms.",
    "No desk places an order; the order is your hand. An order after 12/02 needs a new fire."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
