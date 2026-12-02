# WQ-818 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "818",
  "queue_terms_sha256": "ee2388da9adc8adb797dec7a14457b57ddf836015467d769fb0113445f58d5e0",
  "choices": [
    {
      "id": "A",
      "label": "Move the band once, to 335 to 360",
      "meaning": "The band is corrected to 75 to 100 above the actual 2026 low of 260 and then stays fixed.",
      "consequence": "No past grade changes. The band's edges are set by your word. If the spread makes another new low, or when 2027 starts, the band does not move without a new ruling."
    },
    {
      "id": "B",
      "label": "Leave it at 338 to 363",
      "meaning": "No change until the band as a whole comes up for a ruling.",
      "consequence": "The band stays built on a low that is no longer the low. A reading between the two versions would force the correction at the moment it matters."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The band behind BOND's credit-ahead-of-stocks score was set on 7/1 as 75 to 100 basis points above the year's lowest junk-bond spread, then 263. The low became 260 on 8/28 and the band was never moved. All four qualifying sessions sit inside both versions.",
  "conditions": [
    "A sets the band's edges by your word for the first time; the idea behind the band (75 to 100 above the year's low) is still BOND's own, untested, and is not ratified by A.",
    "The 260 low is BOND's read of the official series, not re-pulled by PROME; the band's 7/1 origin was verified at BOND's commit.",
    "Moves no position, card or gate. No deadline."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
