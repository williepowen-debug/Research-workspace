# WQ-838 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "838",
  "queue_terms_sha256": "c648354468071eb097b6b8e46bff9ea07cf5750d086e1bf2c37c9304c61605e6",
  "choices": [
    {
      "id": "A",
      "label": "Repair once more, one more read, retire if it fails",
      "meaning": "PROME removes free text from the tool's output (descriptions, account names, action text), bounds the symbol and option-strike shapes and prints prices as the file gives them. One fresh reader checks only that change.",
      "consequence": "This is your named word for a fourth read. If that read finds a blocking defect the tool is retired with no further ask; if it passes, PROME asks you for the two Fidelity downloads at the next broker capture."
    },
    {
      "id": "B",
      "label": "Retire it now",
      "meaning": "The tool stays in the repository, refusing to run. The position record keeps coming from screenshots, typed and checked to the cent as today.",
      "consequence": "No further time is spent on it. The 11/17 approval (WQ-717 part 2) is closed as not delivered."
    },
    {
      "id": "C",
      "label": "Use it now, output kept outside the repository",
      "meaning": "PROME lifts the refusal and runs the tool beside one screenshot set, writing its output to a folder outside the repository.",
      "consequence": "The privacy defects cannot reach the public repository. Prices finer than a cent print rounded. The tool runs without a passing independent read, against the condition set on 11/17."
    }
  ],
  "recommended_choice_id": "A",
  "context": "The broker-file reader reads Fidelity's downloaded positions and activity files so the position record is not typed from screenshots. Built 12/04; three independent readers each found blocking defects (4, 4, 5). It is not cleared and refuses to run.",
  "conditions": [
    "Three reads have each found blocking defects, so a fourth may too.",
    "What holds after three reads: no row skipped, a changed layout stops the run, a malformed number stops the run, arithmetic ties to the cent on the May layout.",
    "What does not hold: an account number written in an odd form can reach the output, and a price finer than a cent prints rounded.",
    "The tool has never read a real activity file, and its positions layout is May's; the first real run can still stop on a layout change.",
    "PROME's charter caps one change at three independent reads; a fourth needs Will's named word."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
