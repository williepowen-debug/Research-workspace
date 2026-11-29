# WQ-762 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "762",
  "queue_terms_sha256": "8d40ef0f313d110a993f62d94fc95dd2b36844e5de9f6829686df63203c03ca6",
  "choices": [
    {
      "id": "A",
      "label": "Adopt the draft",
      "meaning": "The trigger fires when, in one quarterly FDIC release, large banks' past-due and nonaccrual rate on non-owner-occupied commercial property loans is above 3.40%, it rose from the prior quarter, and industry reserve coverage fell.",
      "consequence": "Harder to fire than today's rule: from 2.78% it needs a rise of 0.62 points in one quarter. In a slow rise it stays silent until 3.40% is crossed. CREED encodes it at its next session."
    },
    {
      "id": "B",
      "label": "Keep the 8/27 rule",
      "meaning": "The trigger stays as it is: any rise in the broader series with reserve coverage falling.",
      "consequence": "It fires earlier and more often. In CREED's back-test it would have fired at Q4 2025 on a rise of 0.03 points, inside the series' noise."
    },
    {
      "id": "C",
      "label": "Send it back for a different level",
      "meaning": "Keep the re-pointing to the narrower series but have CREED show the same back-test at a level you name, or at the 2013 to 2022 maximum of 2.89%.",
      "consequence": "The 8/27 rule governs meanwhile. CREED redrafts at its next session and the level comes back to you."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/25 you let CREED draft a re-pointed version of its bank commercial-property trigger, the draft to come back to you. The 3.40% level in the trigger came from a narrower FDIC series than the one the rule now reads. CREED drafted the rule on that narrower series from 79 quarters of history: 3.40% is above every quarter of 2013 to 2022 and was crossed upward only at the start of the 2009 and 2023 episodes.",
  "conditions": [
    "$0. No trade. The 8/27 rule governs until your word.",
    "3.40% is also the Q1 2026 value of the series; CREED discloses this and does not rely on it.",
    "The draft can fire late inside an episode, as it would have in 2012.",
    "Commercial property lending booked as business loans is invisible to the rule, a bias toward no fire.",
    "PROME did not recompute CREED's figures.",
    "Next grade either way: the Q4 2026 FDIC release, about late February 2027. Not urgent."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
