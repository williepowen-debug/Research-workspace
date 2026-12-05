# WQ-843 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "843",
  "queue_terms_sha256": "6b6cbb8a1e95f000b566107de6c259de638cb608c7922c4dfbcb1715820b26e0",
  "choices": [
    {
      "id": "A",
      "label": "Finish it",
      "meaning": "PROME revises the design with RED's two fixes, RED re-checks it, then the code, test fixtures and an adversarial review follow before anything is rendered.",
      "consequence": "Several sessions of PROME, RED and DAEDALUS time for one forecast today, on a Kernel that is not live."
    },
    {
      "id": "B",
      "label": "Park it",
      "meaning": "No design edit and no code now. Re-open when a Gate C window is ruled or a second multi-outcome forecast appears.",
      "consequence": "MIDAS-06 stays out of the Kernel's calibration view and stays scored on MIDAS's own ledger. Your 9/2 approval stays unbuilt by your word."
    },
    {
      "id": "C",
      "label": "Drop it",
      "meaning": "The 9/2 item is withdrawn.",
      "consequence": "The row closes; a later multi-outcome forecast in the Kernel would need a new decision."
    }
  ],
  "recommended_choice_id": "B",
  "context": "On 9/2 you approved letting the Kernel's forecast ledger score forecasts with more than two outcomes. The design failed RED's check on 9/25 on one point with a written fix, and nothing has happened since. One forecast is affected and the Kernel is not live.",
  "conditions": [
    "RED's own note: the failed check is on the design's stated guarantee, not on a wrong score today.",
    "Under B or C the one affected forecast (MIDAS-06) stays excluded from the Kernel's view, as it is now.",
    "PROME has not costed option A beyond listing its steps.",
    "PROME cannot retire work that stands on your ruling, which is why this is in front of you."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
