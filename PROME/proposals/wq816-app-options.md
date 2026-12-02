# WQ-816 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "816",
  "queue_terms_sha256": "ced78addaf04f4babea6d20ddc30a89d945d202c8adf9e1714c3db8b1b18689c",
  "choices": [
    {
      "id": "A",
      "label": "Same rule as KRE",
      "meaning": "When QUBE and a research desk disagree on QQQ, TERRY builds the card from QUBE's read and shows the other read beside it. HENRY's published levels and its joint-decline rule stay HENRY's.",
      "consequence": "Cards on QQQ keep moving without a stop for you; you still see both reads and approve each card. First say on QQQ goes to a desk that has had no session yet."
    },
    {
      "id": "B",
      "label": "Unranked, you decide each time",
      "meaning": "Both reads go on the card with no ranking and no card is built until you pick. This is the interim state now.",
      "consequence": "Every QQQ disagreement stops for your choice. No desk gets precedence over HENRY on QQQ."
    }
  ],
  "recommended_choice_id": "A",
  "context": "For KRE you ruled that TERRY takes the instrument call from the KRE desk and shows both reads. For QQQ the builder carried that over, but it was not one of the three defaults you approved, and TERRY will not apply it without your own word because HENRY owns Nasdaq market structure. Until you rule, a QQQ disagreement is two unranked reads and you pick.",
  "conditions": [
    "HENRY has not yet answered whether it accepts.",
    "QUBE has had no session and has no record yet.",
    "Either way both reads are on the card and every card still needs your approval.",
    "Moves no position, card or gate. No deadline."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
