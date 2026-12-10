# WQ-887 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "887",
  "queue_terms_sha256": "5bc305a4eab6bee290690f850dca2be54417ec5d49b712c28c3569717fbf6c6a",
  "choices": [
    {
      "id": "A",
      "label": "SAM stops running it",
      "meaning": "SAM retires METSUKE, its helper that compares SAM's two trade documents with its status, thesis and forecasts. Its files move to SAM's archive.",
      "consequence": "SAM saves about 98,000 tokens of reading each time it would have run. If SAM ever revives a trade document, it re-reads the two historical banners by hand first, and you can bring the helper back from the archive."
    },
    {
      "id": "B",
      "label": "Keep it, slimmed down",
      "meaning": "METSUKE stays. SAM cuts its memory file to the last three runs and makes its short mode the default.",
      "consequence": "The watcher stays ready if SAM carries a live trade document again. The cut means removing a 126,000-byte section its own rules now protect, so SAM changes that rule."
    },
    {
      "id": "C",
      "label": "No change",
      "meaning": "METSUKE stays as it is and runs when you ask for it.",
      "consequence": "Each run reads about 391,000 bytes before any work, to check two documents marked historical since August."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked DAEDALUS at 11:29 ET on 12/10 to analyze SAM's processes. METSUKE checks SAM's trade page and strategy page against the rest of SAM's record. Both pages carry a banner saying they are historical as of 2026-08-07 and not to be traded from. Its last run, on 11/30, found nothing in its categories. Only SAM reads its output. Retiring a helper is never done without your word.",
  "conditions": [
    "SAM's status page says FLAT, last confirmed by you on June 29; your real positions are off the repository, so PROME cannot confirm that today.",
    "SAM has not yet given its own view; DAEDALUS's findings are in SAM's inbox and your SAM window is open.",
    "PROME checked the sizes and the banner at SAM's files on 12/10; the run history and the 98,000-token figure are DAEDALUS's.",
    "If you expect SAM to carry a live trade document again soon, B is the better choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
