# WQ-883 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "883",
  "queue_terms_sha256": "04fe0f967e8c99c12b7409596fefd76ce9d6939fd15e828c350549b6cb12f52d",
  "choices": [
    {
      "id": "A",
      "label": "Neither test counts it",
      "meaning": "RED and VULCAN keep their written readings: RED's test needs a launched deal that stalled, and VULCAN's red cell is for regulator-required collateral.",
      "consequence": "The Nscale pause is logged and tracked, not graded. VULCAN's new forecast (35% that binding financing is signed or closed by 3/31/27) follows it. Nothing moves."
    },
    {
      "id": "B",
      "label": "It counts in RED's test only",
      "meaning": "Under your 12/09 ruling, a builder that fails to obtain financing for a tenant-backed campus is 'a borrower losing funding' and RED grades it.",
      "consequence": "RED re-grades its AI-funding challenge with that label and the source limits kept. RED says a STRONG grade moves no score, tripwire or trade by itself. VULCAN's test is unchanged."
    },
    {
      "id": "C",
      "label": "It counts in both",
      "meaning": "As B, and VULCAN's 'project halts' red cell also covers a financing-driven pause of a contracted campus.",
      "consequence": "As B, plus VULCAN marks the cell red. Its channel is already at 4 (red); whether its composite score (16 of 25) would move is not known to PROME."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Nscale began winding down construction of its West Virginia campus for Anthropic on 12/09 while it addresses project financing, and expects to close in the first quarter of 2027 (company statement). Its 11/12 prospectus says it had no binding commitments for that financing. RED and VULCAN each have a written test that does not decide this case, and each asked PROME for the reading. One of the readings is of your own 12/09 ruling on tenant-backed campus loans.",
  "conditions": [
    "The company statement was read as quoted whole by a local news outlet, not on Nscale's own site.",
    "The reports that Nvidia's backstop talks stalled and that contractors are paid late are Bloomberg headlines; the article has not been read.",
    "If your 12/09 words 'a borrower losing funding' were meant to cover a builder that never got its money, B is the right answer.",
    "The fleet runs on Anthropic models and Anthropic is the named tenant.",
    "No money, trade or position moves under any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
