# WQ-778 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "778",
  "queue_terms_sha256": "2cbb1265c6d3b814255a4d4303e2c98ba3afda0c661f586d0f96a88669abb0df",
  "choices": [
    {
      "id": "A",
      "label": "Grade on the all-in yield",
      "meaning": "VULCAN grades the loan's final pricing on its all-in yield: the interest margin plus the upfront discount, spread over four years (the market convention).",
      "consequence": "A deeper discount counts as lenders demanding more, the same as a wider margin. This is VULCAN's and PROME's recommendation."
    },
    {
      "id": "B",
      "label": "Grade on the margin only",
      "meaning": "VULCAN grades only the interest margin over the overnight rate.",
      "consequence": "A loan sweetened by a deeper discount with the margin unchanged would grade as clearing at talk."
    },
    {
      "id": "C",
      "label": "No pre-statement",
      "meaning": "VULCAN grades both measures and brings you any disagreement after pricing.",
      "consequence": "If the two split, you choose after the result is known, as with the Volta loan in October."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CoreWeave launched an about $4.3 billion Meta-backed loan on 11/30 at a margin of 3.25 points over the overnight rate and a price of 98.50 to 99.00. VULCAN's pre-stated test compares the final pricing with these launch terms: at or inside is evidence against financing stress; 0.50 to 1.00 point wider is orange; 1.50 points wider or a pulled deal is red. Commitments are due Thu 12/03 at 5 pm.",
  "conditions": [
    "All loan terms come from one Bloomberg story repeated by other sites; Bloomberg's own text is unread.",
    "The choice changes how VULCAN's band reads for this deal only; it moves no trade and no card.",
    "With no answer by Thu 12/03 17:00 ET, C applies: VULCAN grades both."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
