# WQ-935 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "935",
  "queue_terms_sha256": "f9111a6fe7413d97fe086ac8f03b5ae8f5ce3639226da4afe873b87a2be2931f",
  "choices": [
    {
      "id": "A",
      "label": "One clause added",
      "meaning": "The hand-off sentence also asks for the earliest event the desk can name for that company or borrower that could make investors start to price it (a guidance change, a reserve build, a refinancing or rating step, a management statement), with its date, or \"undated\", or \"none seen\".",
      "consequence": "One more clause in each finding sent to TERRY, about 150 in the two weeks sampled. No new form, file, calendar or check. PROME re-samples once about 1/15/2027 and the clause comes out if nothing changed."
    },
    {
      "id": "B",
      "label": "A, plus TERRY keeps undated events",
      "meaning": "A, and TERRY is asked to keep a named early event that has no date as the wait condition on its existing worth-a-look list, instead of answering \"no dated catalyst\".",
      "consequence": "Adds a duty inside TERRY. It rests on one verified case."
    },
    {
      "id": "C",
      "label": "No rule",
      "meaning": "No change to the sentence. PROME joins earlier events across desks in its own routing and re-samples about 1/15/2027.",
      "consequence": "Fixes only the cases where another desk already held the date."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Today the hand-off sentence you ruled on 11/16 (row 696) asks a desk for one clock: what the evidence implies and over what horizon. Desks answer with the reporting date. In a two-week sample, 20 of 148 findings (13.5%) said outright that prices could move at a different time from the numbers. TERRY's own checklist already asks what forces repricing, but only for a proposed card, and 189 of 253 answers were NO CARD. PROME recommends A: the gap is at the hand-off, not inside TERRY, and one clause in a sentence desks already write is the smallest change that closes it. B can follow if the re-sample shows undated events still being dropped. Nothing waits on this. Proposed text: PROME/proposals/2026-12-16_wq935-anticipation-catalysts-PROPOSAL.md; evidence: PROME/reports/2026-12-16_anticipation-catalysts/REPORT.md.",
  "conditions": [
    "The sample was coded by one reader with no second rater, mostly from trimmed text; its 83% and 45% figures are upper figures.",
    "The Flagstar case does not show that an earlier position would have paid: the stock fell from 10.93 dollars (10/23) to 9.13 dollars (12/11) while the bank fund fell too, cause not established; insiders and Liberty (about 50.1 million dollars, 12/11 to 12/15) were buying; TERRY's NO CARD reasons there were price, a thin option chain and clustering, which a catalyst line alone would not have changed.",
    "PROME's own miss is part of the evidence: on 12/12 FLG told PROME the market might know of a Q4 reserve build, a buyback stop or a loan sale at a loss, with no evidence for it, and PROME's packet to TERRY that day left that line out.",
    "TERRY and the desks have not been asked. TERRY reads the wording before it binds.",
    "Risk: desks fill the clause with public calendar dates, which is why the wording asks for the company's own event.",
    "A does not touch the undated-event case or TERRY's NO CARD answers.",
    "The edit adds a requirement to a manual, so it takes two independent reads after your word; neither has been run."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
