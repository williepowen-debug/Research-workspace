# WQ-846 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "846",
  "queue_terms_sha256": "de1d2f1cb96592c022fd09467068eeec1d942384f233615a794705e3036dd57c",
  "choices": [
    {
      "id": "A",
      "label": "Build it",
      "meaning": "One new option on PROME's paged reader that opens a single named section.",
      "consequence": "A pickup can read one heading without paging from the top. Mandatory whole reads at boot stay whole."
    },
    {
      "id": "B",
      "label": "Leave it",
      "meaning": "The reader stays as it is.",
      "consequence": "A pickup keeps re-reading four whole files."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked on 11/23 for this to be added to the 12/07 list. The paged reader can only read a document from its first line.",
  "conditions": [
    "A section read must never count as a completed mandatory read.",
    "Not built or costed beyond the description; it would take one independent read."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
