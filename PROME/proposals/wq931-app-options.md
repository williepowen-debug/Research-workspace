# WQ-931 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "931",
  "queue_terms_sha256": "0b002f535eed97d713c2e2521aa52c077a154d9ef7515be58a6db6ba900d7153",
  "choices": [
    {
      "id": "A",
      "label": "Confirm all four",
      "meaning": "Sections 10, 11, 13 and 14 of DAEDALUS's check standard become permanent.",
      "consequence": "The provisional label comes off. Nothing else changes: they bind today either way."
    },
    {
      "id": "B",
      "label": "Leave them provisional",
      "meaning": "The four stay marked provisional.",
      "consequence": "No change. They keep binding with the label on."
    },
    {
      "id": "C",
      "label": "Retire any you name",
      "meaning": "You name which of the four to remove.",
      "consequence": "The named rules come out of the standard. Add the section numbers as a condition on your answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You approved four of DAEDALUS's check-writing rules between 8/17 and 9/01, each to be confirmed after its first real use. All four have been in use for months and nobody recorded the confirmation. They are, in AGENTS/DAEDALUS/BLUEPRINTS/CHECK_STANDARD.md: section 10 (every new check says whether its author's own files are in scope), section 11 (no new register without a named reader), section 13 (a new mechanism's spec names what already exists that does the same job), section 14 (a claim that something is absent comes with a test showing the search could have found it). PROME recommends A: they have been applied since August and DAEDALUS's 12/12 check of the standard found no conflict among them. No date presses.",
  "conditions": [
    "PROME has not audited whether each rule has earned its keep, only that each is in use. If you want fewer rules, C is the place to say so."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
