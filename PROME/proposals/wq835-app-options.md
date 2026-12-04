# WQ-835 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "835",
  "queue_terms_sha256": "d945764803907b606316e94ff3c8a2d36a365d12637b68bca5fb374742161c9f",
  "choices": [
    {
      "id": "A",
      "label": "Coastal strikes only",
      "meaning": "Only strikes on the Black Sea, Azov and Baltic coasts block the step-down, the geography already ruled for this channel's kill rule.",
      "consequence": "OSPREY's export-terminal score steps down from 5 to 4, dated 11/25."
    },
    {
      "id": "B",
      "label": "Inland pipeline strikes count too",
      "meaning": "A strike on an inland pump station also blocks the step-down.",
      "consequence": "The Kaleykino strike of 11/19 blocks it; the score stays 5."
    },
    {
      "id": "C",
      "label": "Decide nothing now",
      "meaning": "The question is carried to the next pair of export prints.",
      "consequence": "The score stays as it is; the rule stays silent on which strikes count."
    }
  ],
  "recommended_choice_id": "A",
  "context": "OSPREY's rule steps the score down when Russian seaborne crude exports reach 3.9 million barrels a day on two Bloomberg four-week prints in a row and no strike is logged on the channel for 14 days. The export half is met (3.9 and 3.92). The rule does not say which strikes count.",
  "conditions": [
    "The picture has moved against a lower score since 11/25: the next export print fell to 3.8 (published 12/02), and Ukraine says it hit an oil terminal at Temryuk on the Azov coast on 12/04 (only the attacker names the oil terminal; OSPREY settles that by 12/10).",
    "A records a step-down for a window that has already closed; what the score does next follows its own rule.",
    "The 3.92 figure was read at two news pages quoting Bloomberg, not at Bloomberg.",
    "A is OSPREY's own recommendation. No money and no trade."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
