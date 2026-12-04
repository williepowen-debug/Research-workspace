# WQ-839 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "839",
  "queue_terms_sha256": "447b71c6fad6f3f43a6d6ef3627786b17a7ba274a9c0e55e7cc1d80920f0ac73",
  "choices": [
    {
      "id": "A",
      "label": "March for both legs",
      "meaning": "The ratio is measured on March gold and March silver, and the pair rolls whenever silver's busiest month rolls.",
      "consequence": "The 85, 90 and 95 lines keep their meaning (within 0.005 points of the December pair on average). The ratio is read after the close only, because March gold trades thinly."
    },
    {
      "id": "B",
      "label": "February for both legs",
      "meaning": "The ratio is measured on February gold and February silver.",
      "consequence": "Tracks the December pair as closely and matches the gold rule's contract, but February is not silver's busy month."
    },
    {
      "id": "C",
      "label": "Each metal's busiest month",
      "meaning": "February gold against March silver.",
      "consequence": "Both legs are liquid, but the reading sits about 0.31 points lower and MIDAS's same-month check is dropped, which changes how the rule works."
    }
  ],
  "recommended_choice_id": "A",
  "context": "MIDAS scores the gold-to-silver price ratio against three lines (85, 90, 95) on the December contracts, which stop trading in late December. Gold's busiest contract is now February and silver's is March. The 11/29 ruling (WQ-769) set the contract for the $4,050 gold rule only.",
  "conditions": [
    "March gold trades thinly (103 to 506 contracts a day); its settled close is good, its intraday prices go stale.",
    "Under A the desk uses two gold contracts: February for the $4,050 rule and March for the ratio.",
    "The exact last trading day of the December contracts is not confirmed; MIDAS keeps both legs on December until ruled.",
    "No level, line or score changes under A or B. No money and no trade."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
