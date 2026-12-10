# WQ-879 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "879",
  "queue_terms_sha256": "b4267c470a0cba7710cb889d04d2147db85aeb8dbcd93c5198e0349db70da5f6",
  "choices": [
    {
      "id": "A",
      "label": "Three more prints: December, January, February",
      "meaning": "The question closes only if CPI food at home rises less than 0.4% on the month, seasonally adjusted, in each of December, January and February, and no USDA forecast raises 2027 grocery prices citing input costs.",
      "consequence": "FERT watches three more monthly prints at the same 0.4% line. A print missed in a government shutdown pauses the count and never counts as a month under the line. Nothing closes before the February print is out."
    },
    {
      "id": "B",
      "label": "No closing window",
      "meaning": "The question stays open with no scheduled end.",
      "consequence": "FERT re-looks only when USDA cites input costs or a new fertilizer price shock appears. Nothing is dated and nothing closes on a schedule."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "You name a different window or line.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/10 you ruled (rows 665 B and 666 A) that the fertilizer-to-grocery-price question closes only if food at home rises less than 0.4% in each of November, December and January. November printed +0.65% (FERT's grade on 12/10 from BLS index levels), the second month at or above the line, so that window cannot close it. The ruled wording has FERT bring you a fresh window; nothing rolls forward by itself.",
  "conditions": [
    "FERT does not show fertilizer as the cause of November's rise; the rise was broad (produce, beef, processed food).",
    "FERT sees no investment implication in the print.",
    "The December print is due 2027-01-13 and depends on the government staying funded past 12/11.",
    "No money, trade, position, score or gate moves under any choice.",
    "FERT applies nothing until you rule."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
