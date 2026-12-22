# WQ-955 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "955",
  "queue_terms_sha256": "9a5b7b87e2ede5ad493611ed0aa22a09ff255662522c5e0fd63dfa72fac4e47e",
  "choices": [
    {
      "id": "A",
      "label": "Require it from now on",
      "meaning": "A refinery hit counts only when an official source or an independent source names the plant, for strikes from your ruling date on. Ryazan stays counted as recorded.",
      "consequence": "OSPREY grades its 14-day-gap forecast (OSP-09) on the ledger as it stands, at about 5% by its own figure. The refinery score becomes easier to leave later, which works against OSPREY's own score."
    },
    {
      "id": "B",
      "label": "Require it, and re-test Ryazan",
      "meaning": "The same test, applied back to the 12/17 Ryazan fire as well, which no independent source places inside the refinery.",
      "consequence": "Ryazan drops out of the count and OSPREY's forecast OSP-09 (registered at 30%) would very likely be scored a hit. The refinery score stays 5 either way."
    }
  ],
  "recommended_choice_id": "A",
  "context": "OSPREY counts Russian refinery strikes toward its score of 5 and a registered forecast. Its written rule never says what confirms which plant was hit; only condensate plants have such a test, by your ruling of 10/29. The 12/17 Ryazan fire is counted on Ukraine's General Staff plus a governor's statement that names no plant. OSPREY and PROME recommend A: it closes the gap going forward without re-grading a forecast after the fact.",
  "conditions": [
    "With no answer the count stands as it is.",
    "The refinery score cannot step down before Sat 2027-01-02 under any answer: the Ilsky refinery was hit on 12/18 to 12/19 and that strike is well supported.",
    "PROME has not read OSPREY's sources; the facts are OSPREY's memo of 12/22.",
    "No money and no trade. Needed before OSPREY grades the forecast on 2027-01-04."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
