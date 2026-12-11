# WQ-897 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "897",
  "queue_terms_sha256": "e81855504ff268b13c0fccc495cae1dc91785f4daeb1761df466f3f8c05f157c",
  "choices": [
    {
      "id": "A",
      "label": "A site that answers may be used; a closed site may be tried once a session",
      "meaning": "A closed site that answers an ordinary request may be used for as long as it answers and is useful. A desk that needs a closed site may try it with one ordinary request in a session.",
      "consequence": "The words 'for good' leave the rule. A challenge or refusal on a try ends the tries for that session. Sites that challenged us are tried again from time to time."
    },
    {
      "id": "B",
      "label": "As A, but a site that has only ever refused stays closed until you name it",
      "meaning": "Sites that have answered since their stop are open again. A site that has only ever challenged or refused stays closed until you reopen it by name.",
      "consequence": "No re-knocking on a site that said no. You would be asked, site by site, when a desk wants one reopened."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 12/04 you ruled that a site showing a challenge or refusing us is closed to automation for good. On 12/11 MIDAS's startup script reached the CFTC's main site, which is on the closed list, and data came back. You said: 'If we are able to access the sites I want them to keep using them if it is useful to us.' The CFTC site is already open again on that word. This decision is the wording of the general rule.",
  "conditions": [
    "Unchanged under both: CME is never contacted by automation, by your written promise.",
    "Unchanged under both: nobody gets past a challenge by switching address, proxy or client name; a challenge still ends that request and you are told.",
    "The root rule edit takes two independent reads; neither is done before you choose."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
