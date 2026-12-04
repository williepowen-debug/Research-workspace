# WQ-808 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "808",
  "queue_terms_sha256": "4b0814bbd627cb2f20f0bb9f673f9eb9e263c410694b7e3461ca02ddd6fa5e34",
  "choices": [
    {
      "id": "A",
      "label": "One last round, bounded",
      "meaning": "You authorize one further independent read, limited to the three repairs. OTTO repairs at its 12/07 session; the start date becomes a constant set by your ruling (2026-02-25, test date 2027-08-25). On a clean read OTTO encodes with its nine recommended choices (M1 to M9).",
      "consequence": "Clean read: the new rule goes into OTTO's thesis file and does not come back to you. Not clean: option C applies with no further round."
    },
    {
      "id": "B",
      "label": "One last round, then the nine one at a time",
      "meaning": "The same bounded read, but nothing is encoded until you have answered M1 to M9 individually in chat.",
      "consequence": "PROME brings the nine to you after a clean read; OTTO encodes only what you rule."
    },
    {
      "id": "C",
      "label": "Stop here",
      "meaning": "Nothing new is encoded. OTTO's thesis file states plainly that it has no working break condition, because the old rule cannot fire, and that a rewrite is owed by a date you name (PROME suggests 2027-03-31).",
      "consequence": "Your 807 A on the design stays on the record, unencoded. The thesis cannot be retired by rule until the rewrite."
    },
    {
      "id": "D",
      "label": "Encode without another read",
      "meaning": "OTTO makes the three repairs and encodes the rule with M1 to M9 as it recommends.",
      "consequence": "The rule is live but marked not independently verified. Each earlier repair on this text opened new holes."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Follow-up to WQ-807 A. The third and last allowed read found read 2's defects fixed and three new blocking holes, all about the date the 18-month clock starts. Nothing is encoded; the old rule, which cannot fire, is still the live text.",
  "conditions": [
    "Three rounds have each found new blocking holes (5, then 7, then 3). PROME's unscored odds that a fourth read is clean are about 60%.",
    "OTTO has not seen read 3. The start-date fix is the reader's and PROME's suggestion, not OTTO's.",
    "The reader found changes inside the nine that OTTO did not flag: a doubtful case goes to Will to decide; the +20% conviction step for a fifth case gets harder to trigger; a regulator's filed fraud action now counts and a dismissed case stays counted. OTTO's recommended perimeter retires the thesis about four months later than the auto-only alternative.",
    "Nothing can fire before 2027 under any version. No position or card turns on this.",
    "PROME checked the first finding at the court judgment itself; the other two are the reader's and were not re-derived."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
