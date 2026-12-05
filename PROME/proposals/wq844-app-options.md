# WQ-844 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "844",
  "queue_terms_sha256": "4bb77a259d0f15c86ec77fe38104b45bbfc917dac119b1f0d87d908791bf1773",
  "choices": [
    {
      "id": "A",
      "label": "Keep the library",
      "meaning": "The Yahoo price library stays as it is, as a named exception you rule to the blocked-sites rule, for this one source.",
      "consequence": "Nothing changes for prices, option chains or company data. The library goes on presenting itself as a browser."
    },
    {
      "id": "B",
      "label": "Switch to the honest name",
      "meaning": "Every Yahoo read uses the fleet's plain client name.",
      "consequence": "Price history keeps working on the evidence so far. Option chains and company data are lost, with no free replacement; which desks lose what was not measured."
    },
    {
      "id": "C",
      "label": "Measure first",
      "meaning": "Keep it for now; PROME counts which scripts need option or company data and re-tests the honest name once, then brings this back.",
      "consequence": "One more round before a ruling; the browser-style default continues meanwhile."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Every live price in the fleet comes through one library that imitates the Chrome browser by default. Under the fleet's honest name, price history answered on 11/23 and tonight, but option and company-data calls failed 6 of 6 on 11/23.",
  "conditions": [
    "Your blocked-sites rule says never change an identity string to get past a block. The library's default does the imitating, not a desk, and Yahoo has not refused this machine outright; in spirit it is what the rule forbids.",
    "No free replacement for option chains was found; TERRY's cards and the live-price rule rest on them.",
    "Under B the loss per desk was not measured.",
    "The 11/23 failures were one slow run and were not repeated; refusal or rate limit is not established."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
