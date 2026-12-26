# WQ-991 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "991",
  "queue_terms_sha256": "d65ec55fc8b8e9d9d36eb8144ac782fa812c6a6745f084ff22681e91a2eb2d63",
  "choices": [
    {
      "id": "A",
      "label": "Test first",
      "meaning": "PROME makes ONE call to the Reply tool, naming a message that does not exist. It cannot send anything: there is no message to reply to. PROME reports whether an approval prompt reached you. PROME recommends this.",
      "consequence": "If you were prompted, your claude.ai setting reaches sessions here and Send and Reply are covered everywhere, helpers included. If you were not, PROME drafts a settings rule that asks you before Send, Reply or Forward runs in any session on this machine, and shows it to you before any settings file is touched."
    },
    {
      "id": "B",
      "label": "No test; draft the settings rule",
      "meaning": "PROME drafts the settings rule now and shows it to you. No mail tool is called.",
      "consequence": "You get the rule's exact text to approve. Whether your own connector setting already does the job stays unknown."
    },
    {
      "id": "C",
      "label": "Leave as is",
      "meaning": "Nothing is tested and no settings file changes.",
      "consequence": "Your claude.ai setting, the written rules and the desk definition stay the only controls, and it stays unknown whether a send from a session here would stop for you."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked on 12/25 whether the mail rule is still an issue, and sent a screenshot: on claude.ai the Gmail connector is set to Needs approval for 'Send email message' and 'Reply to email'. Move to Trash, labels and spam show Always allow. Forward, which also sends mail, is above the visible part of the list. PROME cannot tell from this laptop whether that setting is enforced in sessions here: no settings file restricts a mail tool, its session runs with approval prompts switched off, and all 31 Gmail tools are offered to it.",
  "conditions": [
    "The documentation was read by a helper, not checked at the pages by PROME. As the helper read it: an organization's approval setting on a connector tool is enforced in terminal sessions, but for a personal 'Needs approval' setting that is not documented, and one sentence says such a tool can be used without asking in auto mode.",
    "Your hands, no test needed: scroll up in the Permissions list and check Forward. It sends mail to any address and was not visible in the screenshot.",
    "A settings file is machine-local. A rule added on the laptop does not exist on the desktop until the same change is made there.",
    "Separate and unchanged whatever the test shows: a desk reads mail only in its own folder and writes summaries, never email bodies, because the repository is public; no desk reads Drive or Calendar; the desk definition keeps withholding trash, labels and file sharing. PROME has called no mail tool and will not before your word."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
