# WQ-974 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "974",
  "queue_terms_sha256": "bce965286e472af8a952df5ce927b60d4e938624ec9349af6e042e24b1a43da0",
  "choices": [
    {
      "id": "A",
      "label": "One form for every ledger",
      "meaning": "Every desk's prediction ledger moves to the one 12-column form and the one status list (OPEN, HIT, MISS, NO-VERDICT, VOID, STUCK). DAEDALUS does it desk by desk while each desk is idle. PROME recommends this WITHOUT the proposal's step 4 (the weekly per-desk record).",
      "consequence": "About 40 desks' ledger files are touched. No call's text, probability, date or grade changes, and a moved row's history stays in git. The scorekeeper can then read the closed calls it cannot read today. One line naming the form goes into the prediction canon, drafted and read under its own rule after your word."
    },
    {
      "id": "B",
      "label": "New calls only",
      "meaning": "New predictions use the one form. Old rows stay as they are.",
      "consequence": "Far fewer files change now. The 138 closed calls the scorecard cannot read stay unreadable, and two layouts live side by side in each ledger."
    },
    {
      "id": "C",
      "label": "Status words only",
      "meaning": "Only the status words are standardised to the one list. Column layouts stay as each desk has them.",
      "consequence": "The smallest change. The scorecard can read every closed call's outcome, but the 21 different column layouts remain."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You told DAEDALUS at 17:16 ET on 12/23: \"I think we also need to standardize our preidctions process amongst the agents\". DAEDALUS measured 46 live ledgers using 21 column layouts and 71 status words, and 138 of 497 closed calls carry a status word the scorecard cannot read. Its proposal is one 12-column form, one status list and one startup script for overdue calls. DAEDALUS recommends A. PROME agrees with A for the form and the status words, with the proposal's step 4 left out.",
  "conditions": [
    "The proposal's step 4 has the weekly scorecard show each desk's record and whether its probabilities ran too high or too low. That is accuracy by desk, which you declined on 11/05, 11/17 and 11/22 and again on 12/23 (row 973 A). Under PROME's recommendation step 4 stays out until you switch per-desk accuracy on. If you want step 4 in, say so with your answer.",
    "The form asks for a probability on each call. The scorekeeper can score a decided call only where the desk supplies one, and DAEDALUS never fills one in for a desk.",
    "DAEDALUS is also putting this to you in its own chat. If you answer there, it relays your words and this row closes on them."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
