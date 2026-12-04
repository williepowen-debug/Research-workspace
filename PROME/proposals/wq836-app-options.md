# WQ-836 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "836",
  "queue_terms_sha256": "8b497dda60cc404cae604e1516ccbdc391c0b74f92c83b9e58ec6cc4337de231",
  "choices": [
    {
      "id": "A",
      "label": "Keep Bloomberg, write down how relays count",
      "meaning": "A print counts when read at one news page that quotes it with its period, two pages when they disagree. If no page is found 14 days after a print, it is reported unreadable and never counts as met or not met.",
      "consequence": "No level and no instrument changes. OSPREY writes the practice into its rule."
    },
    {
      "id": "B",
      "label": "Add a fallback source",
      "meaning": "When Bloomberg is unreadable, a second source is used (ship-tracking figures through Reuters, or a research group's monthly port loadings).",
      "consequence": "Levels set on Bloomberg do not transfer to the fallback; OSPREY proposes fallback levels."
    },
    {
      "id": "C",
      "label": "Replace the source for every export rule",
      "meaning": "A readable source replaces Bloomberg in both rules.",
      "consequence": "The largest change: every level is re-derived."
    },
    {
      "id": "D",
      "label": "Do nothing",
      "meaning": "The rules keep naming Bloomberg with no written reading practice.",
      "consequence": "Each print keeps depending on which free page quotes it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Two of OSPREY's export-terminal rules name Bloomberg's four-week average of Russian seaborne crude. Bloomberg's page refuses this machine, so every reading since 9/15 has come through free news pages that quote it.",
  "conditions": [
    "Under A the rule still rests on free relays and one-decimal rounding; a level sitting exactly at the line (3.9) can still be decided by rounding.",
    "OSPREY reads A as neutral in direction.",
    "It cost a week on the latest print."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
