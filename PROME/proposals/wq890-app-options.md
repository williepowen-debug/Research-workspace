# WQ-890 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "890",
  "queue_terms_sha256": "dc7bc2ee2b71b7e49b5d8094ea02dcb6979f3bf32e64a58cea3c56d4c37b9edb",
  "choices": [
    {
      "id": "A",
      "label": "Apply it; SAM starts runs when due",
      "meaning": "The KURA redesign is applied at SAM. SAM starts a routine run itself when one is due (7 days since the last, with new material) and a full run about every 30 days, both on Opus.",
      "consequence": "SAM commits the changeover in its repair session. The first run under it only proposes. DAEDALUS reports after three runs: bytes read, asks applied and declined, errors caught and introduced. A second desk gets a workbook helper only after that report. Standing cost: an Opus run about weekly that nobody asks for."
    },
    {
      "id": "B",
      "label": "Apply it; runs start only on your word",
      "meaning": "The redesign is applied at SAM, but each KURA run still waits for you to ask.",
      "consequence": "The smaller runs and the single backlog table arrive. The wait that held the last three runs for your ask stays."
    },
    {
      "id": "C",
      "label": "Decline",
      "meaning": "KURA stays as it is.",
      "consequence": "SAM's repair of KURA's clean-up tool returns to its list. A run keeps reading about 727,000 bytes before one new fact."
    }
  ],
  "recommended_choice_id": "A",
  "context": "KURA is the helper that keeps SAM's knowledge base. Its rules are sound and are kept. A run now reads 726,746 bytes before looking at one new fact, finished items are never marked closed, and its last three runs each started only because you asked. DAEDALUS designed a redesign on your word of 12/10 (\"Okay lets work on upgrading/improving KURA first.\"); SAM, the owner, supports it with additions that are folded in. It cuts a routine run to about 103,000 bytes and replaces three prose backlogs with one table.",
  "conditions": [
    "Not tested: no KURA run has been made under the new instructions, and no independent reader has checked the design.",
    "The routine run sees a shortened view of the knowledge base (92 of 206 entries cut short) and must search the full table before proposing. Unproven until the first run.",
    "This morning's best catches came from a full read. The monthly full run keeps that; the routine run alone would not have found them.",
    "Under A, SAM starts its helper without your ask, only while a SAM session is open. It is not an unattended run.",
    "The cost under A is an Opus run about weekly, each roughly one seventh the size of today's runs. Not measured in dollars.",
    "The changeover sorts KURA's whole backlog into done and still open. SAM rules on every item and nothing is deleted."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
