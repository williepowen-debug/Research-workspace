# WQ-987 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "987",
  "queue_terms_sha256": "6a0680a50b39afcff73c7e90094ac850f705275b46ce51907f1ef81d4905bc32",
  "choices": [
    {
      "id": "A",
      "label": "Closing prices (ZHAO's reading)",
      "meaning": "A reading is one of the publisher's daily closing prices, whether or not ZHAO was awake that day. Two readings at least 5 business days apart, with every close in between on the same side of the line, move the score. ZHAO and PROME recommend this.",
      "consequence": "The local-debt score stays 3 since 12/24 and ZHAO's total stays 30 of 60. The same reading governs how the score steps down later."
    },
    {
      "id": "B",
      "label": "Desk sessions",
      "meaning": "A reading is a look taken in a ZHAO session. Two sessions at least 5 business days apart must both see the spread past the line.",
      "consequence": "The score goes back to 2 and the total to 29 of 60 until a second qualifying session, 12/30 at the earliest. ZHAO reverses the clarification it wrote on 12/24. When the score moves then depends partly on which days the desk is woken."
    }
  ],
  "recommended_choice_id": "A",
  "context": "ZHAO's written rule of 12/02 says its local-government debt score goes from 2 to 3 if the spread on weak local borrowers 'closes ORANGE (>100bp) on 2 consecutive reads at least 5 business days apart'. On 12/24 ZHAO raised the score to 3 on two daily closing prices, 12/17 (103.4bp) and 12/24 (114.0bp), with every close between them above 100bp, and said it had read 'reads' as closing prices. Read as desk sessions, the earliest date would have been 12/30. The level (100bp), the instrument (the ChinaBond spread) and the result (one step) are the same under both readings; only the timing differs.",
  "conditions": [
    "No money, position or trade depends on this. TERRY's China put idea (FXI) reads PASS and needs more than this score to reopen.",
    "If the spread is still above 100bp at ZHAO's session on 12/29 or 12/30, both readings give the same score from then on. The choice still fixes how the score steps down later (two readings under 60bp).",
    "Already recorded without asking, as a plain reading of the rule: the step from 3 to 4 needs one closing price above 150bp, because that part of the rule states a bare level.",
    "ZHAO's clarification stands in its file until you rule; B would have ZHAO reverse it."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
