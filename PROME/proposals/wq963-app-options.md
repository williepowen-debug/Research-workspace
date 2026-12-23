# WQ-963 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "963",
  "queue_terms_sha256": "2e1f07a8cef931a8b2292e5a8f734b4012ecd04440c8b7fc69bafa167434146c",
  "choices": [
    {
      "id": "A",
      "label": "Two lines: throughput shortfall and capacity unavailable",
      "meaning": "Replace the single band with two lines that are never averaged: the throughput shortfall by compiler (November: Energy Aspects 30 to 34%, Kpler 40 to 43%, IEA 38 to 41%, provisional) and capacity unavailable (end-November: S&P above 60%, IEA above 50%).",
      "consequence": "The unsourced 5.5 to 6.0 M bpd baseline is dropped from OSPREY's status. The picture shown is worse than the old band. No score moves."
    },
    {
      "id": "B",
      "label": "Keep 25 to 35%, marked stale",
      "meaning": "The single band stays until a November baseline is found.",
      "consequence": "A band known to be stale and to mix output with capacity stays on the page with a stale mark. This is also what happens with no answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "OSPREY's status carries one band for Russian refining offline, about 30% (25 to 35%). It is stale against November's figures and labels a fall in crude processed as capacity offline.",
  "conditions": [
    "A shows a worse picture, which favours OSPREY's own score, although no score rule reads the band.",
    "The compilers disagree by 0.5 M bpd for the same month and no multi-year November norm was found; the choice of baseline alone moves Energy Aspects' shortfall between about 30% and 38%.",
    "S&P's capacity figure was read only through a relay.",
    "PROME checked the figures against OSPREY's record, not against the compilers."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
