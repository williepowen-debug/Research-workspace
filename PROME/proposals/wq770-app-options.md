# WQ-770 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "770",
  "queue_terms_sha256": "772d783a1324808c9f8e0d4f468ea8ba597fb23ae5bbe4c0ff8e8022dc386c4f",
  "choices": [
    {
      "id": "A",
      "label": "Use the same vendor-plus-Hammerstone price",
      "meaning": "The $3,317 kill line is graded on the same price you chose for the other gold rule on 11/29: the vendor's daily bar, cross-checked against Hammerstone where one exists.",
      "consequence": "Both gold rules use one reachable source. It is weaker proof than the exchange's own record."
    },
    {
      "id": "B",
      "label": "Leave it as written",
      "meaning": "The line keeps requiring a certified gold settlement.",
      "consequence": "No machine here can reach that source, so the fleet cannot grade the line; it would need you to supply the settlement figure by hand if gold ever got near it."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 11/27 you ruled (WQ-758 A) that gold's $3,317 kill line fires only on a certified gold settlement under $3,317 with the real 10-year yield under 2.6%. CME refuses automated access from these machines, so that source cannot be read. MIDAS flagged this unasked after encoding WQ-763 B.",
  "conditions": [
    "Not urgent: gold was $3,639.60 on 11/27 (vendor), about 9.7% above the line, and the real yield 2.79% against the 2.6 trigger (MIDAS).",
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
