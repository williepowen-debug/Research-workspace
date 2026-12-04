# WQ-832 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "832",
  "queue_terms_sha256": "8546475aabc85af520d0f4d2cc2a9f82ebcd14b9bbbc806d6d8acfeac9bea554",
  "choices": [
    {
      "id": "A",
      "label": "The score follows each close",
      "meaning": "The score is 4 on any close above 350 and 3 on any close at or below it.",
      "consequence": "3 now. The score can flip on one or two basis points of noise around 350."
    },
    {
      "id": "B",
      "label": "Step down after two closes at or below 350",
      "meaning": "The score steps from 4 to 3 after two consecutive closes at or below 350.",
      "consequence": "4 now; 3 if the 12/03 close is also at or below 350. The score can read 4 for one session after the level is no longer met."
    },
    {
      "id": "C",
      "label": "No step-down",
      "meaning": "The 4 stands until the row's existing path to 1 is met (CCC under 1,000 and high yield under 280 for five sessions).",
      "consequence": "The 4 stands on a level that is no longer met."
    }
  ],
  "recommended_choice_id": "B",
  "context": "BOND's high-yield score (VX-BND-02) is 4 when the ICE BofA high-yield spread closes above 350 (WQ-761 A). The rule has no step-down. The spread closed at 348 on 12/02 after nine sessions above.",
  "conditions": [
    "BOND recommends B; it is the same two-session count ruled for VX-BND-07 (WQ-814 A).",
    "Nothing is re-graded under any option. No position, card or trade rides on it.",
    "The 348 print is BOND's read of FRED, not re-pulled by PROME."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
