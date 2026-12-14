# WQ-916 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "916",
  "queue_terms_sha256": "8503f231b959ac2718bd37b93a2a7bcf8c51abf8413b76a1f166c0925ef553c6",
  "choices": [
    {
      "id": "A",
      "label": "Name Fitch's default rate",
      "meaning": "BROCK's default gauge is graded on Fitch's private-credit default rate, trailing twelve months.",
      "consequence": "The gauge reads ORANGE (6.3% for the twelve months to Q3), not RED. BROCK's overall stress score stays 58 of 70."
    },
    {
      "id": "B",
      "label": "Leave it unnamed",
      "meaning": "The gauge keeps no named index.",
      "consequence": "It stays RED as a judgement dated 6/20, with BROCK's note that it is not a measured reading."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BROCK's private-credit default gauge has bands (3 to 5%, 5 to 8%, over 8%) but names no index. Its RED is a 6/20 judgement; no figure on the row is over 8%. No position, card or trade is involved.",
  "conditions": [
    "The 6.3% and 6.2% Fitch figures are from secondary sources in BROCK's record, not read at Fitch.",
    "A changes how one gauge is measured, not what the loans are doing. It moves that gauge from red to orange on paper.",
    "BROCK's overall stress score does not read this cell and does not change either way."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
