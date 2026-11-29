# WQ-765 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "765",
  "queue_terms_sha256": "0532732353d6a3b908939660113ef9360d999bf855eba711c723ac93d7bf6b47",
  "choices": [
    {
      "id": "A",
      "label": "Make the repository private",
      "meaning": "The GitHub repository stops being visible to the public. PROME can do it with one command on your word, or you can do it in GitHub's settings.",
      "consequence": "The CME files, the three exposed credentials and everything else leave public view at once. Anyone you gave the public link to loses access. Copies or forks made before now are not affected."
    },
    {
      "id": "B",
      "label": "Keep it public, remove the CME files",
      "meaning": "BRENT removes the CME bulletin PDFs and settlement downloads from the current version of the repository.",
      "consequence": "The files stop appearing in the current version but remain readable in the repository's history."
    },
    {
      "id": "C",
      "label": "Leave it as it is",
      "meaning": "Nothing changes.",
      "consequence": "CME's files stay publicly readable, and the email to CME should then not say the data was only for your own use."
    }
  ],
  "recommended_choice_id": "A",
  "context": "GitHub reports the research repository as public. It holds 18 data files with CME in their names, 5 of them CME's own daily bulletin PDFs, saved by the oil desk in October. CME's terms, as summarised by a web search, allow personal use only and forbid passing the data on. This surfaced while checking an email to CME about the block on this machine.",
  "conditions": [
    "$0. No trade.",
    "PROME does not know whether you keep the repository public on purpose, for example as proof of work or for a job application.",
    "Unknown: whether anyone has already copied or forked it.",
    "CME's terms are quoted from a search summary, not read at CME's site, and PROME is not a lawyer.",
    "The three credentials of row 718 should be cancelled whichever you choose.",
    "The CME email stays an unsent draft until this is settled."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
