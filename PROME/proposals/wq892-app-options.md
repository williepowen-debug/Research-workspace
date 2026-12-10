# WQ-892 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "892",
  "queue_terms_sha256": "58db08bae4105abe6446025aedf65cb979980811f05a680d5d5e3ff952a475cd",
  "choices": [
    {
      "id": "A",
      "label": "Leave both tests as they are",
      "meaning": "The insurance channel's kill keeps reading cannot-fire and the Rhine kill keeps reading not gradeable, each labelled so.",
      "consequence": "Nothing is written. Two exit tests stay on the books that cannot be read, so neither channel's thesis can be killed on these legs."
    },
    {
      "id": "B",
      "label": "AEOLUS drafts new tests, you approve them",
      "meaning": "AEOLUS drafts one new test for each leg that is not already met today, and brings both to you before anything is written.",
      "consequence": "One short AEOLUS session. Nothing changes in AEOLUS's files until you see the drafts."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "For example: retire one or both tests outright, as with the freight pass-through test.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "B",
  "context": "At 15:46 ET on 12/10 you told AEOLUS to tidy three exit tests. One is done (row 891). The other two could not be written as recommended: dropping the insurance non-renewal leg would leave only a catastrophe-loss test that is already met (71.9% against a 110% line), and a river-only Rhine test is the 'European low water ended' condition already recorded on 11/27. Each would fire the day it was written, which AEOLUS's charter forbids. The error was in AEOLUS's own recommendation and was caught before writing.",
  "conditions": [
    "Until you choose, both tests stay as they were, so neither channel's kill can fire on these legs.",
    "AEOLUS has given no new recommendation since it caught the error.",
    "The Rhine test has an older open note: no free freight-rate source exists for its second leg.",
    "If you answer in AEOLUS's window, your word there governs.",
    "No money, trade, position, score or gate moves under any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
