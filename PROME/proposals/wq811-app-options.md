# WQ-811 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "811",
  "queue_terms_sha256": "3e86307d957b538025b77dc4728bfd6f4c3b8700bb98c0091a75a30751d4be9c",
  "choices": [
    {
      "id": "A",
      "label": "Add the one missing line",
      "meaning": "The route map gains one line: AEOLUS to HENRY, river levels and freight. The two quiet routes into REGINALD (from SHADE and from LIQUID) stay as drawn.",
      "consequence": "The map matches where AEOLUS already sends. No desk changes what it does. PROME applies the edit after two blind reads come back clean; a blocking finding comes back to you."
    },
    {
      "id": "B",
      "label": "Add it and remove the two quiet routes",
      "meaning": "Add AEOLUS to HENRY, and take SHADE to REGINALD and LIQUID to REGINALD off the map.",
      "consequence": "If an insurer or funding finding about banks comes up later, the map no longer shows where it goes, and the sending desk would need a new ruling to route it."
    },
    {
      "id": "C",
      "label": "Leave the map as it is",
      "meaning": "No edit.",
      "consequence": "AEOLUS keeps sending HENRY low-river packets on a route the official map does not show, and root says the map wins on a disagreement."
    }
  ],
  "recommended_choice_id": "A",
  "context": "AEOLUS has sent HENRY six packets on low rivers and freight since July, and its instructions name HENRY for that. The route map has no such line. Two other items on the old map row were already fixed in November. Two drawn routes into REGINALD are quiet: SHADE has never used its route, LIQUID last used its on 9/17.",
  "conditions": [
    "The route map is a shared root file: PROME edits it only on your word, with one blind read of the plan and one of the result.",
    "A changes one line. It moves no routing authority and adds none of the dormant AEOLUS recipients (HAWK, REGINALD, CREED, VULCAN).",
    "Packet counts are files added to each desk's inbox in git history, counted by PROME on 2026-12-02; packets a desk deleted before committing would not show."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
