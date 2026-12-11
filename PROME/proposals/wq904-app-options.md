# WQ-904 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "904",
  "queue_terms_sha256": "09454eb7c2479f9258b6ef5ddeea7d25022a7e3d53a44fb39f87d5a3aebcf1c6",
  "choices": [
    {
      "id": "A",
      "label": "Base-rate odds and one line",
      "meaning": "One shared script gives TERRY the plain base-rate odds for any ticker at card time. The owning desk adds one line when TERRY asks: its evidence leans above those odds, below them, or not at all, why, and what would change that.",
      "consequence": "No new desk or page. No lean is a complete answer and never a veto. It does not make a view appear where a desk has none."
    },
    {
      "id": "B",
      "label": "Registered forecast from the desk",
      "meaning": "The owning desk registers a dated, graded forecast on the price for every instrument with a live card or a held position.",
      "consequence": "About twenty desks must produce a probability, including where their evidence may support none."
    },
    {
      "id": "C",
      "label": "Three more price-view pages",
      "meaning": "A full price-view page at three existing desks: oil at BRENT, CoreWeave at VULCAN, Western Alliance at the WAL desk.",
      "consequence": "More of a page whose value is not yet shown; DAEDALUS scaffolds three."
    },
    {
      "id": "D",
      "label": "Nothing now",
      "meaning": "Decide after DAEDALUS's review on Wed 12/16 of whether the KRE and QQQ pages earned their keep.",
      "consequence": "28 instruments keep no stated view meanwhile."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You asked why no desk had called the direction of regional banks. Only KRE and QQQ have a desk price view. Of 30 priced instruments TERRY has written cards on or that are held, 28 have none and 25 have no forecast on their own price since June. DAEDALUS recommends the small change and PROME agrees.",
  "conditions": [
    "Option A does not by itself make a view appear. Both existing price views say no directional edge beyond the base rate, so the honest line will often be no lean, and the view may still have to be yours.",
    "TERRY asked for the content of option B as a request, not a rule, and has not been asked to choose between A and B.",
    "The shared script was built for KRE and is untested on a single stock; it would be tested on one before use.",
    "DAEDALUS's counts are at least (one known card missed) and no desk trade page was read whole."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
