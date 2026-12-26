# WQ-990 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "990",
  "queue_terms_sha256": "0d8394a93c38929eb6182b4b89296dae5f9cb4ba7ac2d1115ead6f57cd93e5c3",
  "choices": [
    {
      "id": "A",
      "label": "Go as shown",
      "meaning": "PROME carries out the plan as written: 24 clauses move word for word, 7 duplicates come off, the two November review notes retire, one dated limit expires, and the page gets its routine trim in the same sitting. PROME recommends this.",
      "consequence": "One blind read of the plan before any edit and one of the result after. One line is added to USER.md, your file. Your six preferences are kept. The page drops well under its size limit; the exact size is measured and reported."
    },
    {
      "id": "B",
      "label": "Go, with changes I name",
      "meaning": "You name what to change, for example retire all four November lines, or keep USER.md untouched and put both lines in the status file.",
      "consequence": "PROME changes the plan, shows you the changed lines, and then carries it out with the same two reads."
    },
    {
      "id": "C",
      "label": "Not now",
      "meaning": "The rules stay on the page as they are.",
      "consequence": "The page gets only its routine trim at the weekend session and stays close to its size limit. The two November notes stay retired on your word and come off with that trim."
    }
  ],
  "recommended_choice_id": "A",
  "context": "PROME's working page (the one it reads at every start and writes at every checkpoint) has collected 35 standing-rule clauses and is at 94% of its size limit. Another session sorted them into four groups; you told PROME on 12/25 to write the plan with every line's new home, moves word for word, and to retire the November notes. The plan is PROME/proposals/2026-12-25_now-page-rules-PROPOSAL.md. Most clauses go to the standing-restrictions section of PROME's status file, which is read at every boot and every pickup and already holds a block of this kind from 12/08.",
  "conditions": [
    "PROME's reading of 'the November notes' is the two 11/11 notes about reviews you accepted. The Capital One line and the no-interim-updates line are kept and moved. If you meant all four, say so under B.",
    "No independent reader has read the plan yet. The checks for whether a rule already stands elsewhere were keyword searches; where a search left doubt, the clause moves and is not dropped, so a miss costs a duplicate and never a lost rule.",
    "PROME changed its own earlier suggestion: one destination (the status file's standing-restrictions section) in place of four separate homes, because no launch-brief template file exists and the other homes are not read by PROME at the moment it acts.",
    "Nothing about money, positions or trades changes. 'Capital One stays closed' keeps its wording and gets a second home in TERRY's own records by packet."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
