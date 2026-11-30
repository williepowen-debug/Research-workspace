# WQ-769 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "769",
  "queue_terms_sha256": "4512c4f4c7393fc398b988bae8f0a3354d5d72fe7641de65bdb9d957c935cfc8",
  "choices": [
    {
      "id": "A",
      "label": "Follow the most-traded month",
      "meaning": "The rule moves to whichever gold contract leads trading volume, with the same $4,050 and 2.40% levels, no later than December gold's last trading day.",
      "consequence": "No new number. February gold trades about $28.90 (0.79%) above December, so the rule is slightly harder to meet after the switch from the roll alone."
    },
    {
      "id": "B",
      "label": "Fixed switch to February on a named date",
      "meaning": "The rule moves to February gold on a date you name.",
      "consequence": "Simple and predictable; needs a date, and ignores where trading actually is."
    },
    {
      "id": "C",
      "label": "Adjust the level for the gap",
      "meaning": "The $4,050 level is moved by the price gap between the contracts.",
      "consequence": "Changes a level you set. MIDAS does not recommend it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The $4,050 gold rule is written on December gold (GCZ26), which stops trading in late December (about 12/29 on CME's standard rule; not confirmed at CME, which refuses this machine). February has led trading volume since 11/25. MIDAS recommends A and suggests deciding it with the gold/silver pair question on 12/11.",
  "conditions": [
    "Deadline: before December gold's last trading day, about 12/29.",
    "PROME recommends settling it together with the gold/silver pair on 12/11 (DOCKET L1303).",
    "$0. No trade. A gold score is not a trade signal and says nothing about your GLD shares.",
    "MIDAS's figures were not recomputed by PROME.",
    "The two price sources (the vendor bar and Hammerstone) may share one data feed, so they are weaker proof than the exchange's own record."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
