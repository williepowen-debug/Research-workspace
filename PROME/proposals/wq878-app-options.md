# WQ-878 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "878",
  "queue_terms_sha256": "0e39ad8aa1bb018b0ca66e45e32572336d8b19c539115d47e1cc0d865e50b082",
  "choices": [
    {
      "id": "A",
      "label": "Approve this text",
      "meaning": "PROME has the text read blind once more and installs it in its charter only if that read finds no blocking fault. If it does find one, nothing is installed and PROME reports back.",
      "consequence": "Routine trims, rotations and word-for-word relocations cost one reader run; any change to a rule, permission, evidence requirement, recovery step, gate, or money, trade or send rule costs two, in any file."
    },
    {
      "id": "B",
      "label": "Leave the review rule as it was",
      "meaning": "The charter keeps the rule that stood before 12/09. WQ-876 B is closed as not installed.",
      "consequence": "No risk of a loosened rule. A one-sentence change to a manual keeps costing three to five reader runs."
    },
    {
      "id": "C",
      "label": "Something else of yours",
      "meaning": "You state the wording or the change you want.",
      "consequence": "PROME drafts to your words and has it read before install."
    }
  ],
  "recommended_choice_id": "A",
  "context": "On 12/09 you approved a review rule set by what an edit does, not by the file it is in (WQ-876 B). PROME drafted it and three independent readers in turn found five places where the draft was looser than your words. PROME repaired twice, then stopped at the three-read limit and returned its charter to the committed text. The text in the question is built from the readers' own repairs.",
  "conditions": [
    "Nothing is installed now; the review rule in force is the one before 12/09.",
    "The text is stricter than your 876 words in two places: a broad batch of routine prose keeps two reads, and a routine wording change to a canon file keeps its extra read in the ruling record.",
    "Readers' notes left open in this text: a one-read edit that fails its read then uses all three reads of the ceiling; one older sentence about trims says 'the ordinary path' without saying how many reads that is.",
    "All five faults found so far ran one way: toward more room for PROME. A sixth is possible; choice A installs only on a clean read.",
    "No money, no trade, no external send and no desk ownership is involved."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
