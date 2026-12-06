# WQ-854 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "854",
  "queue_terms_sha256": "e3e934573506ae4013889b4c4d449eec3874176a8f5af9adbf432002056c4cd4",
  "choices": [
    {
      "id": "A",
      "label": "The pass releases the latch",
      "meaning": "When the three-week test passes, gold's score returns to 4 even with gold under $4,050. The $4,050 rule drops it again only on a fresh fall through the line.",
      "consequence": "The $4,050 rule goes quiet until gold has first risen above $4,050 and fallen back, so the score could read 4 at any lower price."
    },
    {
      "id": "B",
      "label": "The $4,050 rule governs",
      "meaning": "While gold is under $4,050 with the real yield at 2.40% or more, the score stays 2 even if the three-week test passes.",
      "consequence": "Both rulings stay in force together. The score can understate a returning gold premium for as long as gold stays under the line."
    },
    {
      "id": "C",
      "label": "Something else of yours",
      "meaning": "You state how the two rules combine.",
      "consequence": "MIDAS encodes your wording before the 12/11 grade."
    }
  ],
  "recommended_choice_id": "B",
  "context": "Your $4,050 rule (WQ-763 B) holds gold's score at 2 while gold is under $4,050 with the 10-year real yield at 2.40% or more. Your latch ruling (WQ-768 B) says the drop stays until gold rises while real yields rise over three weekly intervals. Neither says what the score is if that test passes while gold is still under $4,050. MIDAS expects a pass on Friday 12/11.",
  "conditions": [
    "MIDAS made no recommendation; B is PROME's.",
    "MIDAS's 85 to 90% for a pass on 12/11 is its own unregistered estimate; the window then starts at the late-November low.",
    "MIDAS reads the three-week test from end point to end point, not as three rising weeks in a row; that reading is not part of this question.",
    "On Friday 12/04 vendor closes gold was $3,783.30 and the real yield 2.90%. These are vendor closes, not exchange settlements.",
    "Today the score is 2 under every option. No money, trade or position is involved; a gold score is not a trade signal."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
