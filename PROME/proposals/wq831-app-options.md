# WQ-831 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "831",
  "queue_terms_sha256": "2c32510f5d028a45908e622bc443450d5b8318f05caef42925856d81f9101042",
  "choices": [
    {
      "id": "A",
      "label": "Offering terms count as the pricing",
      "meaning": "The reported revised offering terms (SOFR+300 at 98.75) are treated as the loan's pricing.",
      "consequence": "The CoreWeave put-spread card is VOID now. It cancels on reported offering terms, not a checkable final price."
    },
    {
      "id": "B",
      "label": "Need a priced source; entry allowed meanwhile",
      "meaning": "The void test needs a source that says priced, allocated or filed. Until one exists the card stays live.",
      "consequence": "An entry is allowed on a valid trigger, on a card that is very probably void."
    },
    {
      "id": "C",
      "label": "Need a priced source; no entry until it exists",
      "meaning": "The void test needs a source that says priced, allocated or filed. No order while the pricing is unconfirmed.",
      "consequence": "No order today, the same as A. The card stays alive if the loan prices wider than talk; it may sit unresolved to the 12/11 close and expire unused."
    }
  ],
  "recommended_choice_id": "C",
  "context": "The card's void test (WQ-786 A) cancels it when the loan prices at SOFR+325 or tighter and at 98.50 or higher. Nothing public says priced. Until Will rules, TERRY's interim call applies: no order.",
  "conditions": [
    "TERRY, who owns the construction, recommends A; PROME recommends C.",
    "The only figures are from one paywalled Bloomberg story that nobody here has opened; every relay traces to it.",
    "On CoreWeave's May deal the final terms appeared only in the closing filing, so confirmation may come after the card lapses at the 12/11 close.",
    "TERRY puts the chance the card ends void at about 90 to 95%, unscored."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
