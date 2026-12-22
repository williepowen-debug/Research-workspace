# WQ-956 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "956",
  "queue_terms_sha256": "67165cd4272dc6647d9a87c73f8acbab52d68b133837884d059a80148729f5d2",
  "choices": [
    {
      "id": "A",
      "label": "Rewrite the leg to name Athene only",
      "meaning": "Leg 3 becomes: no downgrade of Athene by S&P, Moody's, Fitch or AM Best, and no surplus restatement at Athene, from 2026-11-06 to the test date. The gate, the 2027-03-31 date and legs 1 and 2 stay as they are.",
      "consequence": "The test can fire again. It loosens the test after the fact, which makes it easier for SHADE to withdraw its Athene claim on 3/31, not harder."
    },
    {
      "id": "B",
      "label": "Leave the test dead",
      "meaning": "The test stays as written and can no longer pass. SHADE records that its Athene claim has no live test until a new one is written.",
      "consequence": "The Athene claim stands untested, and nothing forces a new test to be written."
    }
  ],
  "recommended_choice_id": "A",
  "context": "SHADE claims Athene is a live transmission channel and registered a test that would make it withdraw the claim on 2027-03-31. One leg requires no downgrade of Athene or Delaware Life. S&P cut Delaware Life on 12/02, so the test can no longer pass whatever Athene does. DAEDALUS found it and SHADE agrees the drafting error was its own. SHADE and PROME recommend A: a test that cannot fire tests nothing.",
  "conditions": [
    "No money and no position depends on it.",
    "PROME has not read the test's registered letter; the facts are SHADE's memo of 12/22.",
    "No hard date. The test date is 2027-03-31."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
