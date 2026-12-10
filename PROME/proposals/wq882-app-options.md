# WQ-882 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "882",
  "queue_terms_sha256": "445676f76f4186b32dc381d1a6ff073e56652eb07191c04a8b92876c5f53ea8f",
  "choices": [
    {
      "id": "A",
      "label": "Grade it NO-VERDICT",
      "meaning": "The forecast's named source is unreachable, so AEO-18 is recorded as NO-VERDICT and scores nothing either way.",
      "consequence": "AEOLUS records NO-VERDICT on 12/11 with the reason. The forecast is disclosed as excluded from its performance summaries. Nothing else moves."
    },
    {
      "id": "B",
      "label": "Let MWD's press release stand in",
      "meaning": "MWD's own 12/09 press release replaces the meeting-records system as the source for this one forecast.",
      "consequence": "AEOLUS grades hit or miss on the release's wording, which says the board agreed to contribute water contingent on conditions and does not say 'authority to execute'. The grade scores at 50%."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "For example: hold to the 12/18 backstop and name another official MWD record now, before anyone reads it.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "AEOLUS forecast at 50% (registered 11/24 on your ruling) that MWD's board would approve the Lower Basin implementing agreements at its 12/08 meeting with authority to execute at least one. The forecast grades on MWD's meeting-records system (Legistar). On 12/10 that site returned a block page, which closes it to automation under your site rule. MWD's press release of 12/09 says the board agreed to contribute 818,000 acre-feet over 2027 and 2028, contingent on conditions in the Lower Basin agreement.",
  "conditions": [
    "Neither A nor B is the forecast as written: its NO-VERDICT branch is for a meeting not held or no action recorded, and needs a dated search of the same blocked site.",
    "AEOLUS has already read the press release, so B picks a source after its content is known.",
    "A forgoes a grade that might have come out as a hit.",
    "The grade is due 12/11; the forecast's own backstop date is 12/18.",
    "No money, trade, position, score or band moves under any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
