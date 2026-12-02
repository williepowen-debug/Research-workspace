# WQ-808 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "808",
  "queue_terms_sha256": "1d54be0c5a166927c8721052ebbf83a388cd98b5bc6551aa5861651ca026a3c6",
  "choices": [
    {
      "id": "A",
      "label": "All three as OTTO recommends",
      "meaning": "Retirement is reversible and dated by the public record. A new case means a confirmed case in OTTO's existing perimeter. The 35% recovery line measures cents paid to Tricolor and First Brands creditors only.",
      "consequence": "OTTO encodes the consolidated text after a clean second independent read; PROME verifies at its files."
    },
    {
      "id": "B",
      "label": "Answer the three separately",
      "meaning": "Will rules M1, M2 and M3 one at a time in chat.",
      "consequence": "PROME records each answer; OTTO redrafts only what changes."
    },
    {
      "id": "C",
      "label": "The old readings",
      "meaning": "Retirement is final; a case that merely surfaces counts; either recovery measure can retire the recovery claim.",
      "consequence": "An allegation alone restarts the clock, and OTTO's lag in finding a case can decide the thesis."
    },
    {
      "id": "D",
      "label": "Hold until the wording is repaired and read once more",
      "meaning": "No ruling on M1 to M3 yet. OTTO repairs the text once, unhurried, and a third and last independent read checks it.",
      "consequence": "Nothing is encoded. The decision returns with repaired wording and the reader's verdict."
    }
  ],
  "recommended_choice_id": "D",
  "context": "Follow-up to WQ-807 A. The independent read found the ruled text left these three meanings open. Nothing is met today and nothing is encoded.",
  "conditions": [
    "The second independent read found 7 blocking defects in the consolidated text, two inside M2 as worded: the stated perimeter leaves out the mortgage-finance case that sets the 18-month date, and 'whatever its mechanism' would let an ordinary bankruptcy with no fraud restart the clock.",
    "A fourth change of meaning is unflagged: 'stops being a forecast' was narrowed to 'on new cases'.",
    "Two of three allowed reads are spent; the quick repair after the first read opened new holes."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
