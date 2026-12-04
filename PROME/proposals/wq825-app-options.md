# WQ-825 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "825",
  "queue_terms_sha256": "29f529cb42ea826d63fb6457b3fc9032e93d57be6ca70ba960ef257c0dfda3bd",
  "choices": [
    {
      "id": "A",
      "label": "Approve ISHM's letter as written",
      "meaning": "The test 'is factory demand real or borrowed' moves to the ISM manufacturing report for December (out 2027-01-05), read off published numbers.",
      "consequence": "ISHM encodes the letter in one edit and grades it on January 5. No earlier S&P reading is re-scored."
    },
    {
      "id": "B",
      "label": "Decline",
      "meaning": "The test stays without a live print, narrative only.",
      "consequence": "Nothing is graded until the scheduled review on 2027-01-29."
    },
    {
      "id": "C",
      "label": "Approve with your amendment",
      "meaning": "Will states the change in chat.",
      "consequence": "ISHM encodes the amended letter."
    }
  ],
  "recommended_choice_id": "A",
  "context": "S&P Global's site has refused this machine on three dates, so the test approved under WQ-643 A has no readable print left. ISHM proposes one successor on the ISM report.",
  "conditions": [
    "The new test infers motive from numbers (customers' stocks, how far ahead buyers commit); the old one needed the issuer to say why orders rose.",
    "It is a different survey panel and starts a new record that cannot be compared with the two S&P readings.",
    "Two of its legs are not seasonally adjusted, and it rides the same release as the desk's ISM-below-47 trigger, so the two are not independent.",
    "ISHM's unscored odds for the December print: real about 12%, borrowed about 2%, neither about 86%."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
