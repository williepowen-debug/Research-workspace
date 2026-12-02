# WQ-819 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "819",
  "queue_terms_sha256": "ab63a67771fea727acb293ab2d6ce20d04ac09a7be70bb95cf0215b8ae5f4fdb",
  "choices": [
    {
      "id": "A",
      "label": "Adopt FALCON's text",
      "meaning": "The comparison week's seven dates are frozen at the first qualifying read; both weeks' totals are read on the vendor's current figures at each read.",
      "consequence": "FALCON replaces one clause of its gate letter. The 35% bar, the two-day rule and the floor are unchanged. On the second of the two days the alarm is slightly easier to fire than with a frozen first-read number, because the vendor revises upward."
    },
    {
      "id": "B",
      "label": "Freeze the comparison week's total as first read",
      "meaning": "The comparison number never changes after the first qualifying read; the latest-figures rule applies to the current week only.",
      "consequence": "FALCON writes that instead. The comparison stops being like for like when the vendor revises the earlier week."
    },
    {
      "id": "C",
      "label": "Leave the letter as it is for now",
      "meaning": "No change until a reading comes near the bar.",
      "consequence": "The two sentences keep disagreeing; the conflict would be settled at the moment the alarm is close to firing."
    }
  ],
  "recommended_choice_id": "A",
  "context": "FALCON's Bab el-Mandeb tanker-traffic alarm (GATE-FALCON-001, leg 2) is watch-only: a fire is a research alert, never a trade. Its letter says the comparison week is frozen at the first qualifying read, and also says counts are read on the vendor's latest figures (your 10/14 rule, row 432). A revision to the comparison week between the two days makes those two sentences disagree. This week's lowest reading was 78.2% against a bar of 65%.",
  "conditions": [
    "The 35% bar is unchanged and still provisional: it was fitted to one past event.",
    "The direction of A's effect (slightly easier to fire on the second day) is PROME's reasoning from the vendor's upward revisions, not a measured case.",
    "Moves no position, card or other gate. No deadline; FALCON's next weekly grade is 12/09."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
