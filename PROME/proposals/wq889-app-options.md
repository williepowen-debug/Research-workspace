# WQ-889 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "889",
  "queue_terms_sha256": "326de39c50ab82c6035c3f16dade1915438350e40d0286b3a3a777b74ac52c1d",
  "choices": [
    {
      "id": "A",
      "label": "The card tool enforces the label",
      "meaning": "Before a card goes out, WALTER's card tool refuses any figure sourced only to a search summary that is not labelled \"reported, page not read\".",
      "consequence": "WALTER either opens the article and checks the figure or adds the label. Some cards go out a few minutes later or with more hedged wording. It is one more check in WALTER's tool, not a new rule for the desks."
    },
    {
      "id": "B",
      "label": "Leave it as WALTER's own discipline",
      "meaning": "The 11/29 rule stays as it is, enforced by WALTER remembering to apply it.",
      "consequence": "Nothing is built. An unlabelled summary figure can still reach a card and be corrected afterwards, as happened with card SIG-W-20261210-005."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "For example: revisit in a month if the weekly correction rate stops falling.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "A news search returns a short summary of each article. Sometimes a figure from a summary reaches a WALTER card stated as fact though nobody opened the article, and some of those figures turn out wrong. Since 11/29 such a claim must say \"reported, page not read\", but only WALTER's memory enforces it. WALTER recommends, mildly, that its card tool enforce the label, and PROME agrees, mildly.",
  "conditions": [
    "WALTER's own weekly count has corrections falling: 16.5%, 14.1%, 11.9%, then 7.4% of cards last week. The figures are WALTER's and PROME has not checked them.",
    "Today's correction of card SIG-W-20261209-016 (the Nscale termination line) was this miss: a search summary named a filing nobody had reopened.",
    "Who builds and tests the check is not stated. It would live in WALTER's own card tool.",
    "Your word of 10/31: a new checker needs a concrete recurring miss and your word.",
    "No deadline. No money, trade, position, score or gate moves under any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
