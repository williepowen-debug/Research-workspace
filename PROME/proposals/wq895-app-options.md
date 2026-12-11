# WQ-895 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "895",
  "queue_terms_sha256": "b96287c66bf2a919356d9a46adff2827c1b778cdb4b61647b3efcb20c1b7a7fc",
  "choices": [
    {
      "id": "A",
      "label": "Three buckets (7 years and longer)",
      "meaning": "BOND's dealer-inventory line is stated as the sum of the 7-to-11-year, 11-to-21-year and over-21-year buckets, the column its tool prints.",
      "consequence": "The words are aligned to what BOND has graded on since 8/20. No past grade, score or forecast changes."
    },
    {
      "id": "B",
      "label": "Two buckets (11 years and longer)",
      "meaning": "The line is the sum of the 11-to-21-year and over-21-year buckets, as its words say now.",
      "consequence": "BOND re-reads every grade on this line since 8/20 on the two-bucket column and reports any that would differ. Its forecast BND-36 keeps its own three-bucket definition."
    },
    {
      "id": "C",
      "label": "Both must agree",
      "meaning": "BOND keeps printing both sums and moves the score only when both readings meet the test.",
      "consequence": "A stricter test than either reading alone; an upgrade or a red reading could come later than under A or B."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BOND scores how much long-dated Treasury debt the primary dealers are holding (its line VX-BND-04, from the New York Fed's weekly dealer report). The line's rule names the measure in words as two maturity buckets, cites the series key of a third bucket, and points at a tool that sums all three. BOND says every grade since 8/20 used the three-bucket sum, and its registered forecast BND-36 is defined on three buckets. BOND and WALTER both flagged the mismatch on 12/11.",
  "conditions": [
    "Nothing turns on it today: both sums fell in the latest week (148.9 billion dollars on three buckets, 116.1 billion on two, as of 12/02), so the score held at 2 on either reading.",
    "The next test is the report for the week of 12/09, due about 12/17.",
    "PROME has not checked whether any grade since 8/20 would have differed on the two-bucket sum. Under A that question does not arise; under B it is BOND's first task.",
    "Choosing the measure is BOND's own interest only in the sense that A keeps its past grades untouched. BOND recommends A.",
    "No trade, card, money or position depends on any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
