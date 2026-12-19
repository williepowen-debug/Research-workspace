# WQ-936 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "936",
  "queue_terms_sha256": "6eb322b8f8b8cc42fde941713be2123ee8fd24c510460fd93182c7234f00e2ae",
  "choices": [
    {
      "id": "A",
      "label": "Consecutive weeks",
      "meaning": "Five weekly prints in a row at or below 185,000. Any print above 185,000 sets the count back to zero.",
      "consequence": "Count today: 1 of 5. Earliest the rule can fire: 1/14/2027. This is the hardest version to meet."
    },
    {
      "id": "B",
      "label": "Running total, never resets",
      "meaning": "Five prints at or below 185,000 in total, however many higher prints fall between them.",
      "consequence": "Count today: 2 of 5. Earliest the rule can fire: 1/07/2027."
    },
    {
      "id": "C",
      "label": "Five of any eight",
      "meaning": "Five prints at or below 185,000 inside any eight weekly prints.",
      "consequence": "Count today: 2 of 5. Earliest the rule can fire: 1/07/2027."
    }
  ],
  "recommended_choice_id": "A",
  "context": "LABOR's Kill B is the rule that says its bearish labor view is wrong: new jobless claims at or below 185,000 for five clean sessions. If it fires, LABOR retires the rest of its bearish labor case and asks TERRY to re-grade. LABOR holds no position. The rule does not say whether the five weeks must be consecutive. Prints so far: 181,000 (12/03), 193,000 (12/10, since revised to 195,000), 181,000 (12/17). The March text said five or more consecutive clean sessions plus a layoff-notice condition; a nightly automatic commit on 3/26 shortened it and dropped both, and LABOR found no ruling behind that (searched, not proven absent). LABOR and PROME both recommend A: it restores the word the desk first wrote, it matches how LABOR's other weekly counts reset, and it is the hardest to meet, which suits a rule that ends a thesis. The next print is Thu 12/24 at 08:30 ET. With no answer LABOR carries both counts and installs nothing.",
  "conditions": [
    "\"Clean\" in the March text meant a week not distorted by a filing disruption, and this week may be distorted: Texas filings ran about 4,400 short against a 4,000 margin (cause not attributed; the usual post-Thanksgiving drop also covers it). LABOR committed before the print to counting a low reading with a caveat, so it counts it. Read strictly, this week would not count: A would be 0 of 5, B and C 1 of 5.",
    "The March version also required a layoff-notice (WARN) condition. LABOR recommends leaving it out because nothing it runs counts those notices today. Leaving it out makes every option easier to meet than the March version.",
    "No option can fire before 1/07/2027. A ruling before the 12/24 print keeps the record simple."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
