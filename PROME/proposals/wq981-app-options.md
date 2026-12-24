# WQ-981 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "981",
  "queue_terms_sha256": "c4c443731eb2c92c694c120ceab0515bf3f3eca42a5d94fe5f0c28fc94e5edc5",
  "choices": [
    {
      "id": "A",
      "label": "Keep the rule as written",
      "meaning": "N6 grades only from EIA's forecast workbook. While www.eia.gov refuses this machine each month is recorded CANNOT-FIRE.",
      "consequence": "The rule you froze on 9/10 is untouched. The spare-capacity test stays ungraded with no end date."
    },
    {
      "id": "B",
      "label": "Allow EIA's data service",
      "meaning": "From now on N6 may be graded from EIA's data service: monthly series COPS_OPEC and COPS_OPEC_R05, April to June 2027, the same three-month average and the same two lines. HAWK recommends this.",
      "consequence": "The test can be graded again from the January forecast. The data service has never been compared with the workbook the rule was built on."
    },
    {
      "id": "C",
      "label": "Allow it after one check",
      "meaning": "B, but only after one check: you download the December workbook once in your browser, HAWK confirms the data service matches it to the decimal. If it does not match, the rule stays as written and PROME comes back to you.",
      "consequence": "One download by your hands. The new source is checked before anything is graded on it."
    }
  ],
  "recommended_choice_id": "C",
  "context": "HAWK's rule N6 (your ruling of 9/10, WQ-211) grades EIA's monthly forecast of OPEC spare capacity for April to June 2027 against two fixed lines, OPEC 2.38 and Middle East 2.35 million barrels a day. It names EIA's forecast workbook as the only source and bars a data-service substitute. www.eia.gov has refused this machine since 12/18, so November and December are ungraded.",
  "conditions": [
    "No money, no position and no gate depends on the test.",
    "On the data service December reads 1.77 on both series, below both lines. HAWK's read, indicative only; PROME has not pulled it.",
    "The data service seems to hold only the current month's forecast: a month not pulled in its own month is lost, and November stays ungraded unless its workbook is also downloaded.",
    "Not established: the two series read identical in December where October's workbook had them 0.03 apart. If EIA lowered OPEC's full level to 2.35, the 2.38 line cannot be reached again. PROME has put that question to HAWK.",
    "Needed by 2027-01-12, about when the next forecast is due."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
