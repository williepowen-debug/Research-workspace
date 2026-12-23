# Bash sandbox, Linux/WSL2: official docs, fetched 2026-12-23 (local claude 2.1.357)
B=https://code.claude.com/docs/en

## 1. What is restricted
Writes: working dirs, temp dir, a few others. Reads: most files allowed; some credential dirs hidden (~/.ssh mostly, ~/.aws, Claude sign-in tokens). Network: allowed hosts only; list starts empty.
- "Writing files | Your working directories, a temporary folder at `$TMPDIR`, and some other folders" ($B/sandbox-reference)
- Others: "`/tmp/claude` and `~/.npm/_logs`" plus added directories ($B/settings-reference#sandbox-filesystem)
- "Install bubblewrap and socat, two programs the Linux sandbox uses." ($B/sandbox-setup) WSL2 supported. WSL1 is not: "On native Windows or WSL1, run Claude Code in WSL2" ($B/sandbox-troubleshooting)
- "Bash sandboxing isn't a security boundary." ($B/sandboxing)
- Caveat: cwd in a repo SUBFOLDER: "the repository's `.git` folder can be outside the writable folders." ($B/sandbox-troubleshooting)

## 2. Turning it on, keys
`/sandbox` (writes project .claude/settings.local.json) or "sandbox.enabled": true in ~/.claude/settings.json. Keys are "Any file" scope (user, project, local, managed), with lockdown limits on repo files.
- sandbox.filesystem.allowWrite / denyRead; sandbox.network.allowedDomains; sandbox.excludedCommands
- Hard allowlist: sandbox.network.strictAllowlist. Refuse start if sandbox can't run: sandbox.failIfUnavailable.
- "By default, Claude's commands run outside the sandbox when sandboxing is unavailable" ($B/sandbox-setup)

## 3. Subagents
Yes, same sandbox. Per-subagent sandbox: NOT DOCUMENTED (the frontmatter field table has no sandbox field).
- "Subagents use the same sandbox." ($B/sandboxing)
- Fields include permissionMode and hooks ($B/sub-agents).

## 4. Escape hatch
Claude may retry unsandboxed; bypassPermissions, auto mode or an allow rule can approve with no prompt. Forbid with "sandbox.allowUnsandboxedCommands": false (default true).
- "`false`: Claude Code ignores the `dangerouslyDisableSandbox` parameter when the value in effect comes from user settings, `--settings`, or managed settings. By default, the same applies when the value in effect comes from a project or local file." ($B/settings-reference#sandbox-allowunsandboxedcommands)
- excludedCommands and `!` commands still run outside. To get a prompt instead: ask rule Bash(dangerouslyDisableSandbox:true) (same page).

## 5. bypassPermissions
The sandbox still applies to sandboxed commands, but the network and escape checks no longer prompt.
- "`bypassPermissions` | The command connects with no prompt | The command can run with no prompt, apart from actions no mode auto-approves" ($B/sandbox-reference)
- So for real limits set strictAllowlist: true AND allowUnsandboxedCommands: false.
- "A denied domain, the `strictAllowlist` setting, or the managed `allowManagedDomainsOnly` setting can refuse a host ... before your permission mode sees it." (same)

## 6. git and nested claude
git over HTTPS: github.com must be allowed; "Credentials for npm, the GitHub CLI, Git over HTTPS, Docker, and Kubernetes stay readable" ($B/sandbox-reference).
git over SSH: needs host allowed with no port, key added to allowRead, key file not agent: "the SSH agent's socket is blocked by default." Fallback: excludedCommands "git fetch *", "git pull *", "git push *"; `cd` or `git -C` can keep them sandboxed ($B/sandbox-troubleshooting#sandboxed-git-commands-fail-over-ssh)
Writes to .git/config fail (protected), e.g. `git push -u` may not record upstream (my inference).
Nested `claude` inside the sandbox: NOT DOCUMENTED on the pages read. Related: sandbox hides "Claude Code | Its sign-in token files" and protects most of ~/.claude, so it may fail to sign in or save state (inference; test it).

## 7. PreToolUse hook failure
Lets the call THROUGH by default, both crash and timeout.
- "Non-blocking error: your hook exits with any other code, or fails in some other way ... The action proceeds unless the hook is one whose failure blocks the action" ($B/hooks)
- "On `PreToolUse`, a timed-out `command`, `http`, or `mcp_tool` hook doesn't block the tool call, except for hooks whose failure blocks the action." ($B/hooks)
- Fix: "onFailure": "block" on the hook (v2.1.295+; you have 2.1.357) ($B/hooks#block-the-action-when-a-hook-fails)
- Nuance: exit 1 with valid JSON on stdout can still decide the outcome.
