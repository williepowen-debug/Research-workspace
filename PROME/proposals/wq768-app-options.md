# WQ-768 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "768",
  "queue_terms_sha256": "2b657d31cdd8fb1c924a22be70b1809400ab32995b3b364e400aeecc2a7f853a",
  "choices": [
    {
      "id": "A",
      "label": "Two-way",
      "meaning": "The score is 2 while gold is under $4,050 with real yields at or above 2.40%, and goes back to 4 whenever that stops being true.",
      "consequence": "The score follows the condition day by day. On recent data it would have flipped six times in 14 sessions (10/23 to 11/10)."
    },
    {
      "id": "B",
      "label": "Stays 2 until the written escalation fires",
      "meaning": "Once dropped, the score stays 2 until the escalation already in the rule fires: gold rising while real yields rise, over three weekly intervals.",
      "consequence": "No new number and no flicker. A plain rebound above $4,050 with flat real yields would NOT restore 4, so the score could understate a returning premium for a while."
    },
    {
      "id": "C",
      "label": "Back to 4 after N sessions above $4,050",
      "meaning": "The score returns to 4 after a set number of sessions above $4,050.",
      "consequence": "Needs a new number that you would have to choose."
    }
  ],
  "recommended_choice_id": "B",
  "context": "On your price-source ruling (WQ-763 B) MIDAS graded gold's stress score down from 4 to 2: December gold closed under $4,050 with the real 10-year yield at or above 2.40% on every session from 11/10 to 11/27. The rule does not say whether the drop sticks if gold climbs back. MIDAS recommends B.",
  "conditions": [
    "Today's score is 2 under all three choices, so nothing waits on this.",
    "$0. No trade. A gold score is not a trade signal and says nothing about your GLD shares.",
    "MIDAS's figures were not recomputed by PROME.",
    "The two price sources (the vendor bar and Hammerstone) may share one data feed, so they are weaker proof than the exchange's own record."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
