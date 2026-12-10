# WQ-884 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "884",
  "queue_terms_sha256": "d1c7a86be53e55821da3d428606ec8e4ec3e8cf7cec86bc8d58e4a014aed0e57",
  "choices": [
    {
      "id": "A",
      "label": "Remove it from the 20 current files",
      "meaning": "Your address is replaced with a placeholder in every current file that holds it (38 places), each owner editing its own files.",
      "consequence": "PROME edits its own 8 files now, including nine old rows of the decision ledger (masked, checksum re-stamped). Desks edit theirs when next in session, by packet. PROME edits the frozen feed collector's settings file and one forum file on this word. The address stays in the repository's history and in the author line of about 16,950 older commits."
    },
    {
      "id": "B",
      "label": "Leave the files as they are",
      "meaning": "No current file is edited.",
      "consequence": "The address stays findable in the current files of a public repository. The forward rule is unchanged: no new file, command, message or log carries it."
    },
    {
      "id": "C",
      "label": "Something else",
      "meaning": "For example: only the files outside old records, or a different placeholder.",
      "consequence": "As you state."
    }
  ],
  "recommended_choice_id": "A",
  "context": "A file-by-file count on 12/10 found your personal email address in 20 current files of this repository, 38 places: old notes quoting a commit author line or an account login, old command lines, the frozen feed collector's settings file, a saved Gmail extract, two past ruling records and nine old rows of the decision ledger. Nine more files hold other people's addresses from source material and are not part of this. Nothing running today sends your address anywhere.",
  "conditions": [
    "The repository is public today: it answered a request with no credentials on 12/10.",
    "History is not rewritten and the repository stays public: you ruled both in October (row 455), and they are not re-asked here.",
    "A does not remove the address from past versions of these files or from about 16,950 older commits' author lines.",
    "A edits an add-only record (nine old ledger rows); PROME masks the address there and re-stamps the checksum.",
    "One more copy is in the private collection repository and is not counted here."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
