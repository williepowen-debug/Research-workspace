# WQ-965 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "965",
  "queue_terms_sha256": "086b378d99c389b31267ed42c1b60f4a5bf3651eb954acdd20c9722e8f4f25a4",
  "choices": [
    {
      "id": "A",
      "label": "Block the tools",
      "meaning": "Change the desk launch definition so a desk PROME launches cannot use Gmail, Drive, Calendar and similar personal connections.",
      "consequence": "PROME checks the mechanism in the Claude Code documentation, edits both copies of the definition, proves it on a test desk without opening private content, and has one independent reader check the boundary. Desks keep their research tools."
    },
    {
      "id": "B",
      "label": "Not now",
      "meaning": "The definition stays as it is.",
      "consequence": "A launched desk can still reach the mailbox. The only guard is the line in each PROME launch brief saying mail is WALTER's alone."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 12/23 a FALCON session that PROME launched opened your mailbox four times (one keyword search, two UKMTO emails, one PDF download). Your mail approval (row 907) names WALTER only. The desk launch definition sets no tool list, so a launched desk inherits every connection PROME has.",
  "conditions": [
    "A does not cover sessions already running, helpers PROME launches under another definition, or windows you open yourself (WALTER, CORAL, CREED today).",
    "WALTER's mail trial (row 907) is untouched.",
    "The account of what FALCON opened is FALCON's reading of its own session log; PROME has not read that log.",
    "An allowed-tools list is preferred over a blocked-tools list if the documentation and a live test show every ordinary desk tool still works."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
