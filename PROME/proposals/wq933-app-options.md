# WQ-933 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "933",
  "queue_terms_sha256": "2aac4980ac6016e7085a6d20bab1de917170a88d0fe553e05fb8cd1c482846cf",
  "choices": [
    {
      "id": "A",
      "label": "Micron and the price tracker together",
      "meaning": "Up to 4 if Micron guides next quarter's revenue below the quarter just reported, or says DRAM (working-memory) prices will fall. Back to 2 only when Micron's report is clean (guide at least 2% higher, no price fall, no customer cuts named) AND TrendForce's newest quarterly forecast shows no price fall for DRAM or NAND and was not lowered. Otherwise 3. Expires 4/30/2027.",
      "consequence": "The score can come back down, which it cannot today. 4 becomes easier to reach than today."
    },
    {
      "id": "B",
      "label": "Micron alone decides",
      "meaning": "Any bad sign in Micron's report, including one data-center customer cutting orders, makes it 4; a clean report makes it 2.",
      "consequence": "One company's quarter can erase or raise a reading that rests on a different source."
    },
    {
      "id": "C",
      "label": "No new rule",
      "meaning": "Micron is written up in words and the score stays 3. The only move left is to 4 if contract prices fall 25% in a quarter.",
      "consequence": "Nothing can lower the score. This is what applied to the 12/17 report and what continues with no answer."
    }
  ],
  "recommended_choice_id": "A",
  "context": "VULCAN's memory-chip score is 3 of 5. VULCAN raised it from 2 on December 4, after the industry price tracker TrendForce cut its forecast for storage-chip (NAND) prices on November 19 (chronology corrected 2026-12-19 on Will's word). No rule says what Micron's report can do to the score, and no rule can ever bring it back down. This question was asked before Micron's 12/17 report and was not answered by 16:00 ET that day, so C applied by the row's own default. The result is now known: Micron guided 6.9% higher with a flat margin; VULCAN graded it AMBIGUOUS and the score stays 3. On VULCAN's grade A, B and C all give 3; on a stricter reading of one Micron sentence B would have given 4. A ruling now governs later quarters and is given knowing this result. VULCAN and PROME both recommend A: a score that can go up and never come down is a defect, and A fixes it without letting one company's good quarter erase a reading that rests on a different source. Draft: AGENTS/VULCAN/reports/2026-12-16_micron-s2-rule-DRAFT.md.",
  "conditions": [
    "A makes 4 EASIER to reach than today (a weak guide or a stated price fall, instead of a 25% fall in contract prices).",
    "Under A a return to 2 is unlikely soon (VULCAN: about 5% by 4/30) because TrendForce already forecasts NAND flat to down 5% next quarter.",
    "A does not react to a data-center order cut alone; VULCAN would bring that back as its own question.",
    "The rule was drafted by the desk that holds a view on the score, one day before the print, and any ruling now is given with the result known.",
    "No option touches a trade, a position or another desk's gate (VULCAN's statement). The total goes from 16 of 25 to 17 or 15; PROME has not traced what else reads that total."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
