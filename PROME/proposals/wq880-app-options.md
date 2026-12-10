# WQ-880 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "880",
  "queue_terms_sha256": "fc0c228b0c05cdbad6ee6564284c76bf46d58065e38ebe52fc69502cfd6ffee6",
  "choices": [
    {
      "id": "A",
      "label": "Accept the grade as written",
      "meaning": "BRK-32 resolves TRUE at the 45% it was made with.",
      "consequence": "BROCK records the grade and rescores; the forecast adds 0.3025 to its scoring record. Nothing else moves."
    },
    {
      "id": "B",
      "label": "Retire the forecast ungraded",
      "meaning": "BRK-32 leaves the record without a grade.",
      "consequence": "BROCK retires the row and discloses the exclusion in its performance summaries."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "For example: have the three derived fund figures checked first.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BROCK forecast at 45% that third-quarter redemption requests at five private credit funds would stay high. Cliffwater, the last to report, filed on 12/07 (15.98% of shares). On all five funds the simple average is 11.71% against a line of 11.1%, and the size-weighted average 12.71% against 11.5%. The forecast was held as STUCK until that filing; its calendar row sends the grade-or-retire choice to you once the grade changes.",
  "conditions": [
    "The simple average clears its line by only 0.61 points.",
    "Three of the five fund figures are BROCK's own derivations, not numbers the funds published; an error of about 3 points in any one of them, or in the Cliffwater arithmetic, would make the result no call.",
    "PROME has not checked the fund figures.",
    "No money, trade, position, score or gate moves under any choice.",
    "BROCK has left its record at STUCK until you rule."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
