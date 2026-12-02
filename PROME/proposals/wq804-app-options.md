# WQ-804 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "804",
  "queue_terms_sha256": "3efc298709030914151c152c316865eb4cade43ddbe6d9a64a7af83fb317fd9f",
  "choices": [
    {
      "id": "A",
      "label": "The reading written before the data governs both",
      "meaning": "OTTO-34 is graded on the monthly report due about 12/30 (November collections). On OTTO-33 a discovery target named only as a lender does not count; a party a filing describes as defrauded does.",
      "consequence": "OTTO-34 stays open to about 12/30. OTTO-33 stays open; Superior Risk counts only if its complaint, read at the filing, alleges loss through the scheme. Both readings stay written on the rows."
    },
    {
      "id": "B",
      "label": "The literal words govern both",
      "meaning": "OTTO-34 is graded on the first report filed in December (12/01, 28.91%). On OTTO-33 any new company named in a filing in a money role counts.",
      "consequence": "OTTO-34 is FALSIFIED now. OTTO-33 is CONFIRMED on the AllianceBernstein filing of 7/31 once OTTO reads it itself."
    },
    {
      "id": "C",
      "label": "Answer the two separately",
      "meaning": "Will rules OTTO-34 and OTTO-33 one at a time in chat.",
      "consequence": "PROME records each answer; OTTO grades only what is ruled."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Both forecasts were made 7/25 at 60% and resolve 12/31; the as-made 60% scores under any choice. OTTO asked for the readings to be ruled before the deciding data. No score, gate, threshold or trade moves.",
  "conditions": [
    "On OTTO-34, A is the reading favourable to OTTO; its pin (8/03 note, five filings ending 12/30) predates the data and was checked by CATO at commit bf141d332.",
    "On OTTO-33, the pre-data line is OTTO's 10/28 note, written before it learned of the AllianceBernstein filing; PROME read the note, not the court filings.",
    "OTTO-33's failure test is worded more broadly than its forecast, which supports B.",
    "Superior Risk is press-sourced; its complaint is unread."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
