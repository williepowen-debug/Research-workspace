# WQ-965 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "965",
  "queue_terms_sha256": "25844931b164ad8d8d6944c17e9b31aee7c2575eb6a54e3dba0f728f2f069942",
  "choices": [
    {
      "id": "A",
      "label": "Block everything",
      "meaning": "A desk PROME launches cannot use Gmail, Drive, Calendar or similar personal connections at all.",
      "consequence": "No launched desk can read your mail or calendar. Mail stays WALTER's lane. Proven on a test desk, with one independent reader checking the boundary."
    },
    {
      "id": "B",
      "label": "Leave as is",
      "meaning": "The launch definition stays as it is.",
      "consequence": "A launched desk can read, send, delete and share. The only guard is the line in each launch brief saying mail is WALTER's alone."
    },
    {
      "id": "C",
      "label": "Read only",
      "meaning": "Block every tool that sends, replies, forwards, drafts, deletes, trashes, labels, shares or changes anything; leave the reading tools.",
      "consequence": "Desks could read mail and calendar once you approve a rule for what and why. No desk could send as you, trash mail or share a file. Until that rule exists, briefs still say mail is WALTER's alone."
    }
  ],
  "recommended_choice_id": "C",
  "context": "On 12/23 a FALCON session that PROME launched opened your mailbox four times. Your mail approval (row 907) names WALTER only. The desk launch definition sets no tool list, so a launched desk inherits every connection PROME has, including the tools that send and delete. You said at 13:29 ET that you are not against desks checking mail or calendar to coordinate better.",
  "conditions": [
    "The connection cannot limit reading to listed senders: any search runs across the whole mailbox. A reading rule is a rule, not a lock.",
    "What a desk reads can end up in files pushed to GitHub.",
    "Email is written by strangers, and a desk that reads it can be steered by it. That is why C blocks the acting tools.",
    "None of the choices covers sessions already running, helpers PROME launches under another definition, or windows you open yourself.",
    "Under C the per-tool block is documented by one example only and must be proven on a test desk.",
    "WALTER's mail trial (row 907) is untouched by any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
