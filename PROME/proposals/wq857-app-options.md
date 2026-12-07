# WQ-857 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "857",
  "queue_terms_sha256": "17219ce8b23d8bd197ffdd4c998b0d6b9e4cc144bf2aed11e1b10ba1c4eb1e71",
  "choices": [
    {
      "id": "A",
      "label": "The hit stands, flaw marked",
      "meaning": "OSPREY's CONFIRMED grade on its tanker-channel forecast stays, scored at 60% (first call 50%). The row says in words that the registered wording named the wrong writer and that OSPREY performed part of the confirming act.",
      "consequence": "OSPREY's scoreboard reads 5 hits, 4 misses, 5 open. The hit is marked so a later calibration study can leave it out."
    },
    {
      "id": "B",
      "label": "Unscored for the wording flaw",
      "meaning": "The forecast is recorded as neither hit nor miss, because the words that define a hit name an act that could not occur. The row stays as a record.",
      "consequence": "OSPREY's scoreboard reads 4 hits, 4 misses, 5 open, 1 unscored. A forecast whose event did occur earns no score."
    },
    {
      "id": "C",
      "label": "Something else of yours",
      "meaning": "You state how a flawed wording is graded.",
      "consequence": "OSPREY encodes your wording at its next session (12/10)."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/19 OSPREY forecast that the tanker channel of its Russia read would be killed at its first grade, 11/27 to 12/04. HAWK graded the insurance half on 11/27 and the kill was written that day, so the event occurred. The registered words define a hit as a kill written by HAWK; under the channel's rule OSPREY writes the kill, and did. OSPREY graded the forecast a hit today, logged the flaw and asked PROME to verify.",
  "conditions": [
    "A is PROME's recommendation; OSPREY graded CONFIRMED and disclosed the other reading itself.",
    "OSPREY counted the tanker strikes and wrote the kill, so part of the confirming act was the forecaster's own.",
    "Palaemon's bulletin for 30 Nov to 6 Dec was unpublished at about 09:35 ET 12/07; a qualifying tanker strike inside the window reopens the grade under either choice.",
    "PROME verified the ledger row and HAWK's 11/27 grade record at the files; it did not verify OSPREY's strike count or its three ship exclusions.",
    "No money, no trade and no position is involved."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
