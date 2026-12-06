---
name: finding_parallel_desks_share_one_scratchpad_so_fixed_temp_names_collide
description: "Desks launched in parallel from one PROME session share its scratchpad directory; two that write the same temp file name (a commit message file) overwrite each other, and a commit lands under another desk's message (n=2 pairs, 2026-12-05)"
metadata:
  type: finding
symptoms: "commit subject names a different desk than the files it holds; git log subject says CORAL but the paths are AGENTS/LIQUID; commit retry after an index lock picked up someone else's message; msg1.txt; two desks one scratchpad"
---

On 2026-12-05 PROME launched twelve desk sessions in one wave with the Agent tool. All of them inherited PROME's session scratchpad. Two pairs each wrote a commit message file called `msg1.txt` there; a commit retried after a shared index-lock failure read the other desk's text. Result: commit `4bc45eaf5d` holds ISHM's files under HOMER's message and `6992937897` holds LIQUID's files under CORAL's. Contents were right; history was not rewritten (amend is forbidden), and the fact is recorded in `memory/2026-12-05.md` and in PROME commit `ab088a5c70`.

**Why:** the scratchpad is per PROME session, not per sub-agent. A fixed file name there is a shared name. PROME's brief told desks how to commit and did not say where to write the message file.

**How to apply:** when PROME writes a brief for more than one desk at a time, it names a unique message file per desk (the desk's name and label in the file name, or `mktemp`), and tells the desk to re-read the file's first line before a commit retry. When verifying a wave, check each desk commit's paths with `git show --stat <sha>`, never by its subject. Related: [[finding_heredoc_terminator_ends_the_and_chain]], [[finding_record_of_an_action_is_not_the_action]].
