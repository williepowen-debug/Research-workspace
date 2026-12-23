# WQ-962 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "962",
  "queue_terms_sha256": "52b39355f2f7ef9d43d411ab2bd9049ecc9f2364f8fa662b739aae21e1d7970a",
  "choices": [
    {
      "id": "A",
      "label": "Date it: first business day after the registered turn dates",
      "meaning": "The turn has passed at the first business day after the turn's dates already registered for LIQUID's funding gate. For this year-end the first reading that can start a facility review is Wed 2027-01-06, after both of the day's operations, if the total is still above $50B.",
      "consequence": "A total above $50B on 1/04 or 1/05 is not a review. If real strain starts on 1/04, the review begins up to two business days later. The same reading applies at later month-ends."
    },
    {
      "id": "B",
      "label": "Leave it undated",
      "meaning": "No change to the charter words.",
      "consequence": "LIQUID brings any reading above $50B on 1/04 or 1/05 to Will with the ambiguity stated, and the question is settled then, under time pressure."
    }
  ],
  "recommended_choice_id": "A",
  "context": "LIQUID's charter calls a funding review when use of the Fed's standing repo facility is above $50B and has not come back down once the month-end or quarter-end turn has passed. The words carry no date. A review puts an unfilled order on hold and leaves KREW's odds on with a caution. Last year-end: $74.6B on 12/31/2025, $22.8B on 1/02, $0.02B on 1/05 (LIQUID's read of FRED RPONTTLD).",
  "conditions": [
    "The $50B level, the instrument and the consequence do not change under A. LIQUID has doubt on the operator: A dates an undated persistence test and borrows a calendar registered for a different gate.",
    "Under either choice an official emergency announcement is acted on at once.",
    "PROME reads facility use and the official pages itself on 12/30, 12/31 and 1/04 in any session Will opens; no unattended run exists.",
    "No money and no position depends on it today. The past figures are LIQUID's; PROME read the charter line and the calendar file."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
