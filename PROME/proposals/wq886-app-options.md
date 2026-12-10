# WQ-886 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "886",
  "queue_terms_sha256": "7c3b14e4ae72bb7309da4d9e551e874243ba68d4fba3779885391fee1aacc302",
  "choices": [
    {
      "id": "A",
      "label": "Yes to the two small changes; no new rule yet",
      "meaning": "DAEDALUS teaches the staleness check that a trade page marked DECLARED FLAT with a date is not stale, and drops the random-sample percentage from its wiring sweep. No permanent no-verdict rule is written now.",
      "consequence": "Two false alarms stop (CORAL's and MARCO's flat-by-design pages, flagged in three sweeps running) and one reading that never changed a decision stops. The flat mark must carry a date and lapses after a set number of days, so a page that stops being flat cannot read clean forever. A forecast with no readable measurement still comes to you case by case, as row 882 does today."
    },
    {
      "id": "B",
      "label": "Yes to all three",
      "meaning": "The two changes in A, plus a permanent rule: a forecast whose registered measurement cannot be read closes as NO VERDICT without coming to you.",
      "consequence": "Fewer asks of you on that class. The rule is an amendment to the prediction rules, so it is drafted in a record and read by a blind reader before it goes in."
    },
    {
      "id": "C",
      "label": "None; leave all three as they are",
      "meaning": "No script changes, the sample percentage keeps running, no new rule.",
      "consequence": "The two flat pages keep printing as stale, and the three ideas stay parked."
    }
  ],
  "recommended_choice_id": "A",
  "context": "DAEDALUS's 12/10 boot report lists five items as waiting on your word. None was on this queue; all five sat on the ideas list. PROME checked each against existing permissions: two need no word of yours (the CYPHER stop note is CYPHER's own edit, and the test for OTTO's panel script is recorded as not built). These three are yours because they change how a shared check behaves or add a rule.",
  "conditions": [
    "The flat-page change loosens an existing check to stop a false alarm. PROME's condition for recommending it: the mark carries a date and expires, so the check still fails loudly on an old mark.",
    "The sample percentage read 48, 41, 54, 64 and 69 over five sweeps and no reading changed anything; the sweep's flag read, which found two real items on 11/25, is kept.",
    "One forecast was closed by hand as no-verdict on 11/09 (row 656 B) and row 882 today is a neighbouring case. That is two cases, which is why PROME does not yet recommend a permanent rule.",
    "PROME has not read DAEDALUS's proposed code for either change; each fix gets DAEDALUS's own test on a failing and a clean case before it is called done."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
