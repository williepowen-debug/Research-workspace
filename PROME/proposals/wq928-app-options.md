# WQ-928 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "928",
  "queue_terms_sha256": "589ebff3271627dcd2ff75dd021d1322abb47d2fb0a181eff3c218967bb6fb01",
  "choices": [
    {
      "id": "A",
      "label": "Adopt the draft",
      "meaning": "Shelve the ESPN half if Disney's fiscal 2027 (to about 10/02/2027) ends with the expiring contracts renewed, no outage of a week or more at Charter, Comcast, YouTube TV, DirecTV or EchoStar, ESPN still in their basic packages, and Sports guidance intact.",
      "consequence": "The ESPN half stays under watch to about 10/02/2027, then is shelved if all four conditions hold."
    },
    {
      "id": "B",
      "label": "Shelve earlier",
      "meaning": "The same conditions, tested at Disney's August 2027 report instead of the fiscal year-end.",
      "consequence": "The test ends at the August 2027 report instead of the fiscal year-end. Contracts that expire late in the fiscal year would not have been tested yet."
    },
    {
      "id": "C",
      "label": "Leave it open for now",
      "meaning": "No shelving rule is written.",
      "consequence": "The ESPN half could stay open with nothing that ends it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your ruling on row 927 B set what would ESCALATE the ESPN half of the Disney thesis (ESPN dark for a week or more at one of five named distributors, or moved out of a basic package) and said the two halves close on their own. It did not say what SHELVES the ESPN half, so today it could stay open forever. PROME recommends A: Disney says the contracts expire in fiscal 2027 and names none, so the fiscal year-end is the first date by which the test has certainly been run. Needed by 2/01/2027. Record of row 927: PROME/proposals/2026-12-16_wq926-wq927-RULED.md.",
  "conditions": [
    "This governs research effort, not a trade.",
    "Which contracts expire is not public, so an early renewal could go unseen. The outage condition is the part that can be observed."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
