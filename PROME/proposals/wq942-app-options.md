# WQ-942 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "942",
  "queue_terms_sha256": "1e1366c87b15ee1f1a952a2206a7eaa5f52ba6bc63d2f5e22c89cbc75a362350",
  "choices": [
    {
      "id": "A",
      "label": "Use both weekly reports",
      "meaning": "Grade the cover test on both reports each week, each against the report exactly seven days earlier (Monday with Monday, Wednesday with Wednesday).",
      "consequence": "The 300,000 line gets about twice as many chances to be met as in the weekly record it was set on."
    },
    {
      "id": "B",
      "label": "Use one report a week",
      "meaning": "Grade the cover test on the Monday-positions report only (the nearest to the old Tuesday), against the Monday before.",
      "consequence": "One chance a week, as before, but half the regulator's reports are ignored."
    }
  ],
  "recommended_choice_id": "A",
  "context": "One leg of LIQUID's dealer-positioning gate (GATE-LIQ-076) is met when speculators' short position in short-rate futures reaches 2,950,000 contracts, or when they cover more than 300,000 contracts in a single week. The line was written for one report a week, dated Tuesday. Since 12/16 the CFTC publishes two a week, with positions as of Monday and as of Wednesday (its release 9336-26 of 12/14, read by LIQUID at the source). A Tuesday report no longer exists, so the cover half cannot be graded as written. The 300,000 and 2,950,000 levels do not change under either option. PROME recommends A: it uses every report the regulator now gives and keeps the seven-day comparison the line was written for. LIQUID owns the line and asked the question without encoding anything; its boot check shows this leg as unknown until you answer. Needed by 12/29, LIQUID's next grade.",
  "conditions": [
    "Under A the 300,000 line gets about twice as many chances to be met as in the weekly record it was set on (LIQUID's own caution).",
    "Either way this week's two reports stay ungraded on the cover half, because no report sits seven days back. The first graded ones would be 12/21 against 12/14 and 12/23 against 12/16.",
    "Nothing turns on it today: the level is not near (minus 2,226,367 on 12/16) and the eight-day change was 133,693. The leg feeds a write-up, not a position.",
    "LIQUID asked the question without encoding anything, and withdrew an earlier wording of its own the same hour.",
    "BRENT's oil positioning gate reads the same reports but has no weekly-change test."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
