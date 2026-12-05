# WQ-847 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "847",
  "queue_terms_sha256": "bedc6fce0b808752439f483833bb11fa5a636e48054ce035fba64e97b938d9f5",
  "choices": [
    {
      "id": "A",
      "label": "Default again; recorded refusals stay off",
      "meaning": "Scripts may use a browser-style name by default. Any site that has refused, challenged or blocked this machine, or asked in writing, stays off.",
      "consequence": "Little comes back beyond Yahoo's option and company data. No site that said no is approached under another name."
    },
    {
      "id": "B",
      "label": "Also one retry where only the honest name was refused",
      "meaning": "As A, plus one try under the browser-style name at sites that gave a bare refusal to the honest name. A challenge, CAPTCHA, block page or second refusal ends it for good.",
      "consequence": "Some lost sources may come back. This is what today's rule calls getting past a block, with a real chance of harder bans."
    },
    {
      "id": "C",
      "label": "Yahoo only",
      "meaning": "Only the Yahoo price library keeps its browser-style default. Everything else stays on the honest name.",
      "consequence": "Nothing changes from tonight."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You said other pages should go back to the browser-style name where they are not asking us to stop. The open point is whether a bare refusal of the honest name counts as being asked to stop.",
  "conditions": [
    "This reverses the honest-name switch you ruled on 11/23 (24 desks, 66 scripts).",
    "CME stays untouched under every option; SEC keeps its required contact string; no proxies or address rotation.",
    "CME hard-blocked this machine's address after automated reads; some sites refused both names.",
    "PROME has not measured how many refused sites would answer a browser-style name."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
