# WQ-979 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "979",
  "queue_terms_sha256": "0f4a6e47978e61e098d7ced59ae6e003278b728d4b23d3020804d6df82b21be2",
  "choices": [
    {
      "id": "A",
      "label": "Allow the one line",
      "meaning": "PROME changes one line of the levels page so it reads a call's registration date from the new column name (Date_Made) and falls back to the old one (Date). One independent read of the result before the page uses it. PROME recommends this.",
      "consequence": "DAEDALUS can move KREW's and QUBE's prediction ledgers to the one form without the levels page losing each call's registration date. The price reader and the missing-day logic of row 976 are not touched."
    },
    {
      "id": "B",
      "label": "No change",
      "meaning": "The levels page's code stays exactly as it is.",
      "consequence": "KREW's and QUBE's ledgers stay on the old column name and out of the one form for now. DAEDALUS keeps holding them."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The one prediction form you approved (row 974 A) renames a ledger's date column to Date_Made. The levels page reads that date at PROME/tools/levels_page.py line 566 under the old name. DAEDALUS asks for the line to accept either name and is holding KREW's and QUBE's ledgers until it is in. You barred further edits of this file's reader on 12/21, and the 12/23 repair (row 976) is at its three-read ceiling, so the change needs your word.",
  "conditions": [
    "The levels page is not published tonight either way. The first valid build is 12/24 after 16:30 ET.",
    "The line number is DAEDALUS's. PROME read line 566 at the file and it is the registration-date read.",
    "Under A the one read is a new, bounded read of this one line; it does not reopen row 976's repair."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
