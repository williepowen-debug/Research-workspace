# WQ-761 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "761",
  "queue_terms_sha256": "fd94dfbb162b7fc7a5893d3a9b41e9e1c9fdf516cd06d2544f09cde181f95a45",
  "choices": [
    {
      "id": "A",
      "label": "Version A for both rows",
      "meaning": "Foreign-demand row: 4 needs foreign buyers below their 12-auction low AND dealers above their 12-auction high at the same auction, or the official-holdings leg in the conditions. High-yield row: 4 on the spread above 350 bp alone; 5 needs a shown issuance freeze.",
      "consequence": "Both scores stay where you approved them on 11/25 (3 and 4). BOND rewrites the two cells in one edit."
    },
    {
      "id": "B",
      "label": "B for foreign demand, A for high yield",
      "meaning": "Foreign-demand row: 4 on two or more below-low auctions inside 30 days, with no dealer test. High-yield row as in A.",
      "consequence": "The foreign-demand row would read 4 today, one above the score you approved. The high-yield row stays 4."
    },
    {
      "id": "C",
      "label": "A for foreign demand, B for high yield",
      "meaning": "Foreign-demand row as in A. High-yield row: 4 needs both the spread above 350 bp and a shown issuance freeze.",
      "consequence": "The high-yield row would read 3 today, one below the score you approved. The foreign-demand row stays 3."
    },
    {
      "id": "D",
      "label": "Version B for both rows",
      "meaning": "Indirect-only test on the foreign-demand row; level and shown freeze on the high-yield row.",
      "consequence": "The foreign-demand row would read 4 and the high-yield row 3 today; both differ from the scores you approved."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/25 you ruled that two BOND scores stand as graded and that BOND rewrites each row so one rule governs, the text to come back to you. BOND has drafted an A and a B version of each row with a 12-month back-score. BOND also offers a step-down clause for the foreign-demand row: the score drops one level when 30 days pass with no qualifying auction. Without it the rule never says when a 3 ends.",
  "conditions": [
    "$0. No trade. Nothing is in force until your word.",
    "The step-down clause is a new consequence and needs your own words, for example: 761 A, with the step-down. PROME recommends adding it.",
    "Under every option the foreign-demand row also scores 4 when foreign official holdings of Treasuries fall three monthly prints in a row. Today's row already has this leg and both of BOND's versions keep it.",
    "The issuance-freeze leg is UNKNOWN before September 2026, because BOND's issuance log starts then; pulled deals cannot be counted from free sources.",
    "The back-score is not the recorded history: the foreign-demand row sat at 2 from 8/18 to 11/25, a missed update.",
    "PROME did not recompute BOND's back-scores.",
    "Not urgent."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
