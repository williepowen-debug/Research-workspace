# WQ-845 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "845",
  "queue_terms_sha256": "fb6a4f0ebf3c23bd1951f8ebe0cab96e57bc0d9240e2b501335ff7f9f0f46230",
  "choices": [
    {
      "id": "A",
      "label": "Take the defaults",
      "meaning": "No purchases; two hand routines confirmed (Fannie Mae monthly, the bank-holding-company report quarterly); five losses accepted; scripts aimed at a refused source switched off or renamed.",
      "consequence": "$0. The gold score keeps grading on a labelled vendor copy; the MOVE score rests on one source; HENRY's dealer-gamma map stays dark."
    },
    {
      "id": "B",
      "label": "One at a time",
      "meaning": "PROME walks you through each row in chat.",
      "consequence": "About ten small rulings in place of one."
    },
    {
      "id": "C",
      "label": "Defaults, but price the paid routes",
      "meaning": "As A, and PROME first gets prices for CME DataMine, an ICE licence for MOVE and IBorrowDesk's API.",
      "consequence": "The three weaker sources stay as in A until the prices are back."
    }
  ],
  "recommended_choice_id": "A",
  "context": "About 135 to 140 websites have refused this machine (an estimate). Sixteen sit under something live. Eight of those have a free replacement, already sent to the desks. The rest need your word.",
  "conditions": [
    "MIDAS's gold score and its $3,317 kill line keep grading on a labelled copy of the price, not CME's settlement.",
    "VIOLET's rates-volatility score rests on Yahoo's MOVE alone, which froze for 17 sessions in July.",
    "HENRY's dealer-gamma map, an input to its regime read, has been unpublished since 11/19 and stays so.",
    "Three paid routes exist; none has a price on record.",
    "The site count and several replacement fits are inferred; three free replacements are untested."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
