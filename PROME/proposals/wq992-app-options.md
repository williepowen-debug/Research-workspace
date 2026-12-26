# WQ-992 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "992",
  "queue_terms_sha256": "a45ecd8d2aec0289519645576392486d58fc00e7921bd7dd609c93becffff642",
  "choices": [
    {
      "id": "A",
      "label": "Ask me first",
      "meaning": "PROME adds a rule to this laptop's own settings file: before Send, Reply or Forward runs in any session on this laptop, you are asked. PROME recommends this.",
      "consequence": "One blind read of the plan, then the one edit, then the test: the same harmless call must stop at your prompt, and a helper's call must stop too. If the test fails, PROME tells you and the fallback is the full block, on your word. The desktop needs the same edit in a desktop session."
    },
    {
      "id": "B",
      "label": "Block it fully",
      "meaning": "The same three tools are blocked outright. No session on this laptop can send, reply to or forward mail at all.",
      "consequence": "Stricter and simpler. When you want mail sent, you send it yourself or from claude.ai, where your Needs approval setting applies. Same reads and the same test."
    },
    {
      "id": "C",
      "label": "Leave as is",
      "meaning": "No settings file changes.",
      "consequence": "It stays unknown whether a send from a session on this laptop would stop for you. The written rules and the desk definition stay the only controls here."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You approved a test on 12/25: one Reply call naming a message that does not exist. Nothing was sent. The mail connection refused the made-up identifier before anything else happened, so the test does not show whether your claude.ai setting (Send and Reply: Needs approval) reaches sessions on this laptop. A conclusive test would need a real message, where a reply could really send. PROME proposes to stop testing that setting and put the rule in this laptop's own settings file, where it can be proven without sending anything. Draft: PROME/proposals/2026-12-25_wq992-mail-send-rule-PROPOSAL.md.",
  "conditions": [
    "The documentation behind this was read by a helper, not checked at the pages by PROME. The test after the edit is what establishes that the rule works here.",
    "Sessions already running when the file changes keep their old settings until they are restarted, as far as PROME knows.",
    "Not covered: trash, labels and drafts in mail, file sharing in Drive, and Calendar invitations (an invitation emails its guests). Say so if you want any of them in the rule.",
    "Under 'Ask me first', what a desk working in the background does when the prompt appears (waits for you, or is refused) is not known yet and is part of the test."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
