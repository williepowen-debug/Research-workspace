# WQ-959 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "959",
  "queue_terms_sha256": "7945e7fc82dfa08fa68022ac54d040055cb7445b35d6bc3d41c156ffd0596be2",
  "choices": [
    {
      "id": "A",
      "label": "Approve the conditional order",
      "meaning": "One SMH Jan-15-2027 420/400 put spread at a broker net debit of $4.50 or less, only after VULCAN names a material hit from the export bill and only on a session when SMH is above its prior close, Wed 12/23 through Fri 1/08.",
      "consequence": "Maximum loss about $451, maximum gain about $1,549. The order is your hand at the broker after a live price; it may never fill. You grant two exceptions: a fill on this card, and approving a card that has not fired."
    },
    {
      "id": "B",
      "label": "Reject",
      "meaning": "No chip order under this card.",
      "consequence": "$0. The idea stays on TERRY's list with its odds locked and is graded either way."
    },
    {
      "id": "C",
      "label": "Send it back for rework",
      "meaning": "TERRY rebuilds the card; say what to change (strikes, cap, window, size).",
      "consequence": "No order until a reworked card returns to you."
    },
    {
      "id": "D",
      "label": "Decide after VULCAN's read",
      "meaning": "Hold the decision until VULCAN has read the export bill and said whether it is a material hit to chip holdings.",
      "consequence": "The card cannot fire without that read anyway. The row comes back to you with VULCAN's read beside it."
    }
  ],
  "recommended_choice_id": "D",
  "context": "A bearish bet that the chip export law is a real hit to chip earnings. Chip stocks (SMH) fell 4.74% on 12/22. TERRY built the card under your follow-through rule (row 898 C), from its own 12/17 listing, and recommends waiting. Its gate is VULCAN's read of the bill, which does not exist yet; PROME woke VULCAN for it on 12/22. PROME has no view on the trade; D is a suggestion on timing only.",
  "conditions": [
    "No desk says chip shares fall. VULCAN, the owning desk, is silent on direction; the earlier view is TERRY's own.",
    "TERRY claims no edge: options imply about 30% at or below break-even, past data about 15%.",
    "The bill as the cause of the fall is a candidate, not established. It passed 331 to 0 and is not reported signed, so a signature may already be priced; a veto voids the card.",
    "Chip stocks are still 8.4% higher than five sessions ago and have swung both ways.",
    "Prices are a vendor screen after the close; a broker quote is required at the order. No sell or roll plan is written."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
