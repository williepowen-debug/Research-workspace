# WQ-902 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "902",
  "queue_terms_sha256": "18ab0565fb510abc980cab489f3f11ca2e8d664993bc9449468c042eac0daa54",
  "choices": [
    {
      "id": "A",
      "label": "A fresh pass is needed",
      "meaning": "The score goes back up only on a three-week window graded after gold is back at or above 4,050 dollars (or the real yield is under 2.40 percent).",
      "consequence": "A spike above 4,050 dollars alone does not lift the score. MIDAS writes this into its rule."
    },
    {
      "id": "B",
      "label": "Today's pass carries",
      "meaning": "The 12/11 pass is banked; the score goes back up on the first day gold closes at or above 4,050 dollars.",
      "consequence": "One close above the line lifts the score, on a test passed weeks earlier."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Gold's three-week test passed on 12/11 while gold was under 4,050 dollars, so by your 12/05 ruling the score stayed 2. That ruling does not say whether the pass still counts later. MIDAS and PROME both recommend a fresh pass. It moves no score today.",
  "conditions": [
    "Today's pass rests on a 2 basis point rise in the real yield, inside daily noise.",
    "It only matters after gold rallies about 7.9 percent."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
