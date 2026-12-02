# WQ-813 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "813",
  "queue_terms_sha256": "9bf30ee4a0e5d2d08903cdfc91be5f996e1881cc2531d6720118841f940e94a5",
  "choices": [
    {
      "id": "A",
      "label": "Build it with the instrument view",
      "meaning": "The new desk keeps the KRE archive and also holds the view on KRE itself: direction, horizon, levels, odds, what would prove it wrong. It consults REGINALD and the other research desks, registers its own graded calls, and hands TERRY a one-page view.",
      "consequence": "Research desks stay in research mode. TERRY alone constructs the trade and you approve the card. KRE trades get a desk whose thesis can be graded."
    },
    {
      "id": "B",
      "label": "Build the archive desk only",
      "meaning": "The new desk owns your saved images, the study archive, the fund's own history and trend series, and writes REGINALD one short brief. It holds no view and makes no calls.",
      "consequence": "REGINALD is relieved of the archive work. The step from research to a trade view stays where it is today."
    },
    {
      "id": "C",
      "label": "Do not build",
      "meaning": "No new desk. The KRE archive stays in REGINALD's folder.",
      "consequence": "KRE archive work keeps landing in REGINALD's or PROME's window, with no working owner."
    }
  ],
  "recommended_choice_id": "A",
  "context": "You said REGINALD has too much going on, and that agents find it hard to switch from research mode into trade mode. DAEDALUS's amended proposal makes the KRE desk the place research turns into a view on the instrument. Nothing is built yet.",
  "conditions": [
    "The desk needs a human first name from you, not KRE.",
    "Two desks would hold a call on KRE: REGINALD keeps its own KRE price line (under $60). The proposal does not yet say whose call TERRY uses when they disagree.",
    "TERRY's QQQ record of 2026-08-04 found the losses were not coming from the analysis but from rules written and not followed. A better view does not change what happens at the order.",
    "Not known: whether REGINALD wants its 10/12 studies moved too, how your saved images reach the desk, and whether 59 MB of report bundles stay in git."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
