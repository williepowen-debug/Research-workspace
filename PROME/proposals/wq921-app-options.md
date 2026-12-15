# WQ-921 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "921",
  "queue_terms_sha256": "6a608582814a72c1d2bea108d635242d90b80bdcb7e1a0958e8e83940990d9b8",
  "choices": [
    {
      "id": "A",
      "label": "Bring back order 2 only",
      "meaning": "Order 2 returns at its old terms: one KRE Jan-15-2027 62/58 put spread at 1.45 dollars or less, placed only on a day KRE is up and between 60.00 and 61.99 dollars, Wed 12/16 through Thu 12/31. Order 1 is dropped. The Huntington event already named does not count against it unless a filing, the company, a regulator or a funding source states that data was taken, accounts were affected or Huntington failed to fund.",
      "consequence": "Most that can be lost: 145 dollars. The card's void line gets the new Huntington wording, for this card only. Placing the order stays Will's hand after a live re-price."
    },
    {
      "id": "B",
      "label": "Drop both orders",
      "meaning": "The card stays void and both orders are withdrawn.",
      "consequence": "0 dollars at risk. Nothing can be placed on this card."
    },
    {
      "id": "C",
      "label": "Bring both orders back",
      "meaning": "Orders 1 and 2 both return, with the same Huntington wording on the void line as in A.",
      "consequence": "Most that can be lost: 250 dollars. TERRY expects order 1 to fill mostly after order 2 is already losing."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Both approved KRE orders on card IDEA-KRE-FOLLOW-DEC11 became void at 16:15 ET 12/15 by the card's own line, because REGINALD named an event at Huntington. No order exists on our records. TERRY re-priced the idea on the 12/15 close (KRE 60.24 dollars, a twelfth straight down close). A is TERRY's recommendation and TERRY calls it close: B is equally sound for someone who does not want a small bet with no measured edge. Trade construction is TERRY's; PROME adds no view on the terms. With no answer the card stays void.",
  "conditions": [
    "No measured edge: in TERRY's model a filled order 2 loses a little on average in three of four cases (from minus 21 to plus 4 dollars per fill). TERRY labels the model a sensitivity check, not odds.",
    "The planned gain (105 dollars at the 2.50 exit) is smaller than the most that can be lost (145 dollars).",
    "No desk's odds stand behind it: KREW's odds are suspended on the same Huntington event. On history alone KRE finished 21 sessions later at or under the break-even distance (60.55 dollars) 48.8% of the time.",
    "A and C change a term: the new Huntington wording goes on the void line, for this card only. Without it a reinstated order would be void the same minute. It does not settle what counts as an event for KREW's or REGINALD's own rules.",
    "It may never fill: KRE has to bounce to about 61.20 to 61.99 dollars for the price cap to be reachable, and under 60.00 the order cannot be placed. KRE closed 0.24 dollars above 60.00.",
    "Prices are one vendor screen after the 12/15 close (spread mid 1.73, displayed 1.81 at 16:03 ET, no quote timestamp). The broker's live quote on both legs governs.",
    "Will's held KRE lines are not fully on our record (last full capture 12/02), so combined dollars at risk are unknown, and whether either order was placed on 12/15 is not confirmed. A fill before 16:15 ET would not be voided.",
    "The cause of December's fall is unconfirmed. REGINALD calls its Huntington evidence weak. KRE's ex-dividend date (inferred Mon 12/21, about 0.41 dollars) is unconfirmed.",
    "TERRY's re-price has had no independent read. PROME checked only the arithmetic of the loss, gain and break-even figures."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
