# WQ-777 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "777",
  "queue_terms_sha256": "fa9387da869edee5f461e4243bc842e82a14d49e9470d552b12b3ef9527d681c",
  "choices": [
    {
      "id": "A",
      "label": "Yes, PROME launches CREED when the print is out",
      "meaning": "PROME starts one bounded CREED session once Trepp publishes its November office delinquency figure (about 12/01 to 12/03). CREED grades its own forecast, reads its warning line and sends TERRY a tradeability note.",
      "consequence": "One Opus session. No money and no trade. You get the result in PROME's chat the same day."
    },
    {
      "id": "B",
      "label": "I will open CREED myself",
      "meaning": "You launch CREED in its own window when you want it; PROME does not.",
      "consequence": "The print is read whenever you open the desk; PROME reminds you once when the figure is published."
    },
    {
      "id": "C",
      "label": "Not this month",
      "meaning": "CREED is not launched for this print.",
      "consequence": "CREED's forecast is graded late, at its next session; the office figure is not read by its owner this week."
    }
  ],
  "recommended_choice_id": "A",
  "context": "CREED, the commercial real estate desk, launches only on your explicit word (outside the Florida flood thread). It has a forecast on Trepp's November office delinquency print (60% that it is above 12.40%) and asked to be woken for it. Last night its re-default trigger fired and you raised its score (WQ-775 A).",
  "conditions": [
    "The publication day is not fixed: about 12/01 to 12/03.",
    "A print above the line shows office loans held in bonds getting later; it does not show stress reaching banks.",
    "The 12.40% line is CREED's own figure, not checked by PROME at CREED's file today."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
