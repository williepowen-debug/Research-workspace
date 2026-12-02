# WQ-805 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "805",
  "queue_terms_sha256": "8e6ec34fcbe24acce6fe0dc57dccba4e39c043c0d9f666b01fd70681b02c26a6",
  "choices": [
    {
      "id": "A",
      "label": "Run it and accept OTTO's mapping",
      "meaning": "DEWEY runs the loan-level study as designed (version 2). What each result means for OTTO's theory is fixed now, before any data.",
      "consequence": "Inconsistent: the leaving-with-the-car explanation stops being load-bearing on public-lender evidence. Consistent: OTTO's rating goes from low to medium at most. No verdict: nothing changes. No score, gate or trade moves by itself."
    },
    {
      "id": "B",
      "label": "Run it, leave the mapping open",
      "meaning": "DEWEY runs the study; what the result means for OTTO's theory is decided after the result is in.",
      "consequence": "The result arrives without an agreed reading, so it carries less weight either way."
    },
    {
      "id": "C",
      "label": "Not now",
      "meaning": "The study does not run. The design stays saved.",
      "consequence": "OTTO's theory keeps resting on its existing test alone."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Free SEC loan-level files for ten auto-loan trusts; zero dollars; about 2 to 3 hours on the laptop in one DEWEY session. It runs beside OTTO's existing test, whose registered forecast is unchanged.",
  "conditions": [
    "The result is about border states (TX, CA, AZ, NM), never immigrant borrowers: a borrower's state does not say who the borrower is.",
    "The design cannot rule out bankruptcy filings, insurance total losses, a lender's policy change or repossession-agent capacity.",
    "No verdict is a live outcome: every group and period needs at least 300 written-off loans.",
    "A first check stops the study if the repossession flag does not update after write-off.",
    "The run stops if the laptop sleeps."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
