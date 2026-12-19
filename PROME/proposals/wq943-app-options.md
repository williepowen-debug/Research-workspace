# WQ-943 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "943",
  "queue_terms_sha256": "4d1f1710b7713c0dcd871744e991031f8b7e78184f85e54d0a240fedae75a8e8",
  "choices": [
    {
      "id": "A",
      "label": "Adopt; an FDIC statement is proof",
      "meaning": "Adopt the reconciled wording. A failed bank's event ends when the FDIC states that depositors were paid or that none lost money.",
      "consequence": "United Fidelity gets its end line on adoption day and KREW's bank-fund odds come back at the next KRE close, with a Huntington caution beside them."
    },
    {
      "id": "B",
      "label": "Adopt; brokered deposits must be named",
      "meaning": "Adopt the reconciled wording. The event ends only on a statement that the brokered deposits themselves were paid.",
      "consequence": "KREW's odds stay off with no end date, because the FDIC's sentence on United Fidelity does not name the brokered deposits."
    },
    {
      "id": "C",
      "label": "Not yet",
      "meaning": "Do not adopt. Say what to change.",
      "consequence": "Every present rule stays in force: the odds are off and no order exists."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your ruling on row 934 asked the four owners (REGINALD, LIQUID, TERRY, KREW) to agree one wording for bank events. They now agree, and nothing is encoded until your word. In short: REGINALD names bank events on facts on the record and alone calls trouble bank-wide; LIQUID alone calls market-wide funding trouble. A serious bank event, bank-wide trouble or a LIQUID funding call voids an unfilled order and switches KREW's bank-fund odds off. Credible emerging trouble or a LIQUID funding review only puts an unfilled order on hold, and the odds stay on with a caution. LIQUID's credit lines switch nothing off. The odds come back at the first KRE close after the dated line that ends whatever switched them off; after bank-wide trouble or an official emergency program, KREW proposes and you rule. The one point left to you is what proves a failed bank's depositors were paid. PROME recommends A: it lets the odds resume after an isolated failure, which your third refinement asked for, on a regulator's own statement; B can leave them off with no end date. Full text with each owner's words: PROME/proposals/2026-12-16_wq934-bank-event-RULED.md, section The one reconciled wording.",
  "conditions": [
    "REGINALD's own caution on A: the FDIC's sentence on United Fidelity (\"No one lost any money on deposits\") does not say the holders of about 0.9 billion dollars of brokered deposits have their cash. REGINALD infers they were paid on 12/02 from two large FDIC payments in Treasury's daily statement, purpose not stated. REGINALD proposed A after seeing this case.",
    "No new level enters the wording (plus 30 bp for two days is LIQUID's existing funding gate; 50 billion dollars is the existing line in LIQUID's charter). What IS new: that 50 billion dollar line would now put an unfilled order on hold.",
    "LIQUID's funding gate rests on one true case (September 2019) and cannot arm from 12/29 to early January.",
    "A hold can outlast an order's entry window (TERRY).",
    "Two banks with the same lesser trouble count as bank-wide (from option A of row 934 as you ruled it)."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
