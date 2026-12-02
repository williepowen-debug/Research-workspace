# WQ-812 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "812",
  "queue_terms_sha256": "2b6d1d3b6073f19318c192d6821c92f3bc51a4b7cef0b059dff00fb078e21da4",
  "choices": [
    {
      "id": "A",
      "label": "Apply the edit as corrected",
      "meaning": "The route map gains the AEOLUS to HENRY line and its mirror in the summary row, exactly as approved under 811 A.",
      "consequence": "The map matches where AEOLUS already sends. One blind read of the result follows; a blocking finding there comes back to you."
    },
    {
      "id": "B",
      "label": "Do not edit the map",
      "meaning": "The 811 edit is not made.",
      "consequence": "AEOLUS keeps sending HENRY on a route the official map does not show."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The blind read of the plan found two blocking defects. PROME had told you SHADE never used its route to REGINALD; it sent one packet on 2026-06-22. The plan also named the wrong line number for the summary row. Both are corrected in the record. Neither changes the edit you approved.",
  "conditions": [
    "The edit is made by matching text that occurs once in the file, not by line number.",
    "The two quiet routes into REGINALD stay as drawn: SHADE one packet (2026-06-22), LIQUID four (newest 2026-09-17).",
    "No render of the diagram has been run; no tool for it is installed."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
