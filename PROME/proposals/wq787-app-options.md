# WQ-787 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "787",
  "queue_terms_sha256": "f1a4acd04fe5cc371b17968e9100ef1cf2fbf50fa30f5e1f2a468a2a991f893e",
  "choices": [
    {
      "id": "A",
      "label": "No third test",
      "meaning": "A HIT closes the desk test. YURI is judged on its scored predictions and changes the one sentence in its own rules to say so.",
      "consequence": "Nothing would propose retiring YURI automatically again; a new desk test opens only on your word."
    },
    {
      "id": "B",
      "label": "Register YUR-F03",
      "meaning": "The same wording as the first two tests, to Thu 2027-01-28, graded by DAEDALUS.",
      "consequence": "One more DAEDALUS grade in late January; zero qualifying calls would again raise a retire proposal for you to rule on."
    },
    {
      "id": "C",
      "label": "Leave it",
      "meaning": "No new test and no change to YURI's rules.",
      "consequence": "The rules keep pointing at a test row that does not exist."
    }
  ],
  "recommended_choice_id": "A",
  "context": "YURI's rules say its live desk test is the open YUR-F0x row, and none is open. The first test was a MISS on 10/28 and you declined to retire the desk; the re-test was graded a HIT on 11/29, four joined-up calls against three required. The rules do not say what follows a HIT.",
  "conditions": [
    "The test counts calls made, not calls that proved right; the scored predictions measure the second.",
    "No gate, card or other desk reads this test. No trade, no spend.",
    "Nothing is dated; with no answer, C is what happens."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
