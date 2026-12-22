# WQ-959 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "959",
  "queue_terms_sha256": "874ef8b057a66e254acd012a5240cdf3cce3d02435e014edece86196c811734f",
  "choices": [
    {
      "id": "A",
      "label": "Approve the conditional order",
      "meaning": "One SMH Jan-15-2027 420/400 put spread at a broker net debit of $4.50 or less, only after VULCAN names a material hit from the export bill and only on a session when SMH is above its prior close, Wed 12/23 through Fri 1/08.",
      "consequence": "Maximum loss about $451, maximum gain about $1,549. The order is your hand at the broker after a live price; it may never fill. You grant two exceptions: a fill on this card, and approving a card that has not fired. VULCAN's read on 12/22: the first condition is NOT met, about 10% that it is by 1/08."
    },
    {
      "id": "B",
      "label": "Reject",
      "meaning": "No chip order under this card.",
      "consequence": "$0. TERRY, who built the card, now recommends this. The idea reopens as a new card, freshly priced, if a tool maker puts a number on the hit or VULCAN names a material one; its odds stay locked and it is graded either way."
    },
    {
      "id": "C",
      "label": "Send it back for rework",
      "meaning": "TERRY rebuilds the card; say what to change (strikes, cap, window, size).",
      "consequence": "No order until a reworked card returns to you."
    },
    {
      "id": "D",
      "label": "Leave it unapproved for now",
      "meaning": "No approval tonight. The card stays on TERRY's list, not fired. It comes back to you only if VULCAN names a material hit from the export bill inside the window (through Fri 1/08).",
      "consequence": "$0 and no exception granted. VULCAN puts about 10% on naming a hit by 1/08. If the window ends first, the card lapses and is graded either way."
    }
  ],
  "recommended_choice_id": "B",
  "context": "A bearish bet that the chip export law is a real hit to chip earnings. Chip stocks (SMH) fell 4.74% on 12/22. TERRY built the card under your follow-through rule (row 898 C), from its own 12/17 listing, and first recommended waiting. VULCAN read the bill on 12/22: it passed both chambers and is not signed; the hit to Nvidia is immaterial on its filed figures; the four chip-tool makers (16.5% of SMH) could be hit, but none says how much of its China business is caught. So the card's first condition is NOT met. TERRY then changed its own recommendation to PASS: any real hit lands in chip-tool makers over two to four quarters, and this spread expires 1/15. PROME has no view on the trade; B follows the builder.",
  "conditions": [
    "VULCAN's odds that it names a material hit by 1/08: about 10%, subjective. What would settle it: a signature, then a tool maker's own number.",
    "The bill is not law. VULCAN puts 0.85 on law by 1/15; if the president received it 12/23 or later and does not sign, it dies with this Congress. A veto voids the card.",
    "No desk says chip shares fall. VULCAN holds no view on the share price; the earlier view is TERRY's own.",
    "TERRY claims no edge: options imply about 30% at or below break-even, past data about 15%.",
    "The bill as the cause of the 12/22 fall is a candidate, not established. Chip stocks are still 8.4% higher than five sessions ago and have swung both ways.",
    "Prices are a vendor screen after the close; a broker quote is required at the order. No sell or roll plan is written."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
