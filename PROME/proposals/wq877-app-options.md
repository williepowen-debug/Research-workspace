# WQ-877 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "877",
  "queue_terms_sha256": "33353e0bbe2e4461f289fda5875f7b8b5cdc342297f7cb8d7928938edf3cc999",
  "choices": [
    {
      "id": "A",
      "label": "Skip both reciprocal passes this once",
      "meaning": "PROME runs no blind pass over DAEDALUS's 12/09 self-review, and DAEDALUS runs none over PROME's 12/09 process review.",
      "consequence": "No further reader runs. DAEDALUS's review rests on CATO's check of its nine points; PROME's rests on its four independent readers and CATO's review of the plan."
    },
    {
      "id": "B",
      "label": "Run both, as the 8/20 rule says",
      "meaning": "PROME reads DAEDALUS's self-review blind and DAEDALUS reads PROME's, each to completion before notes are compared.",
      "consequence": "Two more review sessions. Each desk's conclusions get a check from the other whole-system desk."
    },
    {
      "id": "C",
      "label": "One of them, or something else",
      "meaning": "You name which pass runs, or another reviewer.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You ruled yes on parts A and B of this row at 20:25 ET 12/09 in DAEDALUS's window. Part C is what remains. DAEDALUS's review method, rule 1 (your 8/20 ruling), says a self-review by DAEDALUS or PROME triggers a blind pass by the other desk over the same ground. Both desks reviewed themselves on 12/09 at your request.",
  "conditions": [
    "CATO reviewed DAEDALUS's self-review and upheld nine points; PROME has not read CATO's review at its file.",
    "CATO also reviewed PROME's plan, and PROME revised it; CATO is neither of the two desks the rule names.",
    "Skipping applies to these two reviews only; the rule itself is unchanged.",
    "The outside read of DAEDALUS's proposals that you approved runs either way.",
    "No money, no trade and no position is involved."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
