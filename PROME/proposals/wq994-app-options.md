# WQ-994 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "994",
  "queue_terms_sha256": "e7a987e5c7505203eb2b0c5fef7af9868f59118874bc07bb17d5a04b23769b1e",
  "choices": [
    {
      "id": "A",
      "label": "Add trigger (e) as written",
      "meaning": "HAWK adds a fifth condition for ORANGE to its Cuba row, in its own words: US special-operations aircraft or assault troops aboard a US ship within 50 nautical miles of Cuba, other than at or in transit to Guantanamo, when a US statement or two major outlets, each on its own sourcing, say that force is meant for a possible operation against Cuba; statements that it is training do not count. It applies from the day you approve it. HAWK and PROME recommend this.",
      "consequence": "The row stays YELLOW today: the trigger would not fire on what HAWK read on 12/26. If it fires later, the row goes to ORANGE and you are told in the same session. No position moves and no trade is proposed by the row."
    },
    {
      "id": "B",
      "label": "Add it, with changes I name",
      "meaning": "You change the words, for example the 50-mile distance or the test of two outlets on their own sourcing.",
      "consequence": "HAWK writes your words into the row at its 12/31 session and PROME checks them at HAWK's file."
    },
    {
      "id": "C",
      "label": "Leave the row as it is",
      "meaning": "The four existing conditions stay the only ways to ORANGE.",
      "consequence": "The row stays simple. It may give no step between YELLOW and a strike if the action is a raid and not a fleet movement."
    }
  ],
  "recommended_choice_id": "A",
  "context": "HAWK's Cuba row (CUBA-01), which you approved on 12/22, tracks US military action against Cuba. It is YELLOW. On 12/26 WALTER reported a US expeditionary sea base with special-operations helicopters filmed about 12 km off northern Cuba on 12/24. PROME woke HAWK for an early look. HAWK graded none of the four ORANGE conditions met and RED not met, and found that a raid could be launched from that ship, Florida and Guantanamo without any of the four firing. Its memo is PROME/inbox/processed/2026-12-26_from-HAWK_cuba-early-look.md, section 3.",
  "conditions": [
    "HAWK's own case against: the new trigger leans on press sourcing and could turn ORANGE on a bluff. The 50-mile distance is HAWK's judgement.",
    "Limits of the 12/26 read: HAWK did not read Reuters' own page; every outlet it read rests on Reuters' check of one passenger's video. Its positions for carriers and amphibious groups come from a tracker dated 12/21.",
    "The row scores US military action only. Migration, South Florida property, cruises, oil and market odds move no band of it, and an ORANGE by itself proposes no trade.",
    "HAWK's unscored odds to 1/31, as of 12/26: a US strike about 15% (was 12%); ORANGE or higher about 35% (was 30%)."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
