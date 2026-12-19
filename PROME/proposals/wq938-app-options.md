# WQ-938 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "938",
  "queue_terms_sha256": "dd481b91532381224ea3e2ebf3eb389bae440bc84172409eebbc54f0d9c36ade",
  "choices": [
    {
      "id": "A",
      "label": "I use both",
      "meaning": "You use the Decisions app and you look at the levels page.",
      "consequence": "Both stay and PROME does the upkeep of both."
    },
    {
      "id": "B",
      "label": "Levels page only",
      "meaning": "You look at the levels page and do not use the Decisions app.",
      "consequence": "The app and its upkeep are retired. Answering by tap ends; PROME's chat would be the only place you rule."
    },
    {
      "id": "C",
      "label": "Decisions app only",
      "meaning": "You use the Decisions app and do not look at the levels page.",
      "consequence": "The levels page and its rebuilds are retired. The desks' level work behind it continues."
    },
    {
      "id": "D",
      "label": "Neither",
      "meaning": "You use neither.",
      "consequence": "Both are retired with their upkeep."
    }
  ],
  "recommended_choice_id": null,
  "context": "Two questions of fact only you can answer: do you use the Decisions app, and do you look at the levels page? A product you do not use is retired together with its upkeep; a product you use stays and PROME does its upkeep (the app's authored choices and conditions; a rendered look at the levels page before each publish). PROME makes no recommendation because this is a fact about what you use. On Sat 12/19 at 12:55 ET you asked PROME in chat to update this app so you could read the decisions here. PROME recorded those words on the row and wrote these cards. It has not treated them as a ruling on this row: they bear on the app half only, and the levels-page half is unanswered. Until you answer, both duties stay active. Either retirement is reversible on your word.",
  "conditions": [
    "Retiring the levels page ends that page, not the desks' level work behind it.",
    "Retiring the app would end answering decisions by tap; PROME's chat would remain the only place you rule."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
