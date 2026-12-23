---
name: feedback_subagents_carry_repeatable_work_main_desk_analyses
description: Will's design direction for desks like SAM — mundane, repeatable actions belong on sub-agents so the main analytical desk stays free for research, analysis and synthesis
symptoms: Will says "shadow clone"; PROME about to build an approved tool itself while desks or Will wait; writing a long builder brief; about to fork PROME (a fork runs on Fable); about to propose retiring or trimming a desk's sub-agent on cost alone; a desk does calendar, filing, logging or rotation work by hand every session; grading a desk's sub-agent layer only as file hygiene; a sub-agent runs only when Will asks
metadata:
  type: feedback
---

**The direction (Will, 2026-12-10 11:51 ET, in DAEDALUS's window, verbatim):** "I think the ultatmite goal or future is having these agents like SAM having their mundane/repeatable actions tied to sub agents.  The idea is to keep the main analytical agent freed up to handle research, analysis, synthesis."

**Why:** it came minutes after Will ruled WILL_QUEUE 887 C (SAM's sub-agent METSUKE stays, "a sub agent that is spawned occasionally"). DAEDALUS had recommended stopping METSUKE because it read about 392 KB per run to watch two frozen documents. That recommendation counted the sub-agent's cost and not the main desk's attention it frees. Will's view is the reverse: sub-agents are where repeatable work should go.

**How to apply:**
- When reviewing a desk, list its repeatable actions (calendar upkeep, knowledge-base filing, card logging, file rotation, routine grading) and ask which a sub-agent could carry. A desk doing them by hand every session is the gap, not the sub-agent's existence.
- Do not propose retiring a sub-agent on cost alone. Bring a new fact (a wrong output, or a cost Will has not seen).
- A sub-agent that only runs when Will asks does not free the main desk between runs; the trigger is part of the design. (DAEDALUS's interpretation, from SAM's 41-day gap 10/20 to 11/30; not Will's words.)
- Sub-agents propose and the main desk applies: judgment stays with the analytical desk. (SAM's existing rule; DAEDALUS's interpretation that it carries over.)
- This is a goal, stated as "ultimate" and "future". It orders no build. Building or wiring a sub-agent still needs Will's approval.

**Applied to PROME's own builds (Will, 2026-12-23, PROME's chat).** At 14:13 ET he asked whether an approval could go to "a clone of yourself to build it out ... another fable with a copy of your context". PROME answered that a context copy (the Agent tool's `fork`) always runs on the parent's model, Fable, which his 10/15 and 11/2 words forbid for sub-agents, and proposed an Opus builder with a written brief. At 14:19 ET, verbatim: "spawn the clone as Opus 5.6.  My concern is that if you have to write an extensive brief every time it would still occupy your bandwidth".
- An approved, self-contained build goes to an Opus builder; PROME does not build it in the main chat by default. A context copy on Opus does not exist in this harness (the fork ignores a model override), so "clone" is met by a builder that reads the record, never by a Fable fork.
- The brief stays short: pointers, not prose. The acceptance conditions PROME already writes before any repair or build ARE the brief; add the files to touch, the files never to touch (WILL_QUEUE, DOCKET, SCRATCH, ledgers), "do not commit", and where Will's verbatim word is recorded. If a brief runs past about ten lines, the conditions file is what is missing. (The ten-line figure is PROME's interpretation, not Will's.)
- PROME checks the result at the files and commits; the builder's summary is not evidence.
- **Name: "shadow clone"** (Will, 2026-12-23 14:25 ET, verbatim: "I want to call these clones \"shadow clones\".  So like Naruto your just poofing jn a copy to go do what you tell it"). When Will says "shadow clone" he means this Opus builder launched by PROME for one approved task; use the name with him. It is still not a context copy and never a Fable fork.
- **Launch it as `subagent_type: shadow` WITH `model: opus` passed in the call, and read the process line (`ps ... --model`) before trusting it.** On 12/23 the first launch of the newly created definition ran on Fable (`--model fable`) although its file says `model: opus`: likeliest cause, by the documentation (definitions are re-read "within a few seconds"): the launch came seconds after the file was written and raced that detection. So never launch a new or just-edited definition in the same minute, and always pass the model. A Fable sub-agent breaks Will's rule (USER.md, 10/15 and 11/2). Record: `PROME/proposals/2026-12-23_wq968-RULED.md` § Test results.

Related: [[feedback_fewer_checkers_and_rules]] (a sub-agent that carries work is not a new checker), [[feedback_check_existing_grants_before_asking_will]]. Record: `AGENTS/DAEDALUS/upgrades/2026-12-10_SAM_PROCESS_ANALYSIS.md`.
