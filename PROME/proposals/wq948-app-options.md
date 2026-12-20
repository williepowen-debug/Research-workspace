# WQ-948 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "948",
  "queue_terms_sha256": "03cf84bcda10f7e668e7a47de7e509f0dfe1329945c8494b59063dddc6135428",
  "choices": [
    {
      "id": "A",
      "label": "Push it to GitHub",
      "meaning": "PROME pushes the branch to GitHub at the next desktop session, as a branch beside master.",
      "consequence": "The old commits survive a loss of the desktop. Nothing on master changes."
    },
    {
      "id": "B",
      "label": "Keep it on the desktop only",
      "meaning": "Leave it as it is now.",
      "consequence": "If the desktop's copy of the repository were lost, the old commits would be gone. This is also what happens with no answer."
    },
    {
      "id": "C",
      "label": "Delete it",
      "meaning": "Delete the branch. The rebased history on master is the record.",
      "consequence": "The old commits become unrecoverable. This is the only choice that cannot be undone."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 12/11 a rebase of the shared history gave new hashes to the commits before it. The old ones are kept in a branch named backup/pre-rebase-2026-12-11 that exists only on the desktop and was never pushed. The push has waited for your yes since 12/11 and was never a row until now. The old-to-new hash map for that rebase is AGENTS/BRENT/research/2026-12-11_cot18/rebase_hash_map.tsv. PROME recommends A: it costs nothing, changes nothing on master and makes the copy survive the desktop.",
  "conditions": [
    "Not checked from the laptop: PROME cannot see the desktop's branch from here, so that it still exists, and what exactly it holds, rest on the 12/11 and 12/12 session notes. PROME checks it at the desktop before acting on any answer and tells you if it differs.",
    "Nothing is known to need the old commits: no row or desk has asked for one since 12/11. That is PROME's reading of its notes, not a search of every desk."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
