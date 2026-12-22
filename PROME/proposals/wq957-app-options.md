# WQ-957 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "957",
  "queue_terms_sha256": "44002eefd3b9a12464ee23d7e5e639238fb657c54669944e7a91667b03226caf",
  "choices": [
    {
      "id": "A",
      "label": "Approve the replacement letter",
      "meaning": "WATT's thesis-kill becomes: the next PJM base auction clears the RTO below 90% of its cap, or below $337.83 if there is no cap, AND PJM's latest January forecast cuts data-center load for that delivery year by 10% or more, with withdrawn projects given as the main reason.",
      "consequence": "WATT has a live test again. Both legs are required, so the letter is hard to fire, and the next auction may be years away."
    },
    {
      "id": "B",
      "label": "Wait for PJM's auction date",
      "meaning": "No replacement now. WATT writes a new letter once PJM settles whether the next base auction is held in May 2027 or in 2030.",
      "consequence": "WATT's thesis has no kill test until then, and nothing forces one to be written."
    }
  ],
  "recommended_choice_id": "A",
  "context": "WATT's registered thesis-kill named PJM's 2029/30 capacity auction only. That auction cleared at the price cap on 12/22 and 16,313 MW short of the reliability requirement, so the test did not fire and is now spent. WATT proposes a replacement and recommends approving it; PROME agrees: a thesis with no test that could end it is not being tested, and both legs of the new letter can be read at PJM's own documents.",
  "conditions": [
    "The 90% is WATT's existing orange line; the 10% is WATT's judgement with no test behind it.",
    "Both legs are required: a below-cap auction with a forecast cut smaller than 10% would not end the thesis.",
    "The next auction's date is unsettled (scheduled May 2027; PJM wants 2030).",
    "No money and no position depends on it. No hard date."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
