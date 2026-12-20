# WQ-947 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "947",
  "queue_terms_sha256": "5f1305c05d6e96e9ffbd9859ce601a436594977321a52efa76e2b5d6e300ac12",
  "choices": [
    {
      "id": "A",
      "label": "An independent reader tests TERRY's passes",
      "meaning": "One read-only reader tests the last two weeks of TERRY's passes: did each cite a reason TERRY's rules allow, and how far would the odds have had to move to flip it.",
      "consequence": "You get the result in chat. Nothing changes at TERRY."
    },
    {
      "id": "B",
      "label": "I will question TERRY myself",
      "meaning": "You question TERRY in its own window.",
      "consequence": "PROME does nothing."
    },
    {
      "id": "C",
      "label": "Both, the reader first",
      "meaning": "Option A runs first, then you question TERRY with its results in hand.",
      "consequence": "You get the reader's result in chat before you talk to TERRY. Nothing changes at TERRY."
    },
    {
      "id": "D",
      "label": "Drop it",
      "meaning": "The 12/16 summary answered the question.",
      "consequence": "No further work. The summary stays on file."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 12/16 at 14:35 ET you asked: \"How does TERRY decide what is worth a trade or not? I think I would like to investigate that and decide if we agree with how it is set up currently\". PROME answered in chat that day and kept the answer at PROME/reports/2026-12-16_how-terry-decides/NOTE.md. It offered two next steps and neither has started. What the summary found, untested: TERRY's verdict is only as good as the odds desks feed it, and most are unscored; options priced near fair nearly always come out as a pass; the green-day and red-day rule blocked two ideas on 12/16. PROME recommends A: it puts evidence in front of you before any rule is discussed, costs one read-only reader and changes nothing at TERRY; C can follow if the result raises questions.",
  "conditions": [
    "There is no track record yet: as of 12/16, 23 forecasts with locked odds, most not due, and the priced-pass rule was five days old. A look-back can show whether TERRY followed its rules, not whether the rules make money.",
    "No option changes a TERRY rule. A change would be its own row and yours to rule."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
