# WQ-950 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "950",
  "queue_terms_sha256": "aa42a0e154fae632fbbf6c16b897b607d21c28dc15a8e7b27dc86bdeb74e28df",
  "choices": [
    {
      "id": "A",
      "label": "Only with a shared cause",
      "meaning": "\"The same serious trouble\" means the same kind of trouble from a shared cause or channel. Two unrelated failures open at once are two one-bank events, each ended by its own dated line.",
      "consequence": "KREW's odds come back by the ordinary rule once each event has its end line. REGINALD can still call trouble bank-wide on documented financial stress across banks, stating its basis."
    },
    {
      "id": "B",
      "label": "Any two at once",
      "meaning": "Any two serious events of the same kind open at once are bank-wide, whatever the cause.",
      "consequence": "After any such overlap KREW's odds come back only on your ruling. KREW counts two 2026 failures a week apart (7/10 and 7/17)."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The bank-event rule you adopted on 12/20 (row 943) says the same serious trouble at two or more banks is bank-wide, and does not define \"the same\". It matters in one case: two banks fail for unrelated reasons and both events are open at once. Under either choice each failure still switches KREW's odds off and voids an unfilled order by itself; the choice only decides whether the odds can come back without your ruling. PROME recommends A, and REGINALD and KREW hold the same view: nothing is missed, and a real common cause is still caught by REGINALD's other two routes (an official report, or documented stress across banks).",
  "conditions": [
    "With no answer the rule stays undefined on this point. If the case arises, REGINALD brings it to you that day and the odds stay off until you answer.",
    "REGINALD's working meaning (A) is not written into its rule; it declined to settle a policy choice.",
    "KREW's count of the July overlap comes from its memo and was not re-checked by PROME.",
    "Nothing turns on it today: United Fidelity was the only failure open and REGINALD ended it on 12/20."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
