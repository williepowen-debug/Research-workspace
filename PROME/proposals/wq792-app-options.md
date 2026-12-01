# WQ-792 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "792",
  "queue_terms_sha256": "d9bc1f601982cf8e2e15284d0b08d1342f6f764e708cbc179bae0c9d86e8264e",
  "choices": [
    {
      "id": "A",
      "label": "No exit",
      "meaning": "CREED writes one sentence into the trigger's row: a fire is a dated event that later prints never undo. The current level is read from the print, never from the trigger.",
      "consequence": "The word FIRED stays on the row while the rate is under 12, and the office score stays 4 until you say otherwise."
    },
    {
      "id": "B",
      "label": "Exit after 2 prints",
      "meaning": "The fire ends after 2 consecutive prints at or below 12.00. A new fire then needs 2 fresh prints above 12.",
      "consequence": "CREED would propose a review of its office score for your ruling; it never moves automatically. You also say where the count starts (see the conditions)."
    },
    {
      "id": "C",
      "label": "Exit after 3 prints",
      "meaning": "As B, with 3 consecutive prints at or below 12.00.",
      "consequence": "As B, one print slower."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CREED's office-delinquency trigger (CREED-T-01a) fired on 11/2, on two straight Trepp prints above 12% (September 12.16, October 12.33). November printed 11.87%, the first print back at or under 12. The written rule says nothing about ending a fire, so CREED left it FIRED as written. CREED and PROME recommend A: November's fall is partly loans past their maturity date being reclassified as paying interest (Trepp's maturity-adjusted rate rose to 9.72 from 9.56), so an exit keyed on the headline would have counted a month that is not relief.",
  "conditions": [
    "This print measures office loans held in bonds; it does not by itself show stress reaching banks.",
    "Where the count starts under B and C is yours to say. As CREED drafted them, November's 11.87 counts as the first print: B would end the fire on a December print at or below 12.00 (about early January), C about early February; CREED discloses that clause would be written after seeing November. Strictly prospective, the count starts with December: B no earlier than about early February, C about early March.",
    "Not dated: the next office print is about early January. With no answer the state stays FIRED as written, without the sentence.",
    "No trade, no spend. TERRY read CREED's packet: no card."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
