# WQ-992 PROPOSAL: a rule on this laptop so that mail which sends asks Will first

**Status: PROPOSAL. Nothing changed. Not yet read by an independent reader.** Owner PROME (session prome-688, context f34ab698, laptop). Stamps in this file come from `date` or the prompt-hook clock; its history is `git log -p` on this path.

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

File: `~/.claude/settings.json`, the user-level settings file on this laptop. It is outside the repository and is read by every Claude Code session this user starts on this machine. It has no `permissions` key today. Add this key and nothing else:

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
| Sessions already running when the file changes | UNKNOWN whether they re-read settings; treated as not covered until restarted |
| Trash, labels, spam and drafts in mail; file sharing in Drive; Calendar invitations (an invitation emails its guests) | Open to PROME, to a helper a desk launches and to windows Will opens himself. The desk definition withholds them from a named desk only. Not proposed here: his question was about sending, and WALTER trashes some mail by its charter (step 7k). Adding any of them is his call |
| Under "ask", what a background desk does when the prompt appears | UNKNOWN (it may wait for him or be refused); condition 2 observes it |
| claude.ai chats and the desktop app | Governed by his claude.ai setting, not by this file |
| Whether his claude.ai setting reaches terminal sessions | Still UNKNOWN. This rule makes the answer unnecessary for Send, Reply and Forward on this machine |
| Reading mail | Unchanged: a desk reads only inside its own folder and writes summaries, never email bodies (`2026-12-23_wq965-RULED.md`) |

## Reviews

Two-read class under `PROME/CLAUDE.md` § Session Process Controls, Review budget (the edit changes a permission): ONE blind read of this record before the edit, ONE of the result after. Reads so far: 0.
