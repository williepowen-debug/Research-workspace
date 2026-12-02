# WQ-814 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "814",
  "queue_terms_sha256": "052c65d6fb4195d0bee0818a9d3f8411c7180c527430b3495842de9d8ac099c9",
  "choices": [
    {
      "id": "A",
      "label": "Two consecutive sessions, and the spread must be rising",
      "meaning": "BOND's score goes up only when the junk-bond spread sits in the 338 to 363 band for two consecutive sessions with the VIX under 20 AND the spread is rising into the band.",
      "consequence": "No upgrade now: the spread is falling (377 on 11/25 to 351 on 12/1). The score stays 2. BOND records that the 10/29 rule as written would have scored 3."
    },
    {
      "id": "B",
      "label": "Count qualifying sessions in total",
      "meaning": "Any two sessions in the band with the VIX under 20 since 10/29 raise the score, whether or not they are back to back and whichever way the spread is moving.",
      "consequence": "The score goes to 3 now (10/30 and 12/1 qualify) and BOND's composite from 18 to 19 of 35, while BOND's own read is that credit is recovering, not warning."
    },
    {
      "id": "C",
      "label": "Retire the 10/29 rule",
      "meaning": "The two-session rule is dropped. The score moves only on the row's own red line.",
      "consequence": "No upgrade now. The row has no persistence test until BOND proposes another."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BOND scores junk-bond stress running ahead of stock-market fear (VX-BND-07, 2 of 5). On 10/29 it wrote itself an upgrade rule that Will never ruled on and that sets no counting convention. As written it raises the score to 3 on either reading: already if sessions are counted in total, at the 12/2 figure (published about 12/3) if they must be consecutive. BOND holds the score at 2 until Will rules.",
  "conditions": [
    "Choosing A or C changes a rule at the moment it would have fired. PROME recommends A anyway: the 10/29 rule was a stopgap, never ruled, never applied, and names no direction; BOND records that it would have scored 3.",
    "The score moves no position, card or gate. No deadline.",
    "BOND's own count of qualifying sessions was wrong from 11/5 to 11/29 (one; four qualify on the official series). The spread and VIX figures are BOND's reads of the FRED mirrors, not re-pulled by PROME; the VIX close is VIOLET's; the 12/2 spread is not yet published.",
    "The band (338 to 363) and the row's two threshold lines are also desk-written and never ruled."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
