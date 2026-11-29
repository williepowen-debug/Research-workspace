# WQ-760 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "760",
  "queue_terms_sha256": "fc2bfb6a297499f3f9edad824544005cbc331c1b39dcbbfc2666c175b830925e",
  "choices": [
    {
      "id": "A",
      "label": "Start RED now",
      "meaning": "RED starts arguing the other side of the Florida flood reading now, from the existing synthesis, and is told which corrections have not been re-read.",
      "consequence": "RED works from a base that still has uncorrected first findings. PROME launches one RED session. Its conclusions come back to you; nothing else changes."
    },
    {
      "id": "B",
      "label": "Re-read first, then start RED",
      "meaning": "PROME re-reads the corrections against the desks' returns on Monday 11/30, after CORAL, HOMER and REGINALD report, then RED starts on the corrected base, Tuesday at the latest.",
      "consequence": "A one to two day wait. RED argues against the fleet's current reading, not the first draft of it. This is what the 11/23 ruling set as the order."
    },
    {
      "id": "C",
      "label": "Keep RED held",
      "meaning": "RED stays off the Florida flood thread until you say otherwise.",
      "consequence": "No review-desk challenge to the flood reading. PROME asks again only on a federal declaration for the river counties or your word."
    }
  ],
  "recommended_choice_id": "B",
  "context": "On 11/23 you held RED off the Florida flood thread until the five desks' first findings were corrected and re-read, and told PROME to ask again on 11/30, or earlier if flooding became widespread. The St. Johns River is now above its record at DeLand (6.38 ft against 6.33) and Sanford (9.04 ft against 8.96), Weather Service gauges at 23:30 ET 11/28, provisional. The fleet's reading today is that no transmission to banks or securitized property debt is measured yet.",
  "conditions": [
    "$0. No trade.",
    "PROME has not yet done the re-read of the corrections against the desks' returns.",
    "Federal declaration coverage for the river counties was not re-read.",
    "Gauge readings are provisional.",
    "RED's own tests of the reading are the January bank filings, so a short wait loses little."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
