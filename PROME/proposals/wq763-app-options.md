# WQ-763 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "763",
  "queue_terms_sha256": "914bab371bc9308e586eb0670f07c274c2a1015133ab28db62136e2f10e33963",
  "choices": [
    {
      "id": "A",
      "label": "You capture one CME settlement",
      "meaning": "You open CME's settlements page for December gold in your own browser and save or screenshot one day since 11/10. MIDAS grades on that. The rule's wording does not change.",
      "consequence": "On any listed day since 11/10 the gold score drops from 4 to 2 and the metals total from 13 to 11. It needs a capture from you now, and again whenever the rule is next read near the line."
    },
    {
      "id": "B",
      "label": "Accept the vendor pair, labelled as a copy",
      "meaning": "The rule's source becomes the vendor's daily close for December gold, cross-checked against a second published 'settle' figure where one exists, and carried as a copy, not an exchange record.",
      "consequence": "The gold score drops from 4 to 2 and the metals total from 13 to 11 today. No capture from you is needed. The two vendor sources may share one feed, so this is weaker proof than the exchange's own page."
    },
    {
      "id": "C",
      "label": "Keep as is",
      "meaning": "No source is named. The rule stays ungraded.",
      "consequence": "The gold score stays 4 and the total 13, with vendor prices on the other side of the line since 11/10."
    }
  ],
  "recommended_choice_id": "B",
  "context": "MIDAS's rule lowers its gold score from 4 to 2 when December gold settles below $4,050 with the 10-year real yield at 2.40% or more, and says no such grade is certified from a vendor price alone. It has waited since 10/23. Vendor prices have been below the line every session from 11/10 to 11/27 ($3,639.60 on 11/27) with the real yield at 2.73% to 2.92%. CME's site refuses this machine.",
  "conditions": [
    "$0. No trade. A lower gold score says gold's stress signal is easing; it is not a trade signal.",
    "MIDAS prefers A and offers B as its second choice; PROME recommends B.",
    "December gold stops trading in late December, so the rule needs a later contract whichever source you choose.",
    "The rule does not say whether a drop latches: on vendor prices it would have read 4 again on 11/04 to 11/09.",
    "PROME did not recompute MIDAS's figures."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
