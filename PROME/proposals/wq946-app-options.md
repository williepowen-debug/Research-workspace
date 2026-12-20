# WQ-946 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "946",
  "queue_terms_sha256": "70eb1a814f40e07b7320f40d62f9cae5362692c8bad00d8eb558b8b3ed351384",
  "choices": [
    {
      "id": "A",
      "label": "Run it this weekend",
      "meaning": "PROME runs the audit in the current laptop session, after tonight's Ghawar count and once BRENT's window is closed.",
      "consequence": "Nine reader agents check 18 files, then PROME fixes what is its own to fix and reports the findings to you."
    },
    {
      "id": "B",
      "label": "Run it next week",
      "meaning": "PROME runs it at the first weekday session next week that has no morning wake load, not Monday 12/21.",
      "consequence": "The audit stays overdue until then; the same run and report follow."
    },
    {
      "id": "C",
      "label": "Not now",
      "meaning": "Do not run it. It stays overdue.",
      "consequence": "PROME says so once in each boot report, as today. This is also what happens with no answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The spine audit is the weekly check of PROME's own rulebook: it compares the files PROME reads at every boot against the rules they are meant to carry, and finds contradictions, dead pointers and old rulings still written as live. It last ran 2026-12-03, 16 days ago against a 7-day interval, and that run found 4 blocking defects. It uses nine reader agents over 18 files, then a fix round. A multi-agent run starts only on your word. You were told at the 12/16, 12/17 and 12/19 boots; it was never a row until now. PROME recommends A: sixteen days of edits have gone unchecked, and a weekend is the cheapest time for nine readers because markets are closed and no desk wake competes until Monday.",
  "conditions": [
    "PROME has not measured what the run costs in tokens or time.",
    "On the laptop it starts only after BRENT's window is closed, for memory.",
    "Fixes to PROME's own pages are made in the same session. A fix to a root rule file comes back to you as its own row. A defect in a desk's file goes to that desk."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
