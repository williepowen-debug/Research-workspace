# WQ-786 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "786",
  "queue_terms_sha256": "f75bcf38354eee27b45db947819470004331f1c963ad5de2f28040e3370fe825",
  "choices": [
    {
      "id": "A",
      "label": "Narrow both clauses",
      "meaning": "The card is cancelled before entry, and a held position exited, only if CoreWeave's loan prices at or inside its launch terms: a spread of SOFR+325 or tighter AND an issue price of 98.50 or higher. Any pricing wider than that, by any amount, leaves the card live.",
      "consequence": "The card survives a strained pricing, which is the stress it was built for. A fire on Tuesday or Wednesday could have you holding through the pricing itself."
    },
    {
      "id": "B",
      "label": "Leave the card as written",
      "meaning": "Any pricing of the loan, clean or sweetened, cancels the card or exits a held position. Only a pulled loan, or one not priced by the 12/11 close, keeps it.",
      "consequence": "The card very probably ends this week (VULCAN puts a pull at about 5 to 10 percent). Nothing changes today."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your CoreWeave card says do not trade if the company's roughly 4 billion dollar loan launches and prices, and exit after entry if the loan prices. Neither clause says at what price. TERRY told you on 11/30 that a sweetened loan would leave the card live; RED showed that is wrong on the wording, PROME verified it at the card, and TERRY has corrected itself in writing. A loan that needs sweetening is the stress this card is about, and today it cancels the card. A is TERRY's own lean.",
  "conditions": [
    "Nothing is entered: the card did not fire on 11/30 (close 47.96 dollars against a 48.00 line).",
    "Under A the most you can lose stays the debit paid; no other term of the card moves.",
    "The launch terms come from one Bloomberg story read through secondaries, so 'at or inside' will be graded on reported terms, not a filing.",
    "A applies the same test to the before-entry and after-entry clauses; TERRY confirms that at the encode or brings it back.",
    "A downsized loan priced at launch terms still cancels the card.",
    "If no answer before the loan prices (commitments Thursday 12/03 17:00 ET), B stands."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
