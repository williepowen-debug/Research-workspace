# WQ-894 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "894",
  "queue_terms_sha256": "70ea1ae491f01c3b6ae3e909d76888e5547c03765ada50889b35ffafe8ea6e47",
  "choices": [
    {
      "id": "A",
      "label": "Count it",
      "meaning": "The 12/11 Ust-Luga strike is an export-terminal strike under OSPREY's rule.",
      "consequence": "OSPREY's 30-day clock restarts from 12/11; the earliest stand-down of the channel moves from 12/11 to 2027-01-10. No stand-down is written now."
    },
    {
      "id": "B",
      "label": "Do not count it",
      "meaning": "The strike stays outside the channel.",
      "consequence": "OSPREY writes the stand-down of its export-terminal channel dated 12/11, on its reading that exports are holding; the channel goes dormant and stays armed."
    },
    {
      "id": "C",
      "label": "Decide after the re-read",
      "meaning": "Wait for OSPREY's re-read of damage and loadings about 12/16.",
      "consequence": "OSPREY keeps publishing both clocks until then; nothing is written."
    }
  ],
  "recommended_choice_id": "A",
  "context": "OSPREY's 30-day quiet clock for its export-terminal channel ran out on 12/11; it was restarted by the 11/11 Ust-Luga strike you counted (row 669 A). Overnight 12/10 to 12/11 Ukraine struck Ust-Luga again. The Leningrad governor confirms a hit and a fire in the port area, one injured. Ukraine's General Staff names Novatek's complex and a pumping station that moves petroleum products. No loading halt is reported.",
  "conditions": [
    "Counting it favours OSPREY's own mark: the channel stays live and is harder to stand down. That is why OSPREY did not decide it.",
    "The governor confirms the port-area hit; which plant was hit is named only by the attacker.",
    "On the 12/04 Temryuk strike OSPREY ruled 'not established' when only Ukraine's General Staff named an oil terminal and there was no Russian statement. Here a Russian official confirms the port hit and OSPREY's rule names Ust-Luga.",
    "Under B the stand-down also needs exports holding at 3.5M barrels a day or more with no shut-in signal. OSPREY reads that as met (Bloomberg four-week average 3.96M to 12/06, read at a news page) and reads the IEA's reported 760,000 barrel a day fall in Russian output as a production cut, not an export shut-in. A stricter reader would not write the stand-down under B either.",
    "Damage and loadings are unknown until about 12/16. PROME has read none of the sources.",
    "No trade, card, money or position depends on any choice."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
