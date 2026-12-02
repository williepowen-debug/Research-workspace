# WQ-807 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "807",
  "queue_terms_sha256": "181d37c7d9c09741c51175f9b7ddfba5aceb89c6783e370217f72e173ad305bc",
  "choices": [
    {
      "id": "A",
      "label": "Adopt the draft",
      "meaning": "OTTO replaces the three-part rule with one retirement test per forward claim, as drafted. PROME recommends A with two conditions: an independent read before it is encoded, and a repair so the whole-thesis retirement does not depend on a one-time forecast.",
      "consequence": "OTTO encodes only after the read and the repair. Nothing is retired today; the four confirmed frauds stay on the record."
    },
    {
      "id": "B",
      "label": "Adopt, with a different start for the 18 months",
      "meaning": "As A, but the 18-month clock starts from a date Will names instead of the last confirmed case (MFS, 2/26/2026).",
      "consequence": "The first test's date moves with the start Will names."
    },
    {
      "id": "C",
      "label": "Keep the old rule",
      "meaning": "The old rule stays, with a statement that the thesis has no break condition until a dated rewrite.",
      "consequence": "The forecast stays impossible to retire, which is the defect three reviewers found."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The live rule needs 2022 loan losses to stay under 25%; they crossed in July 2026 and cannot go back, so the rule cannot fire. Every number in the draft is already on OTTO's record.",
  "conditions": [
    "PROME's finding: the second test is a single forecast dated 12/31. If it confirms (OTTO says 70%), it can never fail later, and the whole-thesis retirement becomes unfireable again unless the wording is repaired.",
    "Only OTTO has checked the draft; no independent read yet.",
    "The 18-month start at the last confirmed case is OTTO's reading; the old rule named no start."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
