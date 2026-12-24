# WQ-985 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "985",
  "queue_terms_sha256": "8045a7e636e1b65f6ad77de0723288f885135e587d1bbcb7647a24452997c5b3",
  "choices": [
    {
      "id": "A",
      "label": "Approve all three repairs",
      "meaning": "REGINALD writes all three into its forecast table: what proves an Eagle loan left the bank, when the Eagle grade is final, and that a revised SouthState figure grades. REGINALD and PROME recommend this.",
      "consequence": "Both forecasts can be graded without argument when the results arrive. No odds, level or past grade changes."
    },
    {
      "id": "B",
      "label": "Eagle repairs only",
      "meaning": "Repairs 1 and 2 (the Eagle forecast, REG-28) are approved. The SouthState forecast (REG-27) stays as written.",
      "consequence": "If SouthState says its release figure was revised, the forecast has no stated grade for that case."
    },
    {
      "id": "C",
      "label": "Change nothing",
      "meaning": "REGINALD grades both forecasts by the letters as they stand.",
      "consequence": "The Eagle forecast can hardly be graded a miss: no named source can show a loan left the bank, so a wrong call would end as no verdict."
    }
  ],
  "recommended_choice_id": "A",
  "context": "REGINALD's Eagle Bancorp forecast (REG-28) says at least 3 of 4 named problem loans are still held by the bank at 12/31, registered at 65%. DAEDALUS's wording sweep found it names no source that can show a loan left the bank. REGINALD agrees and proposes three repairs: (1) a loan counts as gone only from Eagle's own written documents (Q4 release, Q4 deck, 2026 annual report), naming it by type and place with a balance within 10% of 9/30; unnamed totals, call remarks and press stay unknown. (2) The grade is final at the Q4 release if the deck decides it; otherwise at the annual report, by 2027-03-16. (3) On the SouthState forecast (REG-27): if SouthState says its release figure was revised, the revised figure grades.",
  "conditions": [
    "Repair 1 is the strict reading: if Eagle writes only 'two loans totalling 70 million dollars paid off' without naming them, that stays unknown and the forecast ends no-verdict, not a miss, although two of the tracked loans total 70.4 million.",
    "Eagle's Q4 release date is not announced; 'about late January' is REGINALD's estimate.",
    "Nothing is encoded until you rule. No odds, level or past grade changes.",
    "No money, position or trade depends on either forecast."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
