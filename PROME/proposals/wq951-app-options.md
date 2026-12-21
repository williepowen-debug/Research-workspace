# WQ-951 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "951",
  "queue_terms_sha256": "45d5d3e1f7d448e5c8bc87e1108cf8743e859a10406b37696e8594106853cecb",
  "choices": [
    {
      "id": "A",
      "label": "Retire it, no replacement",
      "meaning": "RED-FT-06 becomes RETIRED. The row is kept, never deleted. No replacement is registered.",
      "consequence": "Nothing is armed and no weight moves. Calm-market coverage is then credit-only (FT-01 and FT-12); no registered volatility-side line can add weight to the managed-decline case."
    },
    {
      "id": "B",
      "label": "Replace it with VIX under 14 for 5 closes",
      "meaning": "Register the one alternative RED names and does not recommend: VIX under 14 for 5 closes, managed-decline +2 and stagflation -2, exit at VIX 18 or more for 5 closes, display-only until its base rate is under 5% on a 120-observation window.",
      "consequence": "A volatility leg is kept on display. It arms nothing by itself; activation would need your approval. By RED's figures it is not selective today (it held 10.7% of the full sample)."
    }
  ],
  "recommended_choice_id": "A",
  "context": "RED-FT-06 was RED's registered line: VIX under 16 for 5 closes means the managed-decline case is confirmed. It is inactive and stays inactive whichever you choose; your guard of 10/14 barred re-arming it without a new specification. On your 12/21 instruction RED prepared a draft recommendation for your decision at the Thu 12/31 review: retire it, no replacement. RED's reasons: calm credit is already covered twice (FT-01 and FT-12); FT-06 does not discriminate (its condition held in 14% to 28% of recent windows against a 5.8% credential); no candidate replacement is selective either. PROME carries RED's recommendation as RED wrote it; PROME read the draft whole and did not re-run its computations. Source: AGENTS/RED/research/2026-12-21_FT06_RETIRE_OR_REPLACE_RECOMMENDATION.md.",
  "conditions": [
    "What A costs, in RED's words: no registered volatility-side way remains for the managed-decline case to gain weight mechanically; the overlap with FT-01 is partial (FT-01's condition also held on 39 of the 166 days FT-06's did, 23%), so some information is lost, though the VIX still prints at every RED boot.",
    "Track record: one graded fire, marked correct against an outcome rule written after the fact. One case carries no rate.",
    "Due at RED's Thu 12/31 review. With no answer, FT-06 stays inactive and unretired."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
