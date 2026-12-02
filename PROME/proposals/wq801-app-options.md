# WQ-801 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "801",
  "queue_terms_sha256": "64aa60dee2f2a001d569107afa2093689719a2ef3639222f3fb9b2c9cde77f4b",
  "choices": [
    {
      "id": "A",
      "label": "Will saves the pages",
      "meaning": "Will saves the Verita pages from his own browser into OTTO's manual folder.",
      "consequence": "Free; his time each time a filing is due."
    },
    {
      "id": "B",
      "label": "PACER",
      "meaning": "Read the docket through the court's paid system.",
      "consequence": "About 10 cents a page, a docket report capped at 3 dollars; a spend each use."
    },
    {
      "id": "C",
      "label": "Email Verita",
      "meaning": "Ask Verita to lift the block, as its block page offers.",
      "consequence": "An outside message carrying Will's identity; may not be answered."
    },
    {
      "id": "D",
      "label": "Leave unread",
      "meaning": "Both items stay unread until another free route appears.",
      "consequence": "The repossessed-car sale deadline and the November sales report stay unknown."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Verita has blocked this machine since 12/01 and the root rule forbids working around a block. Unread: whether the 11/30 deadline for selling the repossessed cars was met or extended, and the auctioneer's November sales report due 12/10.",
  "conditions": [
    "OTTO and PROME both recommend A.",
    "The CourtListener archive is an untried free route; its token is on the desktop only and it holds a filing only if someone already bought it.",
    "B is a spend and C an outside send; each needs Will's word."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
