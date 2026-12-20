# WQ-949 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "949",
  "queue_terms_sha256": "4d32c593cf1319cdd13663cc751e8fa14e1fb704451f990cf8e1058a78fb8270",
  "choices": [
    {
      "id": "A1",
      "label": "Prove it first, then core-and-full",
      "meaning": "PROME finishes the fixes at the source (DOCKET line 1778). Then one more full audit runs on your word. If it finds no blocking defect of the class 'an event closed or a rule changed after the fixes, and a page still shows the old state', the audit switches to A without a further ask. Each run still starts on your word.",
      "consequence": "One more full-cost audit before any saving. The assumption behind A is tested, and the repaired workflow runs for real, before coverage is cut."
    },
    {
      "id": "A",
      "label": "Core-and-full now",
      "meaning": "Three audits in four use five readers: the two runners against their manuals, the two state pages nothing else re-reads, the copies of any rule that changed since the last audit, and the calendar sample. Every fourth audit is today's full ten readers, less the retired HANDOFF stub. Each run still starts on your word.",
      "consequence": "About 35 to 40 percent fewer reader tokens over four audits (an estimate). Six of the last 16 blocking defects would have surfaced later instead of at the same audit."
    },
    {
      "id": "A2",
      "label": "Core-and-full, core run on a standing word",
      "meaning": "The same as A, and PROME may start the five-reader core run weekly without asking. The full run still asks.",
      "consequence": "The audit runs weekly in fact. It widens what PROME may launch without asking, by five read-only readers a week."
    },
    {
      "id": "B",
      "label": "Keep all ten readers every run",
      "meaning": "No change to scope. The sampler repair and the fixes at the source still go ahead.",
      "consequence": "No saving. Every file keeps its read at every audit."
    }
  ],
  "recommended_choice_id": "A1",
  "context": "The 12/20 audit used 1,169,165 reader tokens. Of the 16 blocking defects the last three audits found, 14 were lapses of procedures PROME already has and 2 needed an independent reader by their nature. Eleven of the nineteen audited items produced no blocking finding in three audits. Assessment: PROME/reports/2026-12-20_spine-audit-23-followup/GROUP_C.md.",
  "conditions": [
    "One full run is a small sample: it can fail the source fixes clearly and can only pass them weakly.",
    "The saving is likely below the 35 to 40 percent estimate: the five readers kept read the heavier files. The true figure is known only when a five-reader run is measured.",
    "Under A or A2, five past defects on the NOW page and HEARTBEAT are assumed, not shown, to be caught by the daily closeout and the weekly rebuild; one in SYSTEM.md would wait for the next full run.",
    "The classification of the 16 defects is one reader's (PROME's).",
    "PROME would reverse the recommendation if the first full run finds an old blocking defect in a skipped file, or if a core run's recorded cost is not materially lower.",
    "No further full audit runs before the sampler repair (DOCKET line 1777) is resolved."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
