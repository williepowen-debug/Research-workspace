# WQ-793 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "793",
  "queue_terms_sha256": "3356acfd500899feed013af8bfd3057803dc27acfee471da8e7d57b16de76069",
  "choices": [
    {
      "id": "A",
      "label": "One session at the print",
      "meaning": "PROME launches ONE bounded CREED session on the day Trepp's November special-servicing print publishes (about mid-December): read it against PRED-CREED-002 and CREED-T-01b, write the 792 A sentence, send TERRY a tradeability note.",
      "consequence": "The sentence waits until about mid-December. Nothing reads it before the December delinquency print, about early January."
    },
    {
      "id": "B",
      "label": "Also a short session today",
      "meaning": "A, and also a short CREED session today whose only task is to write the 792 A sentence.",
      "consequence": "One more process on a desktop that is short of memory today."
    },
    {
      "id": "C",
      "label": "No launch from PROME",
      "meaning": "The sentence is written whenever you next open CREED yourself.",
      "consequence": "The mid-December print is read only if you open CREED for it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CREED opens only on your word, and its session of 12/01 had ended before you ruled 792 A, so the one sentence is not yet written into its trigger's row. CREED's next dated event is Trepp's November special-servicing print, about mid-December.",
  "conditions": [
    "Not a standing launch grant under any option; under A the launch waits for publication.",
    "CREED's own odds that the November print resolves PRED-CREED-002 true are about 5% (office special servicing 16.60 in October against a line of 18.00).",
    "Whether a December print (about mid-January) may count toward that prediction's 12/31 deadline is undecided by CREED and may come to you.",
    "No trade, no spend."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
