# WQ-969 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "969",
  "queue_terms_sha256": "62822403ab0f34535d0993e0b5f0c8955d53ee71710043617c68d9bc81795f27",
  "choices": [
    {
      "id": "A",
      "label": "Remove them",
      "meaning": "PROME empties the connector list on BRENT's Thursday cloud task and reads the task back to confirm.",
      "consequence": "That task can no longer reach your Gmail, Drive, Docs, Quartr or Canva. Its prompt, schedule and model do not change. If the setting does not take, PROME tells you and the removal is yours in the web page."
    },
    {
      "id": "B",
      "label": "Leave it",
      "meaning": "Nothing changes; you remove them yourself at claude.ai/code/routines, or not at all.",
      "consequence": "An unattended task keeps tools that can read and send your mail, every Thursday at 14:15 ET."
    }
  ],
  "recommended_choice_id": "A",
  "context": "BRENT's Thursday EIA fallback is a scheduled cloud task that reads EIA files and commits. It has six of your connectors attached, Gmail and Drive among them, and needs none. The other three BRENT tasks have none. This has been on record since 10/02 as yours to remove in the web page, because the scheduler ignored two earlier attempts. The tool now offers a setting meant for exactly this.",
  "conditions": [
    "Whether the new setting works is unknown until PROME tries it and reads the task back.",
    "Connectors set up by an organisation admin could still reach a run.",
    "Nothing shows the task ever used these tools; no run log was searched for that.",
    "Its next run is Thursday 12/24 at 14:15 ET."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
