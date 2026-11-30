# WQ-776 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "776",
  "queue_terms_sha256": "a3bbabdc933f1cbacb6212308beb29fc4dcb2045c7cd61cacf0a7ebfa23f8003",
  "choices": [
    {
      "id": "A",
      "label": "Approve the standing read",
      "meaning": "MARCO reads passenger traffic at the Sanford and Daytona Beach airports every month from now on, as a gauge of flood-area travel demand.",
      "consequence": "A new recurring read on MARCO's list. No cost and no new source; it uses MARCO's existing federal transportation tool."
    },
    {
      "id": "B",
      "label": "One read first, then decide",
      "meaning": "MARCO reads the two airports once, when the first post-flood month is published, and you decide then whether it becomes standing.",
      "consequence": "Answers the flood question once without adding a recurring report."
    },
    {
      "id": "C",
      "label": "Decline",
      "meaning": "MARCO does not read the airports.",
      "consequence": "Nothing MARCO measures covers Volusia, Seminole or Lake until its November voter-roll read, about mid-December."
    }
  ],
  "recommended_choice_id": "B",
  "context": "Sanford (Seminole County) and Daytona Beach (Volusia County) are the only airports inside the flooded St. Johns stretch. MARCO raised the read as a new direction in its 11/29 memo and did not start it.",
  "conditions": [
    "PROME has not checked how late the federal airport figures publish; if they lag by months, the first post-flood read is well into 2027.",
    "No cost and no new source either way."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
