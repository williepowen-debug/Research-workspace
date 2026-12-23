# Blind PLAN read, WQ-965 record. Read-only; no mail/drive/calendar tool used; no repo edit.
COUNTS: 6 WRONG, 11 WEAK, 7 AGREE

## WRONG
W1. Present-tense claim of a change not made. Title: "can no longer act in Will's mail, files or calendar", while the record says desk.md "has NOT been edited" equivalent: "a PLAN to change one file"/"The plan (read once here before any edit...)". PROME/WILL_QUEUE.md:70 already says "The desk launch definition (`.claude/agents/desk.md`, both copies) withholds 45 tools" and "a launched desk may read mail only inside its own Gmail label". Both desk.md copies today have no disallowedTools line.
W2. A condition Will was shown is dropped without saying so. Row 965 (shown, 783994f969/cc5298bf8b): "Conditions under A or C ... an explicit list of allowed tools preferred over a list of blocked ones if every ordinary desk tool still works; a newly launched test desk shows the Gmail, Drive and Calendar tools absent ... and ordinary research tools working". The plan uses `disallowedTools` (block list) and gives no reason an allow list was rejected. Its test says "No probe calls any kept tool" and names no ordinary tool (Read, Bash, WebSearch...) to be checked, so "ordinary research tools working" and invariant 3 are not tested.
W3. Test (c) cannot support its conclusion. "the first probe is asked to list again, which shows whether a session already running is affected." A re-listing is a model reporting names it may simply carry in context; no call is attempted, so it shows neither that the tools still work nor that they are blocked. Running-session effect stays UNKNOWN unless the first probe also makes the harmless nonexistent-ID call.
W4. The test does not fix the launch mode. It says "a NEW probe desk" only. PROME launches desks as named teammates (teams mode) as well as plain subagents. My recollection (INFERRED, not checked here): the agent-teams documentation says a teammate honors the definition's `tools` allowlist and `model`, and does not mention `disallowedTools`. If so, the block list may not apply to the very launches it is for. Probe every launch mode PROME uses. (This is also a reason W2's allow list matters.)
W5. Desk-launched helpers are missing from the limits. The row says "any helper PROME launches under another definition". A helper a DESK launches (e.g. general-purpose, for repeatable work) is not listed; it would not get the body rule, and whether it inherits the block is UNKNOWN. The body's "Never do the same thing another way (another tool, a script, another session)" does not name helpers or subagents. So "desks ... can no longer act" is unsupported.
W6. Overstated limit. "A desk could still search outside its folder; the rule makes that a visible breach". Nothing in the plan records or checks queries; the body asks only for "The message IDs you read", self-reported. A search that reads nothing leaves no trace in the repo. It is a breach, not a visible one.

## WEAK
1. Pilot: record says shown "a pilot of FALCON, CREED and BRENT"; rule lets any desk with a `Desk/<NAME>` label read. Say whether the pilot bounds it.
2. "do not read them" (Drive/Calendar) is stricter than shown ("what desks may read ... is then written as a rule you approve separately") and Will's interest was "email or calendar"; defensible, but tell him plainly.
3. Body: "every tool that sends, drafts ... or changes anything" is false once the connection adds a tool (record's own "Not fail-closed"); the desk is not told to treat a new acting tool as forbidden.
4. Body: label search syntax not given; `get_thread` returns a whole thread, including messages not in the label; `list_labels` is not addressed.
5. Body: "say so in your memo and stop there": stop the act or the whole task? Deliver section still requires memo and SendMessage.
6. Body: Scope's "L0 drain is the WHOLE inbox" means repo inbox; "mail" section does not say Gmail is not part of it.
7. Body: "Every search you run is restricted to that label" reads as every search of any kind (Grep, web) on a literal reading; say "mail search".
8. Test: if the block works, the get_draft call cannot be made at all; state what counts as pass. If it fails, the call reaches Gmail (nonexistent ID, no content).
9. Definitions may be cached at session start: a "new" probe from the same PROME session may get the old file, and later desks this session may too. Not in Limits.
10. "WALTER's own mail rule ... unchanged": PROME also starts WALTER at weekday boot (WQ-709). If via desk.md, it would hold this block; 7k is "Will-launched sessions only", so say the line grants a PROME-launched WALTER nothing.
11. Quoted words attributed to what Will was shown ("deleting, trashing, labelling, sharing Drive files, and changing calendar events or documents") are chat text; the row's wording differs; not verifiable from the repo.

## AGREE
A1. 45 names, 45 unique; per connection line = table = stated: Gmail 26, Calendar 4, Drive 6, Docs 1, Sheets 7, Slides 1, both directions, no overlap with Left.
A2. Withheld+Left = 70 names, identical to the 70 connection tool names found in local session records (names only extracted by grep -o; no content opened). No misspelling, none unlisted as of those records.
A3. No "Left" tool can by its name send, delete, share or change. No withheld tool is needed to read mail in a folder.
A4. Invariant 2: copies identical now (cmp). Invariant 1 and 5: checkable by git diff; plan keeps them. Invariant 3: line names only mcp__ tools (kept on paper; untested, W2). Invariant 4: the text grants mail reading only, own label.
A5. A missing label is covered: "No label for your desk means no mail for your desk: ask PROME."
A6. No test step opens private content.
A7. Row 966, UKMTO kept / Trepp and rig-count trashed (WALTER CLAUDE.md step 7k), Will's two earlier remarks: match.
