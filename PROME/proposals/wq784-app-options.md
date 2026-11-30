# WQ-784 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "784",
  "queue_terms_sha256": "3ca6a8fd80a6c81d8c346ba24be48dbbe1bcbce0e34958a2630c570e57d74871",
  "choices": [
    {
      "id": "A",
      "label": "Yes to both",
      "meaning": "A valid credit-insurance read at 1,200 or more dated up to two sessions either side of your entry saves the position. A correction that moves your entry read below 1,200 counts the same as a cancel.",
      "consequence": "The exit fires whenever the credit evidence for the entry is gone, however it went, and stands down whenever valid evidence exists near the entry."
    },
    {
      "id": "B",
      "label": "The narrow reading",
      "meaning": "Only reads dated in the two sessions before the entry can save the position, and only an outright cancel triggers the exit.",
      "consequence": "Matches the entry rule's own word 'before'. A corrected-down read would not trigger the exit."
    },
    {
      "id": "C",
      "label": "Leave both open",
      "meaning": "No ruling now. TERRY brings you any case that turns on either point the same session.",
      "consequence": "Nothing changes today; you would decide with a position on."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/30 you added an exit to the CoreWeave card (WQ-782 A): if the read you entered on is cancelled and no other valid read at 1,200 or more exists within two sessions of the entry, the card exits. TERRY wrote it in and found two points the wording leaves open: whether the saving read may be dated on or after the entry, and whether a correction that takes the entry read under 1,200 counts as a cancel.",
  "conditions": [
    "Nothing is entered: the card did not fire on 11/30.",
    "Both points change the terms of an approved card; TERRY encodes only on your word.",
    "The card's window runs to the 12/11 close."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
