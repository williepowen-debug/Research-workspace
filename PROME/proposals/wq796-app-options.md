# WQ-796 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "796",
  "queue_terms_sha256": "5825b78637530e6c09214d4cb999255ec36af960256605d68e05ce91eab5bcd8",
  "choices": [
    {
      "id": "A",
      "label": "Daily close on both sides",
      "meaning": "Each day's curve reading for this check is the vendor's daily close, the same kind of number as the baseline you ruled under 795 A. The settlement-window reading is noted beside it as context; if the two disagree, the daily close decides. This is BRENT's text, already in its file since 16:52 ET, and its recommendation.",
      "consequence": "Like is compared with like. The check can be answered on most days, so it refuses less often than the version you were told about at 16:52 ET. Each day's reading is only confirmed the next day, when the vendor's bar can be checked for replacement."
    },
    {
      "id": "B",
      "label": "Settlement-window reading only",
      "meaning": "Each day's reading must come from the two-minute settlement window, as BRENT first wrote it at 16:51 ET and as PROME described it to you. BRENT reverts its 16:52 ET change.",
      "consequence": "Stricter: the check refuses on every day the far month does not trade in the window, which is most days on the current contract pair. It also compares a window reading with a daily-close baseline, two different kinds of number."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Second half of 795. You ruled which baseline BRENT's refuse-only curve check uses. PROME then pointed out to BRENT that the baseline is a daily close while each day's reading came from the settlement window, and BRENT changed the rule's text to use the daily close for both. That changes when the check refuses, so it is yours.",
  "conditions": [
    "PROME told you at 16:52 ET that on a day the curve cannot be measured the pair does not count. Under A far fewer days are unmeasurable, so that sentence means less than it did.",
    "The vendor's daily bars are the weaker data: its 11/30 bars repeated the 11/27 volumes. A relies on BRENT's next-day check to catch a replaced bar.",
    "It matters little today: nothing is armed, a tracker reading never opens the gate alone, no operator has stated a capacity loss, and any new position still needs your approval.",
    "This is the third edit to this rule today, and no independent reader has read the second or third."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
