# WQ-888 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "888",
  "queue_terms_sha256": "5d6cf7574d562b4d57c556c5c76c961b8ec7915093143915b57a5ea14159d1c5",
  "choices": [
    {
      "id": "A",
      "label": "Register at 45% with two added lines",
      "meaning": "YURI adds two one-line clarifications to the forecast wording, then PROME registers it at 45%. Line one: routine Baltic Fleet news (a new ship joining, a rotation) counts only if the text itself says it reinforces the region. Line two: each YURI session's logged search counts as coverage for the days it read, so a search that cannot be paged back at the end does not leave the forecast ungraded.",
      "consequence": "The forecast is scored after 31 March 2027. The two lines remove one way the grade could be argued and one way it could end with no grade. The clock starts when the row is committed."
    },
    {
      "id": "B",
      "label": "Register at 45% exactly as written",
      "meaning": "PROME registers YURI's wording as it stands today.",
      "consequence": "Scored after 31 March 2027. A routine fleet announcement could leave the grade open to argument, and a search limit on the Telegram pages could leave it ungraded."
    },
    {
      "id": "C",
      "label": "Do not register",
      "meaning": "The Kaliningrad view stays in YURI's file as an unscored outlook.",
      "consequence": "Nothing is graded. YURI's 45% is not tested against what happens."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Putin said on 10 December 2026 that he has ordered Kaliningrad's defence reinforced, naming no weapon or unit. YURI proposes a forecast (YUR-011): by 31 March 2027, will a Russian official channel name a specific weapon system or military unit as new reinforcement for Kaliningrad? YURI reads five fixed official channels and puts the odds at 45%. An earlier, looser version at 55% is withdrawn after CATO's review. It is a forecast about what Russia says in public, never about whether anything was deployed.",
  "conditions": [
    "A NO would mean nothing qualifying was published on the five channels, never that Russia did not deploy.",
    "Statements made before registration do not count, and the Defence Ministry's yearly meeting with Putin usually falls in the second half of December, so a delay past about 14 December could let the likeliest hit fall outside the forecast.",
    "YURI grades its own forecast; the evidence note carries the quote, link and date.",
    "PROME has not checked that the five channels can be read from this machine; that is YURI's report.",
    "No money, position, score or gate moves under any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
