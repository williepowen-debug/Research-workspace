# WQ-958 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "958",
  "queue_terms_sha256": "340cb2710dba2ed262e4e185a8540585d60823caf23462dfa3aa4b3968fb813f",
  "choices": [
    {
      "id": "A",
      "label": "Approve the conditional order",
      "meaning": "One DHI Feb-19-2027 125/110 put spread at a broker net debit of $3.75 or less, only on a session when DHI is above its prior close, Wed 12/23 through Fri 1/15.",
      "consequence": "Maximum loss $376.30, maximum gain about $1,124, break-even $121.25. The order is your hand at the broker after a live price; at 10:43 ET 12/23 the midpoint was about $3.68, so it could fill the same day. You grant two exceptions: a fill on this card, and approving a card that has not fired."
    },
    {
      "id": "B",
      "label": "Reject",
      "meaning": "No Horton order under this card.",
      "consequence": "$0. TERRY calls this a reasonable answer because the price is only fair. The idea stays on TERRY's list with its odds locked and is graded on 1/19 either way."
    },
    {
      "id": "C",
      "label": "Send it back for rework",
      "meaning": "TERRY rebuilds the card; say what to change (strikes, cap, window, size).",
      "consequence": "No order until a reworked card returns to you. TERRY says it has no better version: 125/115 caps the gain near $625, 120/110 needs a 10% fall, 130/115 costs $6.05, over the $500 default."
    }
  ],
  "recommended_choice_id": "A",
  "context": "A bearish bet that D.R. Horton follows Lennar (orders down 20%) and KB Home (orders down 24.3%) when it reports on Tue 1/19. Re-priced by TERRY on Wed 12/23 after November new-home sales came in at 562,000 with October revised from 701,000 to 632,000 (HOMER's read). A is TERRY's recommendation, at low conviction; PROME has no view on the trade.",
  "conditions": [
    "TERRY claims no edge: options put the chance of finishing at or below break-even at 33% to 34%, TERRY's own odds are 35%. At $3.75 it is about a fair price.",
    "After the weak print Horton is up 0.4%: the case that the bad news is already priced grew. HOMER's raised odds (orders down 10% or more, about 70%) are about the business, not the share price.",
    "The stock needs a 7% fall. On its last six report days at this time of year only one move was that large.",
    "It shares the rates-and-housing driver with your regional-bank puts, whose current state we do not know (position record of 12/02).",
    "Thin market, vendor quotes only: neither leg has traded since 12/21. A broker quote is required at the order. No sell or roll plan is written."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
