# WQ-842 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "842",
  "queue_terms_sha256": "3a49a2777cd08573a2ae6aa4dd76660bc3b21b57b4496aa24d648c4497dbe6c0",
  "choices": [
    {
      "id": "A",
      "label": "History-only trim, accept the size",
      "meaning": "Remove eleven pieces of edit history and ruling provenance from PROME's charter (1480 bytes), each listed with where its rule still stands; no rule moves.",
      "consequence": "The charter lands near 26541 bytes, under its 32,550 budget but still over the 75% rotation trigger; that flag is accepted and the row closes. One blind read after the edit."
    },
    {
      "id": "B",
      "label": "Also move three procedures out",
      "meaning": "A, plus the desk-spawn preflight, the repair rule and the spawn-closeout rule move word for word into the manuals read at those moments, each leaving a one-line pointer.",
      "consequence": "The charter ends under the stop line. Three live rules leave the always-loaded file; two reads are needed before and after."
    },
    {
      "id": "C",
      "label": "Leave it",
      "meaning": "No edit to the charter.",
      "consequence": "The rotation flag is accepted as it stands and the row closes."
    }
  ],
  "recommended_choice_id": "A",
  "context": "PROME's own instruction file has been over its rotation trigger since 11/04. It is under its hard size budget, so nothing fails. Almost everything left in it is a working rule, so removing history alone cannot bring it under the line.",
  "conditions": [
    "Nothing breaks under any option: the file is under its 32,550-byte budget, which stays binding.",
    "Under B, three rules that guard against duplicate desk sessions, unverified repairs and desks going dark unasked would no longer be in the file that is always loaded; PROME's own record is that rules moved away from where the work happens stop firing.",
    "One removed item is Will's own sentence behind the expiry-reminder pause; the pause and its pointer stay, the sentence survives only in git history and the 10/20 records.",
    "This is PROME's own charter, so no edit is made before Will's word."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
