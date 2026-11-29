# WQ-764 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "764",
  "queue_terms_sha256": "7d3b7981f8b5f43f7e613c43ebd02b62c6e54f87642772bffdfa4d51d9232cf9",
  "choices": [
    {
      "id": "A",
      "label": "Rewrite with a window and a size floor",
      "meaning": "The rule becomes: drop to 2 if, for a layoff-notice cohort of 20,000 or more separations effective in one claims week, the 4-week average of initial claims stays under 225K through the sixth week after that week. A smaller cohort does not grade it.",
      "consequence": "The score stays 3. No cohort that large has existed since July, so the rule is dormant until one appears."
    },
    {
      "id": "B",
      "label": "Grade the original rule late",
      "meaning": "The 7/2 wording (claims average under 225K through Aug 6) is applied as it was first written.",
      "consequence": "The score drops from 3 to 2 and LABOR's total from 22 to 21 of 80, on a test LABOR's own 7/31 grade called too small to read."
    },
    {
      "id": "C",
      "label": "Leave it",
      "meaning": "The rule stays as it reads today, with no window.",
      "consequence": "It cannot be graded. The score stays 3."
    }
  ],
  "recommended_choice_id": "A",
  "context": "LABOR's layoff-notice score (now 3) has a rule to drop to 2 if the claims average stays under 225K. As first written on 7/2 it ran through Aug 6. A file-size trim on 9/29 dropped that window, which changed the rule's meaning, and it cannot be graded as it stands. LABOR did not invent a window.",
  "conditions": [
    "$0. No trade. Nothing changes until your word.",
    "LABOR and PROME both recommend A.",
    "Under either choice the score has no live path down tied to layoff-notice volume itself (October notices 22,910 against a 50,000 bar); whether 3 is still the right score is a separate judgment this decision does not settle.",
    "PROME did not recompute LABOR's figures."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
