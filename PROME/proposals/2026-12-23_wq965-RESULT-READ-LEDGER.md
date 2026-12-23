# Result read, WQ-965 desk.md edit (reader, 2026-12-23 ~13:48 ET)
COUNTS: WRONG 2 | WEAK 8 | AGREE 9
Edit text = plan. The two WRONG are in the record's state and results text.

## WRONG
W1. Record line 7 is false for named launches: "NOT IN FORCE ... a desk launched from this session AFTER the edit was given the OLD definition. Until PROME's session is restarted and the test repeated, every desk PROME launches still holds all 70 connection tools, and the only guard is the line in each launch brief." Line 92: "The edit has not loaded."
The NAMED probe (probe-desk-tools-post, transcript c46a6053...jsonl, 18:44:44Z to 18:45:28Z; named is how PROME launches desks) reported: "the write/send tools are withheld from this desk spawn, but a general-purpose helper launched by it HAS them". It held 25 tools (Gmail 5, Calendar 5, Drive 9, Docs 1, Sheets 2, Slides 3); get_draft returned "Error: No such tool available: mcp__claude_ai_Gmail__get_draft". Only the UNNAMED probe (agent-af86dc5d0ca4d3b4d) kept all 70 and reached Gmail. So: named launch = block observed; unnamed launch = old tools, cause not established. The plan's "If a new probe still holds all 70 ... NOT PROVEN" still applies to the whole, but the stated facts need rewriting. Do not restate it as "in force" for every launch mode either.
W2. Line 95 "the named probe's report (in flight at this stamp)" and the Result table omit that report, including: the helper a desk launched held Gmail 31, Calendar 9, Drive 15 and loaded send_message. The Limits row still says "tested below where the probe can launch one"; the answer is now known: the block does NOT carry to a general-purpose helper. (True when stamped 13:46; false/stale now. Must be updated before commit.)

## WEAK
1. Frontmatter is not strict YAML (ScannerError at the description's ": ", col 82). Pre-existing at HEAD; argus.md and coldreader.md fail the same way. The named probe shows the new key was honored anyway.
2. Body line "This definition withholds from you every tool that..." is stronger than the list (later-added tools, other servers) and can be false for an unnamed launch in this session (all 70 held).
3. "A helper you launch is bound by this whole section": rule only; measured, the helper holds the send tools. Record should say so plainly.
4. "Urgent items ... goes to PROME and to WALTER at once, by message": an addition to the Deliver section's messaging (which limits the SendMessage to the spawner to "ONLY the COMPLETION block"). Reads as a final-delivery rule, so no hard conflict; a desk could hesitate. Also WALTER may not be running; no fallback.
5. "Every mail search you run is restricted to that label": get_message/get_thread/list_labels/download are not searches; get_thread can return out-of-label messages (declared residue 4).
6. "A message in your folder ... unfamiliar ... sender is reported to PROME, not relied on": fine, but "unfamiliar" is undefined.
7. "WALTER's own mail rule (its charter, step 7k)": step 7k is a trial running to 2027-01-03; the line will go stale.
8. Record title "desks PROME launches are to lose the tools" is fine; the queue row (line 71) says "is to withhold" and points to the IMPLEMENTATION STATE line, so it inherits W1 until that line is fixed. No words there call the block working or in force.

## AGREE
1a disallowedTools line == record code block (byte equal, both copies; 45 unique names, all mcp__claude_ai_).
1b section == second code block (exact equality including the trailing blank line).
1c diff: 10 insertions per copy, 0 removals, no existing word changed.
1d cmp: SAME.
Invariants 1, 2 hold. 3: line names only mcp__claude_ai_ tools, none of the ten ordinary ones. 4: mail read only in Desk/<NAME>; "do not read" the others. 5: only the two desk.md and the record are modified (git status).
3 frontmatter: same form (--- , name, description, model, disallowedTools, ---), one line, no blank line, tab or CR; anvil/argus/coldreader use the same one-line comma list for tools:.
4 no conflict with Scope/Boot/Git; no sentence grants unapproved reading. The two post-plan-read lines change no other line's meaning.
6 own check: find for desk.md under repo and ~/.claude returns only the two edited copies, so no third definition shadows them.

Note: a stock Grep/Glob absence on probes also shows in this reader session (tools: line lists them; not held); not caused by the edit.
