# WQ-940 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "940",
  "queue_terms_sha256": "b12061e1e236d1c28d7dcc2be517ea7959505a61e79e73b2ea303db8c8184a39",
  "choices": [
    {
      "id": "A",
      "label": "Nobody for now",
      "meaning": "No desk owns uranium and no desk publishes a uranium figure. The question is reopened if a finding or a trade idea needs one.",
      "consequence": "A uranium supply shock (a Russian enriched-uranium cut-off, a Kazakh output cut) would reach you only as news on WALTER's board, with no desk grading it."
    },
    {
      "id": "B",
      "label": "MIDAS",
      "meaning": "Uranium joins the metals desk's mined-commodity work (supply, inventories, price structure), by a charter edit.",
      "consequence": "One standing duty added to MIDAS. No money."
    },
    {
      "id": "C",
      "label": "WATT",
      "meaning": "One desk holds both the power-demand side and the fuel side, by a charter edit.",
      "consequence": "One standing duty added to WATT. No money."
    },
    {
      "id": "D",
      "label": "HAWK, sanctions side only",
      "meaning": "The geopolitical synthesis desk takes only the sanctions and enrichment-supply side, by a charter edit.",
      "consequence": "One standing duty added to HAWK. Price and mine supply stay unowned. No money."
    }
  ],
  "recommended_choice_id": "A",
  "context": "No desk owns the uranium market today (price, mine supply, enrichment, the fuel funds). WATT's thesis file named MIDAS as owner; MIDAS says its charter does not cover uranium, and PROME's search of the roster, the routing page, the desk charters and your past rulings found no owner and no ruling (searched 12/18). WATT holds the power-demand side (reactor restarts, nuclear power contracts for data centers, load forecasts) and has already corrected its file: it publishes no uranium-demand number until an owner is named. PROME recommends A: nothing in the book is a uranium position and no card or thesis line depends on a uranium number, so a new duty would have no consumer today. Nothing waits on this.",
  "conditions": [
    "PROME's finding of no owner is a search result (roster, routing page, charters, past rulings, 12/18), not proof that no ruling exists.",
    "Under A the cost is coverage: a supply shock arrives as ungraded news."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
