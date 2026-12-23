# WQ-955 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "955",
  "queue_terms_sha256": "98639ad9d995881d38acdc1f45286bdd0eff4791e92a32a1b38de85cb5ebbcbc",
  "choices": [
    {
      "id": "A",
      "label": "Identity rule from now on",
      "meaning": "From the ruling date a refinery strike counts toward OSPREY's refinery clocks when a Russian official or the plant's operator names the plant, or two independent identification chains place the hit there. All Ukrainian state bodies together are at most one chain; a repeat, a possible or a preliminary is none.",
      "consequence": "An unconfirmed strike is listed UNRESOLVED and resets no clock. Earlier rows stay as recorded. A step-down waits until each unresolved strike in its window has had a re-read about 5 days later."
    },
    {
      "id": "B",
      "label": "Identity rule, and re-label earlier rows",
      "meaning": "The same rule as A, and OSPREY also re-labels earlier rows that fail it.",
      "consequence": "On present evidence TANECO 12/03 and Ryazan 12/17 are re-labelled; rows before 11/26 are untested. The score stays 5 either way."
    },
    {
      "id": "C",
      "label": "No identity rule",
      "meaning": "OSPREY keeps deciding case by case which refinery strikes count.",
      "consequence": "Nothing changes. This is also what happens with no answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "OSPREY's written rule counts any refinery-class row in its strike ledger toward its refinery clocks (its score of 5 and the step-down from it) and never says what confirms which plant was hit; only condensate plants have such a test. This card replaces the first wording, which Will declined to rule on as drafted.",
  "conditions": [
    "This does NOT decide OSPREY's forecast OSP-09, which is graded on or after 2027-01-04 under its own terms; OSPREY says present evidence points to NO-VERDICT.",
    "Effect is on future clock resets only: the score stays 5 and the earliest step-down stays 2027-01-02 under A, B and C unless there is a new strike.",
    "A makes the score of 5 easier to leave, which goes against OSPREY's own position.",
    "On six recent rows the test is met by three and not by TANECO, Perm or Ryazan; not met means not confirmed, never no strike. PROME read OSPREY's record, not its sources."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
