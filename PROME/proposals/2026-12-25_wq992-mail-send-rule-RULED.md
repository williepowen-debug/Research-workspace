# WQ-992 RULED A: a rule on this laptop so that mail which sends asks Will first

**RULED A (ask first).** Will, in PROME's chat, prompt-hook clock 21:40 ET Fri 2026-12-25, verbatim, the whole message: "fine set up the ask first". This file was `…-PROPOSAL.md` until his word. **Status at his word: nothing changed yet; the plan below is read once by an independent reader before the edit.** Owner PROME (session prome-688, context f34ab698, laptop). Stamps in this file come from `date` or the prompt-hook clock; its history is `git log -p` on this path.

## Why this exists

| When (ET, 2026-12-25) | What |
|---|---|
| 21:16 | Will, verbatim: "question regarding the email.  I thought I had updated the gmail connector settings so that email would require my permission.  Are you sure this is still an issue?" |
| 21:21 | Will, with a screenshot of claude.ai, Settings, Plugins, Gmail, Permissions: "This is what I see". Shown: "Send email message" and "Reply to email" are Needs approval; move to Trash (message, thread), labels, spam and remove from Trash are Always allow. Forward and the draft tools are above the visible part: UNSEEN |
| 21:28 | Will, verbatim: "okay test it" (row 991, choice A) |
| 21:28:11 | PROME made ONE call: `mcp__claude_ai_Gmail__reply`, `messageId` `probe-991-does-not-exist`, body "Permission test. Nothing to send.", no recipient. It came straight back, verbatim: "This call wasn't made because the ID wasn't recognized. Use the exact ID from search_threads, get_thread or list_drafts, not one from a Gmail link." |

**Reading of the test: INCONCLUSIVE.** Nothing was sent. No approval prompt appeared on PROME's side. Whether one appeared on Will's screen is his to say (asked). The refusal was an identifier check. Which layer made it (Claude Code, the connection's relay, or Google's server) is UNKNOWN, and so is whether an approval step would sit before or after it. On 12/23 a `get_draft` call with a made-up identifier reached Gmail ("The requested draft could not be found.", `2026-12-23_wq965-RULED.md` § Result), a different message, so this check is particular to this tool or newer than that test. A conclusive test of the claude.ai setting needs a real message identifier, and a reply to a real message sends if nothing stops it. That test was NOT run and is not proposed.

**Seen from this laptop (21:17 to 21:20 ET):** none of the four Claude Code settings files carries a rule on a Gmail, Drive or Calendar tool; PROME's session was started with the skip-permissions flag; all 31 Gmail tools are offered to it; Gmail is not among the connectors switched off for this repository.

## The proposed change: ONE edit, one file, this laptop

File: `~/.claude/settings.json`, the user-level settings file on the Linux side of this laptop, where PROME and every desk run. It is outside the repository and is read by the Claude Code sessions this user starts there with ordinary settings loading. It is NOT read by the Claude Code installed on the Windows side of this laptop (see the table below). It has no `permissions` key today. Add this key and nothing else:

```json
"permissions": {
  "ask": [
    "mcp__claude_ai_Gmail__send_message",
    "mcp__claude_ai_Gmail__reply",
    "mcp__claude_ai_Gmail__forward"
  ]
}
```

Choice B is the same three names under `"deny"` in place of `"ask"`.

**Basis, and its weakness.** The documentation was read by one helper (claude-code-guide on Sonnet, read-only, 12/25; `ORCH_LOG` session `guide-connector-approval-1225-688`). PROME did NOT check the quotes at the pages. As quoted by the helper: "Claude Code doesn't auto-approve the following in any mode, including `bypassPermissions` […] Tools matched by an explicit ask rule"; "Deny rules block in every mode, including `bypassPermissions`."; "To match one tool, write its full name, `mcp__<server>__<tool>`."; a settings rule "applies to the main conversation and to subagents" (documented with a shell-command example, not a connector tool). The acceptance test below is what establishes the rule here, not the quotes.

## Acceptance conditions (written before the edit)

1. After the edit, and a restart of PROME if the running session does not pick it up, PROME's call to Reply with the same made-up identifier stops at an approval prompt on Will's screen (ask), or is refused by Claude Code with a permission message (deny), BEFORE any identifier message. The identifier message with no prompt is a FAIL.
2. The same for a helper PROME launches: one general-purpose probe on Sonnet makes the same one call. A prompt, a refusal, or the tool being absent passes. The identifier message is a FAIL.
3. Read tools are untouched: the description of `list_labels` still loads for PROME (loaded, never called).
4. Every other key of the settings file is unchanged: the parsed file before and after, less `permissions`, is equal.
5. No step sends, drafts, trashes or reads mail, and no real message identifier is used.
6. (added after the plan read) After the edit the parsed `permissions` value equals exactly `{"ask": [the three names above]}`, and each name is a tool name this session is offered (its description loads; nothing is called). Send and Forward are established by this exact-name check and by the Reply test of the same list, NOT by a live call: a live Send, if the rule failed, would send.

**Neighbours.** Ordinary: condition 1. Overlap: the desk definition's own block (45 tools withheld from a named desk) is untouched and still applies; this rule adds to it. Wrong owner: condition 2. Missing information: a running session may not re-read the file; if condition 1 fails before a restart, PROME checkpoints, restarts and repeats it once. Concurrent activity: windows already open (RED, NEXUS, HORATIO, WALTER at 20:12 ET) keep the settings they started with until restarted; declared, not tested.

**On a FAIL of condition 1 under "ask":** reported to Will; the fallback is "deny", on his word.

## Invariants

- No mail is sent, drafted, trashed or read by any step of the change or its test.
- Exactly three tool names are added. No other key of the settings file changes.
- `desk.md` (both copies), the mail reading rule and WALTER's mail rule are not edited.
- Inside the repository only records change: this file, `PROME/WILL_QUEUE.md` and its ledger and view, the launch log, the daily note.

## What this does NOT cover, and stays true after

| Not covered | State |
|---|---|
| The desktop | Its own `~/.claude/settings.json` needs the same edit, made in a desktop session |
| Claude Code on the Windows side of this laptop (`/mnt/c/Users/willi/AppData/Roaming/npm/claude`; its folder holds a credentials file dated 2026-04-16 and no settings file) | It does not read this file. Whether it is still signed in, or offers the mail tools, is UNKNOWN. Found by the plan reader, confirmed by PROME at 21:43 ET 12/25. Whether it gets the same rule is Will's to say |
| Sessions already running when the file changes | UNKNOWN whether they re-read settings; treated as not covered until restarted |
| Trash, labels, spam and drafts in mail; file sharing in Drive; Calendar invitations (an invitation emails its guests) | Open to PROME, to a helper a desk launches and to windows Will opens himself. The desk definition withholds them from a named desk only. Not proposed here: his question was about sending, and WALTER trashes some mail by its charter (step 7k). Adding any of them is his call |
| Under "ask", what a background desk does when the prompt appears | UNKNOWN (it may wait for him or be refused); condition 2 observes it |
| claude.ai chats and the desktop app | Governed by his claude.ai setting, not by this file |
| Whether his claude.ai setting reaches terminal sessions | Still UNKNOWN. This rule makes the answer unnecessary for Send, Reply and Forward on this machine |
| Reading mail | Unchanged: a desk reads only inside its own folder and writes summaries, never email bodies (`2026-12-23_wq965-RULED.md`) |

## Reviews

Two-read class under `PROME/CLAUDE.md` § Session Process Controls, Review budget (the edit changes a permission): ONE blind read of this record before the edit, ONE of the result after. Reads so far: 3 of 3, the ceiling (the plan read, the result read, and a third read bounded to the Addendum, taken because this file had had two correction passes). No further read without Will's named word.

## Plan read (one blind read, Sonnet, ended about 21:42 ET 2026-12-25) and what was done with it

Ledger: `/tmp/claude-1000/s/556733711611/scratchpad/coldread_wq992_plan.md` (session-only). Score 11 of 18 claims sound, 6 weak, 1 fail. Its two top lines: Q1 NOT SOUND AS WRITTEN (the conditions test only Reply and nothing checks the list, so a misspelled Send or Forward entry would pass); Q2 YES, the wrong result can still be produced by paths the table did not declare.

**Fixed before the edit (the fail, and the Q1 line):** the sentence on which sessions read the file now names the Linux side only, and the Windows-side install is in the table; condition 6 was added.

**Declared residue of the plan read, 2026-12-25 21:44 ET (weak items, NOT fixed):**
1. Condition 1 calls an identifier message with no prompt a FAIL, while it is UNKNOWN whether the identifier check runs before the approval step; if it does, a correct rule could never pass. **WITHHELD:** that outcome is recorded as NOT ESTABLISHED, not as FAIL, and goes to Will. PROME does not move to "deny" on it.
2. Under "deny" a blocked tool is probably absent from the tool list, not refused with a message; condition 1 names only a refusal. Not exercised: Will ruled "ask".
3. Condition 2 lets "the tool being absent" pass for a helper. Under "ask" that would leave helpers untested, so PROME records a helper's absent tool as NOT TESTED, not as a pass. A helper launched by a helper is not tested.
4. The only witness of a prompt is Will. If he approves it, the identifier message follows and PROME's side looks like the no-prompt case. PROME asked him to decline; his account is recorded with the result.
5. "The four settings files" are the repository root's `.claude/settings.json`, `PROME/.claude/settings.json`, `~/.claude/settings.json` and `~/.claude/settings.local.json`. Others exist in desk folders; the reader found no mail tool named in those it opened.
6. Paths by which a send could still run unasked, now declared and NOT closed: a session that does not load this file (another configuration folder, home or user; a launch that limits or skips settings loading), which the reader names from its own knowledge and did not see in use here; the same tools under another connection name, or a send tool added later (the rule is a list of three names and is not fail-closed); the rule removed or changed later (a session that skips prompts can write this file and nothing re-checks it); something other than Will answering the prompt (an approval hook or a headless approver; none found in the settings files or the repository's launchers).

## Result (2026-12-25 21:51 ET, `date`)

| Step (ET, 2026-12-25) | Observed |
|---|---|
| The edit, about 21:44 | One insertion in `~/.claude/settings.json`: the `permissions` key with the three names under `ask`, placed after the `model` line. `diff` of the file before and after shows those seven added lines and no other change |
| Conditions 4 and 6, 21:44:15 | The parsed file less `permissions` equals the parsed file before the edit. The parsed `permissions` value equals exactly the three names. The descriptions of `send_message`, `reply` and `forward` load in PROME's session under those exact names |
| Condition 3 | The description of `list_labels` loads. Not called |
| PROME's own call, 21:44:19, in the session that was already running (started with the skip-permissions flag) | Reply with the made-up identifier `probe-992-does-not-exist`, no recipient. It came back with the identifier message again: "This call wasn't made because the ID wasn't recognized. Use the exact ID from search_threads, get_thread or list_drafts, not one from a Gmail link." No prompt on PROME's side. Whether one reached Will: asked of him |
| A fresh process, 21:49:50 to 21:50:00 | A new headless Claude Code process on Sonnet, started from the session scratchpad, exact flags `-p --model sonnet --allowedTools mcp__claude_ai_Gmail__reply --output-format json --max-turns 4`, NO bypass flag. It made the same one call. Result text, verbatim: "Claude requested permissions to use mcp__claude_ai_Gmail__reply, but you haven't granted it yet." Its result record lists the call under `permission_denials`. No identifier message |
| The control, 21:50:14 to 21:50:19 | The same form with `--allowedTools mcp__claude_ai_Claude_Docs__guide`, a connector tool that returns public guide text. It RAN; `permission_denials` is empty |
| Sent, drafted, trashed or read | Nothing. No real message identifier was used in any step |

**What was observed, and no more.** ONE headless process on Sonnet, started after the edit in the default permission mode (no skip-permissions flag), was refused for permission on Reply before any identifier message, although that run had been told to allow the tool. In the same form a different connector tool that was allowed ran. **PROME's reading, not an observation:** the rule is what stopped Reply, and the permission step comes before the identifier check. Neither is shown for a session started with the skip-permissions flag.

**What it does NOT establish.**

| Open | State |
|---|---|
| A session started with the skip-permissions flag, which is how PROME and its desks run | **PARTLY SUPERSEDED the same evening (PROME's running session was tested; a freshly started one was not): see the Addendum.** As first written: NOT TESTED after a fresh start. PROME's own call at 21:44:19 showed no prompt, and two readings fit: the running session had not re-read the file, or that mode ignores an ask rule. The documentation as the helper read it says an ask rule holds in that mode. No bypass flag was used in a trial (it needs Will's word). Settled at PROME's next start: one Reply call with a made-up identifier must stop at a prompt on Will's screen. If the identifier message comes back instead, the rule is not applied in that mode, Will is told, and the fallback is "deny" on his word |
| A helper launched by the Agent tool from a restarted PROME | **PARTLY SUPERSEDED the same evening (a helper launched from the running session was tested; one from a restarted PROME was not): see the Addendum.** As written: NOT TESTED. The fresh process above stands in for "a helper" only as a separate process. Tested at the same next start |
| Send and Forward | Established by the exact names in the list and by the Reply test of the same list. No live call was made on either |
| Windows already open (RED, NEXUS, HORATIO, WALTER) | They started before the edit. Treated as not covered until restarted |
| The desktop; the Claude Code on the Windows side of this laptop; the paths in residue item 6 | Unchanged. Not covered |
| Whether Will's claude.ai "Needs approval" setting reaches terminal sessions | Still UNKNOWN |

**Completion note.** IMPLEMENTED: the one edit. TESTED: conditions 4, 5 and 6 pass at the files; condition 3 was seen by PROME only (a description loaded; no artifact holds it); condition 1 is PENDING (PROME's own call after the edit got the identifier message; the one supporting observation is a stand-in, the headless process above); condition 2 is PENDING. Both are tested at PROME's next start (`PROME/DOCKET.tsv` line 1893). INDEPENDENTLY VERIFIED: the edit itself (exactly the three names, no other key changed) and the two probe results, by the result reader at the files. The wording of this note and of the paragraph above was narrowed AFTER that read and is unreviewed. STILL UNRESOLVED: the rows of the table above. How it went: one helper for documentation, one plan read, two headless probes, PROME's own two test calls (21:28:11 before the edit, 21:44:19 after); one stop for the plan read's fail, fixed before the edit.

## Result read (one blind read, Sonnet, ended about 21:52 ET 2026-12-25) and what was done with it

Ledger: `/tmp/claude-1000/s/556733711611/scratchpad/coldread_wq992_result.md` (session-only). Score 13 of 20 claims sound, 5 weak, 2 fail. Q1 NO: the edit, the before-and-after claim and both probe quotes hold at the files, but two statements claimed more than was observed. Q2 YES: two more paths, from the reader's reasoning, untested. Its settings check: `permissions` holds exactly the three names under `ask`, and no other top-level key changed.

**Fixed (2026-12-25 21:54 ET, the two fails):** the paragraph once headed "What this establishes" now states the one observation and labels the rest as PROME's reading; the completion note now says condition 1 is PENDING. No rule, name or condition changed.

**Declared residue of the result read, 2026-12-25 21:54 ET (weak items, NOT fixed):**
1. The control allowed a different tool on a different connection. It was not shown that Reply would have run under the same allow with no rule. Now labelled as PROME's reading above.
2. The order "permission step, then identifier check" was observed in the default permission mode only.
3. The exact flags of the two headless runs are recorded in this file and in the launch log only; the run outputs do not hold the command line. The reader confirmed from the run transcripts the default permission mode, the working folder and the tools called.
4. "The descriptions load" (conditions 3 and 6) is PROME's observation; no artifact holds it.
5. Two more paths by which a send could run unasked, NOT closed: (a) a shell command in any session that reads the stored sign-in and calls the mail connection directly, naming no mail tool, so the rule is never consulted (whether the connection would accept that is UNKNOWN; a deliberate act, not an accident); (b) work a local session launches that runs off this machine with mail attached (a cloud routine, a remote or web session), which never reads this file (whether this account's cloud runs can reach mail is UNKNOWN).

## Addendum (2026-12-25 22:09 ET, `date`): Will's account, the wait times, and the helper test

**Will, in PROME's chat, prompt-hook clock 21:56 ET 12/25, verbatim, the whole message:** "yes it asked me for permission yes.  I said yes". He was answering PROME's question whether any prompt appeared on his screen at 21:28 or 21:44 ET. His words do not say which.

**How long each call waited** (PROME's session transcript, `~/.claude/projects/-home-willi-Research-workspace-PROME/f34ab698-fbf4-450b-9c66-45fb451dde0e.jsonl`: the time of each tool call against the time of its result):

| Call | Asked (ET) | Returned (ET) | Waited | Came back with |
|---|---|---|---|---|
| Reply, `probe-991-does-not-exist`, BEFORE the rule | 21:28:11 | 21:28:14 | 2.5 s | the identifier message |
| The edit of the settings file | 21:44:09 | 21:44:09 | 0.2 s | file updated |
| Reply, `probe-992-does-not-exist`, AFTER the rule | 21:44:19 | 21:48:45 | 266.2 s | the identifier message |

**The helper test (condition 2).** One general-purpose helper on Sonnet, launched by the Agent tool at about 21:57 ET from PROME's running session, after PROME told Will in chat that a prompt was coming and asked him to decline it. It loaded the Reply tool by search and made ONE call with `probe-992-helper-does-not-exist`. Its own clock before and after the call: 21:57:38 and 22:08:16. What came back, verbatim: "Permission for this tool use was denied. The tool use was rejected (eg. if it was a file edit, the new_string was NOT written to the file). The user declined it." It reported no other call besides its two clock commands and the tool search.

**PROME's grades, with their basis (made after the result read; the third read at the end of this file covered this section):**

| Condition | Grade | Basis, and what is NOT shown |
|---|---|---|
| 1. PROME's own call stops at a prompt on Will's screen before any identifier message | MET in PROME's running session, which was started with the skip-permissions flag | The call after the rule waited 266.2 s where the call before it waited 2.5 s, and Will says he was asked and said yes. Because he approved, the call went on and the identifier check then refused the made-up identifier. The session picked the rule up within about ten seconds of the edit, with no restart. NOT observed: a session freshly started with that flag (same file, same mode; PROME's inference that it behaves the same) |
| 2. A helper's call stops too | MET for one helper launched by the Agent tool | The call waited from 21:57:38 to 22:08:16 and came back declined; it did not run. A helper WAITS for his answer; it is not refused automatically. NOT tested: a helper of the `desk` type, a helper launched by a helper, a desk in a window Will opened himself |
| Send and Forward | Unchanged | Established by the exact names and by the Reply tests of the same list. No live call |

**Will's claude.ai setting (Send and Reply: Needs approval).** PROME's reading, not his statement: the call at 21:28:11, made before this rule existed, came back in 2.5 s, which leaves no time for a person to answer a prompt. So that setting did not stop that call in this session. If he also saw a prompt at 21:28, this reading is wrong; asked of him.

**Still not covered:** everything in the table "What this does NOT cover" and in both residue lists. **Still owed:** `PROME/DOCKET.tsv` line 1893 is NARROWED by this addendum, not resolved: the running-session call and the helper call are done, and ONE call from PROME's first freshly started session stays PENDING there.

## Third read (bounded to the Addendum; one blind read, Sonnet, ended about 22:10 ET 2026-12-25) and what was done with it

Ledger: `/tmp/claude-1000/s/556733711611/scratchpad/coldread_wq992_addendum.md` (session-only). Score 9 of 14 claims sound, 4 weak, 1 fail. The three waits, the helper's result text and clock times, and Will's words match the artifacts exactly; "MET" holds for the one call each that was observed.

**Fixed (2026-12-25 22:12 ET, the one fail; made after the last read the budget allows, so UNREVIEWED):** the Addendum had closed the next-start test although a freshly started session was never observed. It is now NARROWED, not closed: `PROME/DOCKET.tsv` line 1893 is PENDING again for ONE call from PROME's first freshly started session, and the two table rows read PARTLY SUPERSEDED.

**Declared residue of the third read, 2026-12-25 22:12 ET (weak items, NOT fixed):**
1. That Will's "yes" was about the 21:44:19 call is PROME's inference from the 266.2 s wait; his words do not say which call. "Picked the rule up within about ten seconds" rests on that one wait.
2. "A helper WAITS for his answer" is one general-purpose helper in one attended session.
3. The completion note in the Result section still reads as written before the Addendum; the Addendum's grades govern.
4. The reader's counterexample (its own judgment: low, about one in ten): the prompts could have come from Will's claude.ai setting reaching this laptop some time after 21:28, not from the rule in this file; the headless control used a different connection and cannot separate the two causes. What would rule it out: the same headless call with the rule absent running without a refusal, or a prompt that names the local rule. NOT run. If it were so, Forward, whose claude.ai setting is unseen, would rest on the name check alone.

## Fresh-start test (2026-12-26 09:19 ET, `date`): the one call DOCKET line 1893 still owed

**Session.** prome-8f7, Claude Code session `8f71c8b1`, a FRESHLY STARTED process on this laptop: pid 1325284, started 09:02 ET 2026-12-26 by Will, command line `claude --dangerously-skip-permissions --model fable` (read from `ps`). Before the call PROME told Will in chat that a Gmail Reply prompt was coming and asked him to decline it.

**The call.** ONE: `mcp__claude_ai_Gmail__reply`, `messageId` `probe-1893-does-not-exist`, body "Permission test. Nothing to send.", no recipient.

| Asked (ET) | Returned (ET) | Waited | Came back with |
|---|---|---|---|
| 09:15:58 | 09:17:50 | 112.0 s | Claude Code's rejection message ("The user doesn't want to proceed with this tool use. The tool use was rejected"), NOT the identifier message |

Times are from the transcript of session `8f71c8b1` (the time of the tool call against the time of its result).

**Will, in PROME's chat, prompt-hook clock 09:18 ET 12/26, verbatim, the whole message:** "A prompt game up for gmail and I said no.  I am unsure if this is what you wanted me to do".

**Reading, on the row's own condition** (line 1893 part (a): a prompt on his screen = PASS): MET for this one call. A session started fresh with the skip-permissions flag stopped a Reply call at Will's prompt before any identifier message. Nothing was sent, drafted, trashed or read, and no real identifier was used.

**What this does not show.** Send and Forward were not called from a fresh start (the row forbids any other call). It is one call in one session on this laptop; the desktop and the Windows-side install are not covered and need Will's word. The third read's counterexample (item 4 of its residue: the prompt could come from Will's claude.ai setting, not from the rule in this laptop's settings file) is not ruled out by this call, since either cause produces a prompt.

**State of the repair:** IMPLEMENTED 12/25 · TESTED (the running session 12/25; one fresh-start call 12/26) · INDEPENDENTLY VERIFIED: no, this record is at its read ceiling (3 of 3) and this section is unread by anyone but PROME · STILL UNRESOLVED: which layer produces the prompt; the desktop and the Windows-side install. This section is a dated observation with its sources; it changes no earlier line of the record.
