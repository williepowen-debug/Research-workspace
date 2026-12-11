# WQ-896 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "896",
  "queue_terms_sha256": "2755f1c8314a1bf5bf3673107e202d5d92ca28c01643c687ac9b94414e38935e",
  "choices": [
    {
      "id": "A",
      "label": "No change",
      "meaning": "Cards keep their proof conditions; a trade without proof stays your own per-card choice, as now.",
      "consequence": "Nothing changes. Over the last 14 weeks the proof conditions cost about 2,440 dollars on four cards and avoided about 1,525 dollars on five, by TERRY's count."
    },
    {
      "id": "B",
      "label": "Small starter, add on evidence",
      "meaning": "A card may split its 500 dollar limit: a starter of at most 250 dollars goes on when a desk's dated view and the card's price condition are both met; the rest is added only when the evidence arrives.",
      "consequence": "All open starters together risk at most 750 dollars. Every starter's odds are logged and graded. You still approve every card. TERRY's back-test: about 700 to 900 dollars better over the same stretch, with two losing starters."
    },
    {
      "id": "C",
      "label": "Full size on price and date",
      "meaning": "Evidence leaves the entry test; a card enters at full size on its price condition and date, and evidence decides only holding longer or going above 500 dollars.",
      "consequence": "Captures the full misses of the last 14 weeks; doubles every loss when the view is wrong; drops the one condition that carries information about the cause."
    }
  ],
  "recommended_choice_id": "B",
  "context": "You said on 12/11 that for months trades were held back for lack of proof, and that mistakes are acceptable because the operation calibrates from them. TERRY audited its record since 9/1: 28 cards written, 8 approved by you, 5 reached their trigger, 1 filled on the card's own terms. The bearish cards required the cause to show first (a credit spread, a credit-protection price, bank-credit evidence); prices fell first and the cards never went on. TERRY's diagnosis: with one spread costing 300 to 490 dollars against a 500 dollar limit, every entry was all-or-nothing, so every card waited for certainty.",
  "conditions": [
    "PROME's recommendation changed at 2026-12-11 12:33 ET: hold this ruling for TERRY's revised draft, due about 14:15 ET on 12/11. CATO's independent review supports B's direction and found five fixable defects in B as drafted; it prefers fixing the ordinary recommendation first, with the starter as an optional bounded trial.",
    "The whole sample is one falling market of 14 weeks, about two independent bets. In a rising or choppy market the proof conditions would likely have looked right, and B would lose 250 dollars at a time.",
    "In plain dollars waiting came out about even on cards (about 3,870 forfeited on 9 cards against 3,550 to 4,320 avoided on 15), but these are hold-to-today comparisons at assumed fills that ignore each card's own harvest, kill and time-stop lines: hypothetical, not profits the rules prevented.",
    "The option values are vendor screen prices at 12:13 ET on 12/11, not closes and not your broker's marks. PROME checked ten underlying closes against its own pull; it did not check the option values, the counts or the back-test.",
    "B would not have touched the largest blocks that were not proof conditions: your own declines and TERRY's pass on an October S&P put spread.",
    "B adds a rule, and you have asked for fewer. You can already take a starter by hand at any size; B mainly changes what TERRY's cards say.",
    "TERRY's draft leaves one point for you inside B: whether its sizing gate applies to the starter or only to the add. TERRY leans only to the add.",
    "No trade is placed by this ruling. Every card still needs your approval."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
