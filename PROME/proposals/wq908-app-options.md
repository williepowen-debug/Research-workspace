# WQ-908 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "908",
  "queue_terms_sha256": "bd67f42e6531eb6e4e2e856d474946a80bae01bdb45c0f9c9bb896226467a7e3",
  "choices": [
    {
      "id": "A",
      "label": "Withdraw order 2",
      "meaning": "The breakdown order is no longer approved. Order 1 is untouched.",
      "consequence": "TERRY marks order 2 withdrawn on the card. Nothing can be placed on it Tuesday. The practice record still enters it on paper on its first eligible day."
    },
    {
      "id": "B",
      "label": "Keep, any eligible up day",
      "meaning": "Order 2 stays approved as you gave it and may be placed on any eligible up day through 12/31.",
      "consequence": "If KRE closed under $61.99 on 12/14 and trades up on Tue 12/15 between $60.00 and $61.99, with your broker showing the spread at $1.45 or less, you may place it that day. Risk $145; planned gain $105 at the $2.50 exit."
    },
    {
      "id": "C",
      "label": "Keep, one chance only",
      "meaning": "Order 2 may be placed only on the first up day after the first close under $61.99.",
      "consequence": "Same risk and price cap as B, on one day only."
    }
  ],
  "recommended_choice_id": "B",
  "context": "TERRY read the real quote at 15:42 ET on Mon 12/14 (a vendor screen, not your broker). With KRE at $61.83 the spread was offered at $1.40, under order 2's $1.45 cap and inside its $60.00 to $61.99 range, with no better fill assumed. TERRY changed its recommendation from withdraw to B. No order exists.",
  "conditions": [
    "One afternoon's quote measures that afternoon's prices only. It does not establish later trading costs or a positive expected profit.",
    "The screen showed implied volatility about 10 points lower than Friday on a down day for banks. That is unusual and not confirmed on your broker. If the real price is above $1.45 the order does not fill.",
    "The options are still priced for more movement than KRE has shown (about 30 to 33% against about 20%). On TERRY's model a filled order still loses on average. This is a bet on a further fall, not a proven edge.",
    "Order 2 needs a KRE close under $61.99 first. The 12/14 close looked under it on a vendor read at 16:03 ET; TERRY grades the official close.",
    "The order is yours to place, as a day order during an eligible moment, never left resting. Void before a fill if REGINALD or LIQUID names a bank, credit or funding event.",
    "X1 is closed; the approval was a per-card exception. Both orders filled: maximum loss $250."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
