# WQ-834 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "834",
  "queue_terms_sha256": "06900c6b404084e4a883965e64a8c3d2f7a97dd0c01223c2ec8be0a0a16db445",
  "choices": [
    {
      "id": "A",
      "label": "Approve all thirteen, FERT's one leg held",
      "meaning": "Each of the thirteen boundary readings is adopted as its owner desk proposes. FERT's G3 leg 2 is not approved.",
      "consequence": "Each owner writes its reading into its gate letter; PROME verifies at the files."
    },
    {
      "id": "B",
      "label": "Approve eight, rule five one at a time",
      "meaning": "The eight readings that only write down existing practice are approved. REG-30, REG-28, REG-27, LIQ-069 leg L4 and CORAL MSI-01 come to Will singly.",
      "consequence": "Eight are encoded now; five wait for separate words."
    },
    {
      "id": "C",
      "label": "Decline",
      "meaning": "The letters stay as written.",
      "consequence": "Each boundary case comes to Will when it happens."
    }
  ],
  "recommended_choice_id": "A",
  "context": "A fleet sweep of gate letters found thirteen places where two honest readers could grade a boundary case differently. Seven desks proposed readings and edited nothing. The full table is PROME/proposals/2026-12-04_wq834-gate-wording-batch-PROPOSAL.md.",
  "conditions": [
    "Five of the thirteen change a grade or add a number in some case: REG-28's new 10% balance test; REG-30 (a no-verdict case would get a grade); REG-27 (a second document can decide); LIQ-069 leg L4 (a fire on an observed name stands when another name has no price); CORAL's first-build rule (leans against a re-fire).",
    "FERT's G3 leg 2 is not in the approval: if a price floor was set after 8/17 the drafted wording would read as already fired.",
    "By each owner's statement no past grade changes and no level moves; PROME read each reply and did not re-test each against data."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
