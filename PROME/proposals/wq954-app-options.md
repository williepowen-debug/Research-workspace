# WQ-954 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "954",
  "queue_terms_sha256": "827164fc32b2cd03fe6c228246a0e19a7bac7ad36f3ffaaf11d23b0894f47558",
  "choices": [
    {
      "id": "A",
      "label": "One aggregate line per batch",
      "meaning": "WALTER records the titles it read and passed over as ONE NO-ACTION line per batch: the count, with the batch named. Titles it cards or folds are recorded as now.",
      "consequence": "The batch record no longer shows which titles were passed over. A later question of the kind 'did WALTER see this headline' is answered from the collected feed, not from WALTER's record."
    },
    {
      "id": "B",
      "label": "One line per title, as now",
      "meaning": "WALTER keeps writing one NO-ACTION line for every title it reads and passes over (145 lines in one batch on 12/21).",
      "consequence": "Every skimmed title stays on WALTER's record. WALTER keeps writing a hundred or more lines a batch."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your ruling of 11/14 (row 684, choice A) has WALTER read every title in each scanned batch, card or fold only a title touching a held position, a live gate or a watched theme, and declare the rest NO-ACTION in aggregate. Since 12/14 WALTER has in practice written one line per title. Its charter rewrite of 12/21 repeats your words and fixes no form, and WALTER asks you to choose. PROME recommends A: it is what your ruling says in its own words.",
  "conditions": [
    "PROME has not measured how long the per-title lines take WALTER and has not checked whether the collected feed keeps every skimmed title; both are WALTER's to state.",
    "Until you choose, WALTER continues one line per title.",
    "No money and no trade. No hard date."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
