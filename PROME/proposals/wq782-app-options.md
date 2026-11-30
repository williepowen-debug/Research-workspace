# WQ-782 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "782",
  "queue_terms_sha256": "c7ecae87e5bdade1634306fdcc66bd8140e874f9de5dc7a968a68ed050c2ac6b",
  "choices": [
    {
      "id": "A",
      "label": "A cancelled entry read means exit",
      "meaning": "If the credit-insurance trade you entered on is cancelled, and no other valid read at 1,200 or more exists within two sessions of your entry, the card exits at the next session.",
      "consequence": "Adds one exit condition to the card you approved. The bet stays tied to credit distress shown by a real trade."
    },
    {
      "id": "B",
      "label": "The card stands",
      "meaning": "A cancelled read changes nothing; only the card's written exits apply (insurance cost under 1,000, the loan pricing, a close at 60 or more).",
      "consequence": "No change to the card. You could hold a position whose entry evidence no longer exists."
    },
    {
      "id": "C",
      "label": "No ruling now",
      "meaning": "Decide only if you actually enter on a provisional read.",
      "consequence": "Nothing changes today. If it happens, you decide with a position on."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your approved CoreWeave put-spread card needs a credit-insurance read at 1,200 or more. On 11/30 the qualifying read was one trade at 1,235, and trades in this market can be cancelled for about three business days. The card did not fire on 11/30: the stock closed at 47.96, four cents under 48.00. TERRY's lean is no entry before the loan's 12/03 outcome.",
  "conditions": [
    "Nothing is entered and nothing is owed today.",
    "Choice A changes the terms of an approved card; TERRY encodes it only on your word.",
    "The card's window runs to the 12/11 close."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
