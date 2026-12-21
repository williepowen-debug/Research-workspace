# WQ-952 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "952",
  "queue_terms_sha256": "1a3039dd1bd6fa65c1d926aeaaa7add5c2a9225345ac7c3552fedc657f9b6bf1",
  "choices": [
    {
      "id": "A",
      "label": "One dated search inside the window is enough",
      "meaning": "The rule binds the search. A desk must make at least one dated search inside the forecast's window. The grade may be written at its next session, from that search and a final look.",
      "consequence": "A row whose only search falls after the window stays NO-VERDICT, as the rule already says. Desks with rows closing 12/31 need a dated search on or before 12/31 and may grade in January."
    },
    {
      "id": "B",
      "label": "The grade itself must be written inside the window",
      "meaning": "The grading read must fall inside the window. A grade written after the resolve date is NO-VERDICT even when an in-window search exists.",
      "consequence": "Each desk with a row closing 12/31 needs a session that both searches and grades by 12/31. Two rows already graded (RED-31, YUR-010) would not meet this reading; no re-grade happens without your word."
    }
  ],
  "recommended_choice_id": "A",
  "context": "Your ruling of 9/03 (WQ-172): a forecast that resolves on something NOT happening is CONFIRMED only if the desk made a dated search inside the resolution window; a search after the window is NO-VERDICT. DAEDALUS's audit of 12/21 found desks reading it two ways and asks for one recorded reading before 12/29. It counts at least 31 such rows across 13 desks closing on 12/31 (its count, not checked by PROME). PROME recommends A: the rule's words name the search attempt, not the date the grade is written, and A keeps the purpose, that CONFIRMED means the desk looked while the forecast was live. B would turn a holiday or a late session into a NO-VERDICT even where the looking was done on time.",
  "conditions": [
    "What A does not fix: a search made early in a window says nothing about the days after it. Under A the later grading read must still check the rest of the window, and if the thing happened inside the window the row is FALSE whenever that is found.",
    "Your closest earlier ruling is FALCON's FAL-06 text of 10/14 (row 433), approved with the search run on the resolve date. A does not require that of every row.",
    "Under either answer the five rows DAEDALUS names as scheduling their only read after the window (CREED-015, VULCAN-195, ZHA-27, FAL-11, YUR-011) need an in-window search added or they end NO-VERDICT.",
    "No money and no trade. No canon text changes unless you say so; PROME carries your answer to DAEDALUS and the desks."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
