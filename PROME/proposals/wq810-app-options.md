# WQ-810 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "810",
  "queue_terms_sha256": "cb2f57812ec6b69fb08d9e432129c5a673b31ae938a513f2251e5c9531478cdd",
  "choices": [
    {
      "id": "A",
      "label": "Correct the map's two AEOLUS lines",
      "meaning": "Map line 132 becomes two edges: AEOLUS to CARL for food and goods prices, AEOLUS to MARCO for migration. The summary row adds CARL.",
      "consequence": "The official map matches where AEOLUS already sends. No desk changes what it does. Other AEOLUS recipients the map does not show stay unshown."
    },
    {
      "id": "B",
      "label": "Hold for one full map pass",
      "meaning": "Fix it together with the other open map items and every AEOLUS recipient, in one proposal.",
      "consequence": "The map keeps saying MARCO until that pass is drafted and approved."
    },
    {
      "id": "C",
      "label": "Keep the map, change AEOLUS",
      "meaning": "AEOLUS routes food prices back to MARCO, as the map says.",
      "consequence": "Food-price signals go to a desk with no consumer-price work; CARL stops receiving them from AEOLUS."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The route map says AEOLUS sends food prices to MARCO. AEOLUS's instructions send them to CARL, the desk that does consumer-price work. Root says the map wins on a disagreement, so the two must be made to agree.",
  "conditions": [
    "A records current practice; it does not add the other recipients AEOLUS names (HENRY, HAWK, REGINALD, CREED, VULCAN).",
    "The route map is a shared root file: PROME edits it only on your word, and one blind reader checks the result.",
    "Two other map items on DOCKET line 890 are not part of this decision."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
