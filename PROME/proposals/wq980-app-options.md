# WQ-980 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "980",
  "queue_terms_sha256": "36abd1ba453b3bedf6612f80e30eaadb1a4bc37e077cd444b810c34d3f92e811",
  "choices": [
    {
      "id": "A",
      "label": "Grade it when NOAA prints the season",
      "meaning": "AEO-02 is graded at NOAA's first print of the November-to-January value in its ONI file; NO-VERDICT only if none has printed by 2027-02-20. The statement, the 1.5 °C line and the 99% stay as they are.",
      "consequence": "The call gets a grade, almost surely a hit. The date is changed when the outcome is all but known, in the desk's favour."
    },
    {
      "id": "B",
      "label": "Leave it as written",
      "meaning": "The forecast keeps its 2026-12-31 date and ends NO-VERDICT, because the season it names has not ended.",
      "consequence": "A gradable 99% call leaves the record ungraded."
    }
  ],
  "recommended_choice_id": "A",
  "context": "AEOLUS's forecast AEO-02 says El Niño reaches at least strong: Niño-3.4 at or above 1.5 °C in a November-to-January season. Its grading date is 2026-12-31, but the season ends 1/31/2027 and NOAA prints it in early February. Same defect as AEO-17, re-dated under row 743 A on 11/23. AEOLUS and PROME recommend A.",
  "conditions": [
    "No money, no position and no gate depends on it.",
    "AEOLUS reads the September-to-November value at +2.73; PROME has not opened NOAA's file.",
    "Needed by 2026-12-31, the date the row is otherwise graded."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
