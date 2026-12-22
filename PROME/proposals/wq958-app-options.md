# WQ-958 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "958",
  "queue_terms_sha256": "8d29f9f23c6cc5e5f1fdba569b72d1dff0b17ded278fabfb076a04c05c2164cf",
  "choices": [
    {
      "id": "A",
      "label": "Approve the conditional order",
      "meaning": "One DHI Feb-19-2027 125/110 put spread at a broker net debit of $3.75 or less, only on a session when DHI is above its prior close, Wed 12/23 through Fri 1/15.",
      "consequence": "Maximum loss $376.30, maximum gain about $1,124. The order is your hand at the broker after a live price; it may never fill. You grant two exceptions: a fill on this card, and approving a card that has not fired."
    },
    {
      "id": "B",
      "label": "Reject",
      "meaning": "No Horton order under this card.",
      "consequence": "$0. The idea stays on TERRY's list with its odds locked and is graded on 1/19 either way."
    },
    {
      "id": "C",
      "label": "Send it back for rework",
      "meaning": "TERRY rebuilds the card; say what to change (strikes, cap, window, size).",
      "consequence": "No order until a reworked card returns to you."
    },
    {
      "id": "D",
      "label": "Decide after tomorrow's housing print",
      "meaning": "Hold the decision until HOMER has read November new-home sales, Wed 12/23 10:00 ET.",
      "consequence": "Nothing can fill tonight (the quote is $4.45, over the $3.75 cap). The row comes back to you tomorrow with HOMER's read beside it."
    }
  ],
  "recommended_choice_id": "D",
  "context": "A bearish bet that D.R. Horton follows Lennar (orders down 20%) and KB Home (orders down 24.3%, reported 12/22) when it reports on Tue 1/19. TERRY built the card under your follow-through rule (row 898 C) and recommends waiting for both entry conditions; it suggests no order before HOMER has read tomorrow's new-home sales. PROME has no view on the trade; D is a suggestion on timing only.",
  "conditions": [
    "TERRY claims no edge: at $3.75 the market's own odds make it about fair to slightly negative. It is worth buying only if HOMER's raised odds are not already in the price, which is unproven.",
    "Horton closed up 1.4% on 12/22 and traded higher after KB Home's report: the bad news may already be priced.",
    "HOMER's view is on Horton's orders and margin, not on its share price.",
    "It shares the rates-and-housing driver with your regional-bank puts, whose current state we do not know (position record of 12/02).",
    "Prices are a vendor screen after the close; a broker quote is required at the order. No sell or roll plan is written."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
