# WQ-944 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "944",
  "queue_terms_sha256": "bfdb045494cd78dc0ef6f887e471ce87a249d6b7b4ced3918a71d3e9e129b43f",
  "choices": [
    {
      "id": "A",
      "label": "Both fixes",
      "meaning": "The weeks holding Christmas Day and New Year's Day neither count toward the two light weeks nor break a run. For January closes the step-down line is 350 minus the index step.",
      "consequence": "A modelled figure (a range 11 bp wide) goes into a line you set, for one month. BOND proposed this first and withdrew the January half on 12/19."
    },
    {
      "id": "B",
      "label": "Leave both rules as written",
      "meaning": "BOND grades both rules literally and prints the arithmetic beside the score.",
      "consequence": "The score can reach its top on an empty holiday calendar with no market freeze, and can step down in January helped by index arithmetic. This is also what happens with no answer."
    },
    {
      "id": "C",
      "label": "Holiday fix only",
      "meaning": "The two holiday weeks neither count nor break a run. The January line stays 350, with LIQUID's range printed beside any step-down close dated 1/04 or later.",
      "consequence": "No new number enters a line you set. The January arithmetic is shown, not corrected."
    }
  ],
  "recommended_choice_id": "C",
  "context": "BOND's junk-bond stress score (VX-BND-02, one of seven parts of its 35-point composite) reads 4 of 5 because the high-yield spread is above 350 bp (371 on 12/17). Two of your rulings set its moves: UP to 5 if junk-bond issuance is under 3 billion dollars for two weeks running (row 761 A), DOWN to 3 after two closes at or below 350 (row 832 B). Neither names a holiday or an index change. Up: the Christmas and New Year weeks normally see almost no issuance, so the score could reach its top with no market freeze. Down: when Optimum's bonds leave the index on 12/31 the spread falls about 8 to 19 bp by arithmetic (LIQUID's model); from 371 that is 352 to 363, so a further 2 to 13 bp of real tightening would let arithmetic finish the step down. BOND and PROME both recommend C: the holiday fix is a calendar fact with no new number; the January fix would put a model range into a line you set, when the basket change is permanent, and printing the arithmetic gives the same warning without a moving line. BOND changes neither rule itself. Needed by 1/04/2027.",
  "conditions": [
    "Nothing is keyed to this score: no position, card or prediction. The composite (18 of 35) moves one point either way.",
    "That holiday weeks are near-empty is BOND's general knowledge; no base rate was computed.",
    "LIQUID's 8 to 19 bp range is wide because how the index prices a defaulted bond is unverified (the provider's site refused it on 12/18). No published figure isolates the one-day step, so it can only be modelled.",
    "The 1/04 date is BOND's. The up-move could bind sooner than 1/04, about 12/28, if the week to 12/18 was also under 3 billion dollars. That week was not posted at 10:21 ET 12/19; the two weeks before it were 6.4 billion and nearly 8 billion dollars."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
