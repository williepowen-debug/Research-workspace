# WQ-795 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "795",
  "queue_terms_sha256": "f2a8f32648cdabb2a55c91d4f3840d87dd0b14101859a147e9edf0824b62ff0c",
  "choices": [
    {
      "id": "A",
      "label": "Each event gets its own baseline",
      "meaning": "For each new supply event BRENT records a fresh baseline for the Brent curve's steepness (front month minus the month two out), taken from the vendor's daily close of the last full trading session before the event, checked against the next day's bar for a replaced bar, and written into BRENT's registry when the event is first logged. For the 11/28 Saudi episode that is 11/25: +4.61. This is BRENT's recommendation.",
      "consequence": "The check compares like with like for each event. For the current episode the baseline is lower than the September one, so the check refuses less often."
    },
    {
      "id": "B",
      "label": "Keep the one September baseline",
      "meaning": "Every event is compared with the 9/10 baseline recorded for the September pipeline event: +5.76 on today's contract pair.",
      "consequence": "Stricter for the current episode, but it compares today's curve with a different event eleven weeks ago, which is not what the rule's words (pre-event) say."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BRENT's frame-breaker gate (the only route to a new energy position) has a refuse-only check: when a tanker-tracker reading is used to back up an operator's statement of lost capacity, the pair does not count unless the Brent curve has steepened past its pre-event baseline. The rule never said which baseline a new event uses. Found by the 12/01 audit of BRENT's files.",
  "conditions": [
    "Either way the baseline is the vendor's daily close, not an exchange settlement (the rule's words say settle; the exchanges' own pages are not read by the fleet). Choosing A or B also accepts that stand-in.",
    "The vendor's bars are weak evidence: its 11/30 daily bars repeat the 11/27 volumes exactly, and the far month often does not trade in the settlement window, so today's reading (+4.97 on 12/01) mixes minutes and is not a valid reading.",
    "It matters little today: nothing is armed, a tracker reading can never open the gate alone (your 9/22 ruling), and no operator has stated a capacity loss.",
    "No level of the gate itself moves, no trade, no spend."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
