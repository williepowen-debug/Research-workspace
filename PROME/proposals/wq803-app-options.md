# WQ-803 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "803",
  "queue_terms_sha256": "e11f254a87b4d62965bf169f21f70a6b5cae1823b411681b1df8774f8ecc5c37",
  "choices": [
    {
      "id": "A",
      "label": "Add DAEDALUS's sentence",
      "meaning": "\"Feeds proposals\" is met when the desk's trade file demonstrably feeds TERRY's construction: a setup built from it, or a NO TRADE decision that names it. Whether a card reaches Will is not a desk leg.",
      "consequence": "CRUISE and FLG keep level 4 and can rise to high confidence at their next confirm-read. DAEDALUS edits its ladder line."
    },
    {
      "id": "B",
      "label": "Add it narrower",
      "meaning": "Only a setup TERRY actually built from the desk's file counts; a NO TRADE decision does not.",
      "consequence": "DAEDALUS re-checks CRUISE and FLG against the narrower test; either may return to level 3."
    },
    {
      "id": "C",
      "label": "Decline",
      "meaning": "The test stays that a proposal reached Will.",
      "consequence": "CRUISE and FLG return to level 3; DAEDALUS re-cuts both rows the same day."
    }
  ],
  "recommended_choice_id": "A",
  "context": "DAEDALUS's maturity ladder is descriptive: it moves no money, routing or authority. Will ratified the level-4 wording under WQ-358 and WQ-375. DAEDALUS applied this reading on 11/18 and two grades rest on it at medium confidence.",
  "conditions": [
    "It is DAEDALUS's reading of Will's rule, not his words.",
    "It lowers the bar from a proposal reaching Will to TERRY using the file, which makes level 4 easier to reach.",
    "Under B, which of the two grades rests on a built setup is not known to PROME.",
    "No trade, no spend, no deadline."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
