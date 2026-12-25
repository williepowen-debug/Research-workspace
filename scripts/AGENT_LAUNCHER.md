# Agent Launcher

Double-click **Agent Launcher.cmd** on the Windows desktop for the graphical
app, or run `agents-gui` from WSL. Search by name or topic, select **Claude Opus**,
**Claude Fable**, **Codex Astra**, or **Codex Sol**, then start a new conversation
or resume. Claude Opus is the starting choice for all agents, including PROME,
except CATO (Astra) and NEON (Gemini 4 Neon High). Loading a saved group
restores its saved model choices. An optional task applies to a new conversation; clear
the task box to enable Resume. Resume opens the selected runtime's saved-session
picker in its terminal, except Gemini, which continues the latest conversation. The app stays open for more launches; closing it leaves
the agent windows running.

Choose **Favorites**, **All agents**, or a category on the left. Each agent row
shows its name, short job description, and activity/due-work information. Click
the name for full details; use its checkbox to include it in a batch. Checked
agents stay selected across categories and searches. **Clear selection** removes
all checks.

**Favorites:** select an agent and click **Add favorite** beside its name. Use
**Remove favorite** to unpin it. Pinning never checks an agent for launch or changes
its model/instructions. The app opens on Favorites when you have configured agents
pinned there; otherwise it opens on All agents. Search also finds agents outside
Favorites. Clear search to return to the selected category.

Favorites are saved for this Windows account in
`%LOCALAPPDATA%\ResearchAgentLauncher\favorites.json`, with a previous-version
backup. They do not sync between computers. **Reload favorites** picks up changes
from another launcher window. A stale write or unreadable file is refused without
overwriting it. Removed/unavailable names stay in the preference file but cannot
appear as launch targets; other favorites keep working.

**Consumer specialists:** CARL's six specialists are collapsed beneath CARL in
All agents and Jobs & consumers. Click **Show consumer specialists**, or
highlight the section and press Enter/Space, to expand it. Collapsing preserves
checked specialists and their instructions, and the section shows how many are
selected. Search, Favorites and Due today / overdue show matching specialists
directly. Opening a specialist from Selected & groups or the Instructions dropdown
expands its section automatically. A section heading is never a launch target.

The browsing categories are **System & coordination**, **Research & decisions**,
**Markets & instruments**, **Banks & credit**, **Jobs & consumers**,
**Housing & property**, **Industry & technology**, **Energy & resources**,
**Global economies**, **Politics & conflicts**, and **Personal learning**.
KREW and QUBE join HENRY, LIQUID, BOND and VIOLET in Markets & instruments.
HOMER, CREED and CORAL share Housing & property; MARCO joins LABOR and CARL
in Jobs & consumers. OTTO, CRUISE and CYPHER join ISHM and VULCAN in
Industry & technology. Favorites and saved groups remain available for your
own combinations across subjects.
These are personal browsing categories, not changes to desk responsibilities.

With multiple agents checked, **Apply edits to all selected agents** defaults on.
Changing the model, typing instructions, or applying a preset updates every checked
agent, including those hidden by search. Model changes preserve each agent's
instructions; instruction changes preserve their models. Mixed settings are labelled
until you replace them. CATO supports Codex only, so a selection containing CATO
offers Astra and Sol for shared model edits.

For an individual override, click its name on **Selected & groups**, choose it in
the **Instructions** agent dropdown, or uncheck **Apply edits to all selected agents**.
The other agents keep their settings. Recheck the option to edit the group again.
Changing selection membership or loading a group restores the shared-edit default
without copying or replacing existing settings.

To save a group, check its agents, choose their runtimes, type a name in
**Saved groups**, and click **Save selected**. Choose that name and click
**Load** next time. Loading restores the checked agents and their runtimes;
it starts nothing. Saving an existing name or deleting a group asks first.
Groups store agent names and runtimes. Task text remains in the current app
window, and loading a group preserves those current task edits.

The **Instructions preset** dropdown offers **Orient and report status**, **Continue
approved work**, **Prepare handoff**, **CATCH-UP**, and **ORACLE daily read**. **Apply** uses the current editing scope:
all selected agents by default, or the individual agent when overriding.
**Manage...** also offers an explicit apply-to-all-selected action.
The preset fills the task box so you can edit it before launch. Replacing
existing task text asks first. These prompts retain existing assignment and
approval conditions; choosing a preset starts nothing.

**CATCH-UP** asks the desk to boot, update its files with new data within approved
workstreams, drain its inbox, complete authorized owed work, and close out and
report. It preserves approval conditions and returns new or unclear directions
to Will. It is an explicit editable preset; ordinary startup and model defaults
are unchanged.

**ORACLE daily read:** choose ORACLE in the Instructions agent dropdown to edit it
individually, then apply this preset. It checks missed days, uses an already-logged
scheduled read when present, grades the daily oil-market rows, and reports state
changes to PROME. The supplied instructions remain editable; applying the preset
starts nothing. Use **New conversation** when ready. This is a manual shortcut,
not a schedule.

**Due work:** list badges show overdue, due-today and undated open docket rows.
Choose **Due today / overdue** to filter the list (unknown evidence and undated
work stay visible), or **Due work** in the evidence dropdown to color rows by
due status. Details retain the full description, owner, COVERED annotation and
notes. Counts follow the export's first owner token; secondary consumers and
informed desks are not counted as owners. Will-owned and unmatched-owner rows
are listed separately in PROME's details, without counting them as PROME work.
This uses PROME's `spawn_list.open` v1 export, in Eastern time: **DOCKET only;
GATES is not included**. Owed is not the same as should launch. Missing or failed
evidence says **Due unavailable**, never zero owed.

The existing batch preview also shows dated unresolved PROME touches when found,
including earlier dates. Grouped older work shows its record count and date
range; it remains unresolved. Missing/malformed rows or a mismatch with the
view’s unresolved total show evidence unavailable. This is a snapshot of `ORCH_INFLIGHT.md`, not proof that
a desk is still running; no listed touch does not establish that it is idle.
The line is advisory and adds no confirmation dialog or live-session inventory.

Saved groups persist for this Windows account at
`%LOCALAPPDATA%\ResearchAgentLauncher\groups.json`; they are local preferences
and do not sync through Git. The previous valid version is retained as
`groups.json.previous` when saving over an existing file. If another app window
saved changes first, use **Load** to refresh before saving again. An unreadable
preferences file is preserved and reported; the normal launcher still works.

For multiple agents, choose shared settings, make any individual overrides,
then click **Review & launch**. The preview lists every checked agent,
runtime, and task; **Cancel** starts nothing. **Launch selected** starts new
conversations in separate windows. Startup requests are handled one at a time,
while the opened conversations run together. A failure is shown in the results
and does not prevent the remaining agents from starting. Successful agents are
unchecked; unsuccessful or cancelled agents stay checked, with no automatic
retry. Runtime/task choices last while this app window is open.

**New conversation** and **Resume conversation...** act only on the highlighted
agent and are enabled in individual editing mode. Batch launching starts new conversations;
resume continues through the individual saved-session picker. **Stop remaining**
cancels requests that have not started. The current request may finish. Closing
the launcher cancels queued requests; it never closes opened agent
terminals. Reopen the launcher to load an updated interface.

The app uses native Windows Forms with no extra UI package installation. It
requires Windows PowerShell, WSL, and Windows Terminal. Missing setup is shown
in the list/details and checked again on each launch. Hover over a long status
message to read it in full. A startup acknowledgement confirms only the CLI
process; login and completed agent boot still belong to the agent window.

For the original terminal menu, run `agents` in WSL. Choose an agent, runtime,
and **new** or **resume**.
The selected agent opens in a **separate Windows Terminal window**, titled with
its name and model. The launcher explicitly selects the current WSL distribution
profile (Ubuntu on Will's machine) and runs the CLI inside that distribution,
with the configured Linux account and agent folder. The menu stays open for the next selection. Q closes the
launcher menu without stopping the agent windows. No session starts until you
choose an action. Windows Terminal and WSL are required for the default mode.

The menu uses bold headings, subtle cyan option numbers, muted hints, and
word wrapping sized to the terminal. Runtime and new/resume choices have their
own clear panels. It inherits your terminal's theme without changing settings.
Use `NO_COLOR=1 agents` for plain text; redirected output and basic terminals
automatically omit color codes. Restart an already-open launcher to load updates.

```bash
agents                         # persistent menu; separate agent windows
agents carl                    # choose new/resume; open a new window on Sol
agents carl --opus              # CARL on Claude Opus, choose new or resume
agents prome --fable            # PROME on Claude Fable
agents carl --astra --new       # CARL on Codex Astra
agents stue --sol --new         # start STUE on Sol
agents polly --resume           # choose a saved POLLY Codex conversation
agents cato --new               # existing CATO Astra launcher
agents carl --same-window       # use this terminal instead
agents --same-window            # menu; run here and return after the agent exits
agents carl --dry-run           # inspect the command; start nothing
agents --list                  # configured names and missing folders
```

For an explicit task on a new session:

```bash
agents carl --new --task 'Review the latest approved consumer-credit work.'
```

The task is passed as text after the startup instructions, never evaluated as
shell code. Resume opens the selected runtime's own session picker; it never
guesses the newest session. If the agent is already running, return to that
terminal. For a detached tmux terminal, use `tmux ls` and `tmux attach -t NAME`.

Named commands such as `agents carl --new` return after the new window
acknowledges its CLI process. This confirms process startup, not login or a
completed agent boot. If window startup fails or is not confirmed, the launcher
reports it and never retries automatically; inspect the named window first.
Without Windows Terminal, use `--same-window`; there is no silent fallback.

## Reading saved research

Reopen the launcher and choose **Research**. Browse or search saved Markdown from
**CARL, BROCK and LIQUID** without starting an agent. Choose a desk and document
type, enter a phrase, and press Enter or **Search**. Search is a case-insensitive
literal match across titles, paths and the full included text. Hover over a row
for its full path and match context; select it to read the original document.

The pane shows **original Markdown source**, including caveats, links and table
delimiters. Use **+ / -** to zoom, disable **Wrap lines** for wide tables, and use
**Ctrl+F**, **Next** and **Prev** to find text within the document. Text can be
selected and copied. **Copy path** copies its repository-relative path. Recognized
HTTP(S) links open only when clicked; relative Markdown links remain copyable.

The collection includes each desk's `STATUS.md` and `NEXUS_BRIEF.md`, plus CARL's
`research/`, BROCK's `research/` and `reports/`, and LIQUID's `research/`,
`reports/` and `audits/`. Archives, hidden/source/data/cache folders, symlinks
and non-Markdown files are excluded. This is a configured collection, not a
search of all fleet evidence. **Path date** comes from a filename or folder;
it does not establish evidence freshness.

The first visit scans local files. **Refresh files** discovers newly saved work
and updates the search snapshot. Selecting a document rereads its current text.
If the open file changes, a notice preserves your view until you choose **Reload**.
An unreadable or changing file retains the previous complete view. Incomplete
searches show their reasons; zero matches in an incomplete scan is not proof of
absence. **Cancel read** ignores the pending result without stopping launches.

Reads and searches use a separate worker and never change desk files, launch
settings or groups. The main window is still shared. Limits are 1 MiB per file,
32 MiB/1,000 documents per scan, 10,000 directory entries, depth 12 and a
10-second scan budget, with a 20-second UI response timeout. No database, new
package, model call, automatic Git pull or research refresh is installed.
The source configuration is `scripts/research_sources.json`.

## Decisions

The **Decisions** tab opens the local daily desk with **Open Decisions**. It reads the existing queue, personal tasks, saved replies and owner receipts. Response controls are near the top of each actionable item; full conditions remain in the review. The completed WQ-558 pilot is retained in History. This starts no agent and does not touch the agent launch queue/history.

**Check this computer** reads the desk and reports source errors without saving an answer. Existing installed shortcuts read the current repository scripts; no reinstall is needed. The command is `python3 -B AGENTS/CATO/prototypes/decisions/mvp/app.py --open-browser`.

The completion build opens read-only until its final independently accepted build record is published by PROME. After acceptance, Save & deliver preserves the reply and transports its exact file plus an inbox pointer. PROME retains ruling/receipt ownership and matching-chat confirmation. The app does not replace the authoritative queue. [Usage, acceptance, owner commands and rollback](../AGENTS/CATO/prototypes/decisions/mvp/README.md).

## Calendar

Reopen the launcher, choose **Calendar**, then **Open Calendar**. The local browser
view starts with today’s agenda, a compact week strip, and a details panel.
Week Grid remains available, with previous/next week, Today, search and owner filters. **Refresh sources** reads current local files;
it does not fetch GitHub or reverify external release schedules. Keep the separate
service window open while using the calendar; Ctrl+C stops it.

Coverage includes HENRY's dated economic table, PROME's open-docket export, dated
gate reviews and all six currently registered catalyst ledgers. The coverage
panel names unavailable sources and limitations. Housekeeping starts hidden;
unknown categories have their own counted, expandable Unclassified list.
Overdue, uncertain and undated records remain accessible. Open an item for full text.
No agent, reminder or scheduling action is offered. **Check source coverage**
prints diagnostics and waits for Enter. [Reader scope and checks](../AGENTS/CATO/prototypes/calendar/live/README.md).

## Activity dates and highlighting

The Agents tab shows the last confirmed **launch here** and the last **saved work**
commit for the selected agent. Choose which source drives the list highlighting:
amber at seven elapsed days, orange at fourteen. Missing or unavailable history
stays neutral; a future timestamp says **Clock ahead**. These colors are browsing
hints, not a schedule or recommendation to launch an agent.

Launch history is machine-local and only covers this launcher. Manual starts and
PROME launches may be absent. Failed/cancelled attempts do not update the last
confirmed launch. Activity keeps the latest 100 attempts plus each agent's latest
confirmed launch; **Reload launch history** picks up other launcher windows' writes.
Older Claude history says **model unrecorded** because it did not capture the model.

Saved work means the latest local Git commit touching the agent folder, excluding
inbox/outbox and configured nested agent folders. It can include another owner's
changes and does not prove the agent ran or completed research. The details include
a date, commit subject/hash, and snapshot time. On **Activity**, **Refresh Git / due**
reloads local Git, docket and unresolved-touch evidence in the background while
preserving checked selections, search, category, models and instructions. If the
highlighted desk stops matching a due-work filter, the list highlights its first
remaining result; check the displayed name before using an individual launch.
Launch buttons
wait for refresh to finish; editing stays available. Failed refreshes are visible
and retain the previous dated snapshot. Configuration changes still require reopening.
Nothing fetches from the network or scans running sessions. The age legend names
the selected evidence source, and the instruction summary has multiple scrollable lines.

Close older launcher windows and reopen after this update so all windows use the
new model choices and history format. Agent terminal sessions can remain open.

## Defaults and scope

- The app and terminal launcher default to **Claude Opus 5.6**, except CATO and NEON.
- Choosing Codex Sol uses **gpt-6.1-sol** with full access and approval prompts disabled.
- Claude uses `--dangerously-skip-permissions` and an explicit `--model claude-opus-5-6`
  or `--model fable` for both new and resumed conversations. The selection
  overrides older configured Claude model flags, including CYPHER's.
  The **Claude Opus** menu choice and saved Opus groups request 5.6 explicitly;
  already-running agent sessions keep their current model.
  Legacy `--claude` and saved-group Claude entries resolve to Fable for PROME
  and Opus for other agents. Existing saved groups with explicit Sol keep Sol.
- Codex choices explicitly request `gpt-6.1-sol` or `gpt-6-astra`.
- **Kimi K3.1 Pro** is available for fleet desks in both model selectors and the
  terminal menu (`agents CARL --kimi --new`). It explicitly requests
  `kimi-code/k3.1-pro` from the installed Kimi Code CLI. The launcher checks PATH
  and the standard `~/.kimi-code/bin/kimi` installation location.
  New sessions open interactively in the selected desk folder with a private,
  launch-specific profile and the exact prepared instructions. **Type Start in
  the Kimi window** to begin. Resume uses Kimi's session picker and restores that
  session's bound profile. The launcher retains those local profiles for resume,
  uses `--yolo` for new and resumed sessions (routine commands and edits run
  automatically; risky actions can still ask), and does not change Kimi account
  configuration. If `GITHUB_PERSONAL_ACCESS_TOKEN` is missing, the launch helper
  reuses the existing `gh auth token --hostname github.com` login in Kimi's child
  environment only. It never prints or saves the token; an explicitly supplied
  token takes precedence. Without an available login, Kimi reports the connector
  warning as before. Close and resume an existing Kimi window through the launcher
  to apply these changes.
  Saved groups, batch review and launch history retain the Kimi selection.
  This uses the installed 2.3.3 CLI's documented
  [interactive agent-file and session options](https://moonshotai.github.io/kimi-code/en/reference/kimi-command).
- CATO offers Astra and Sol with **workspace-write / on-request** for both.
  Claude and Kimi remain unavailable for CATO under its existing runtime policy;
  selecting Sol does not broaden permissions.
- WALTER's Telegram connection was retired by Will on October 27, 2026.
  New and resumed sessions launch without Telegram channel flags.
- CARL's specialists use their nested folders. Project folders and startup files
  are checked; the launcher never creates missing desks or substitutes another.
- The configuration contains 55 launch targets, including KREW and QUBE
  (Markets & instruments), CYPHER (Industry & technology), YURI
  (Politics & conflicts), and HORATIO and VIRGIL
  (Personal learning). ARCHITECT, CAREER and ZION remain removed from the menu;
  their folders and saved sessions are untouched. Legacy reference is absent.
  HORATIO is Will's private thinking partner at `WILL/private/horatio/`;
  VIRGIL needs its private project at `WILL/private/fellowship/` on each machine.
  These folders are gitignored: syncing the launcher does not install or transfer
  either project's instructions, history or conversations. HORATIO's project is
  currently laptop-only; restore it separately before using it on the desktop.
  A fresh project starts
  with **Start**; **Resume** only selects conversations available on that machine.
  Reopen the app after configuration changes to load the updated list.
  It is a personal menu, not a new fleet roster, schedule,
  or grant of launch authority. Existing restrictions, including CREED's manual
  permission condition, remain with their owners.

Each agent window holds a local file lock while its interactive child CLI runs.
The menu process does not own that lock and can close independently.
Two launcher windows using the same cache directory cannot simultaneously open
the same resolved folder, even with different runtimes or names. Setting
`XDG_CACHE_HOME` differently between launch environments creates separate locks.
This does **not** detect manually opened
sessions, a Codex task that outlives its terminal, other launchers, or sessions
on another machine. Killing the launcher parent can release the lock while its
child remains alive. A released lock never proves a desk is idle or complete.
Old lock files do not block: the operating system lock, not stored PID text,
determines whether another launcher window holds the folder.

No Git pull, background wake, direct message, global process scan, or automatic
restart occurs. A failed command is reported with its exit code, never retried.

## Files and installation

- `scripts/agents.py`: menu, command construction, and local terminal supervision.
- `scripts/agents_gui.py` and `scripts/agents_gui.ps1`: desktop interface and
  single-use launch requests, using the same validated plans and window backend.
- `scripts/kimi_launcher.py`: interactive Kimi profile/instruction handoff;
  local files live under `~/.cache/research-agent-launcher/kimi/`.
- `scripts/agents.json`: editable launch targets/settings; read on each invocation.
- `scripts/install_agents.py`: creates the local shortcuts; starts no agents.
- `~/.local/bin/agents`: machine-local shortcut, outside Git.
- `~/.local/bin/agents-gui`: machine-local desktop-app command, outside Git.
- `~/.cache/research-agent-launcher/`: local lock files (or under `XDG_CACHE_HOME`).
- `windows/` under that cache: single-use window requests and startup/exit
  receipts. Requests include the command/task text, are private to the user,
  and are not synced through Git. A claimed request is never replayed.
- `gui/` under that cache: private local app snapshots, task requests, and
  results. Configuration is reloaded before each launch; reopen the app to
  refresh its displayed list. These files are not a record of fleet activity.

Repository paths in the configuration are relative to the checkout. Separate
projects use `~/...`, resolved against the current user's home. Configuration
changes take effect next launch. Keep startup instructions in the owning desk.

After syncing the repository to another machine, install its terminal shortcut:

```bash
python3 ~/Research-workspace/scripts/install_agents.py
```

Optional Windows desktop launcher (use that machine's real desktop path and
installed distribution name):

```bash
python3 ~/Research-workspace/scripts/install_agents.py \
  --gui --desktop /mnt/c/Users/willi/OneDrive/Desktop --distro Ubuntu
```

Add `--dry-run` to inspect exact files before installation. With `--gui`, the
installer upgrades its own exact original desktop menu shortcut, preserving
`Agent Launcher.cmd.terminal-menu.bak` first. Other differing files and symlinks
are refused. Omit `--gui` for a fresh terminal-only installation. Identical installations
are reusable. No shell/profile files are edited. The desktop launcher uses the
specified WSL distribution and installer user's Linux account.

Direct fallback if the shortcut is unavailable:

```bash
python3 ~/Research-workspace/scripts/agents.py
python3 ~/Research-workspace/scripts/agents_gui.py
```

## Validation

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover \
  -s scripts/tests -p test_agents_launcher.py -v
```

Tests use isolated projects and fake CLI executables; they never call a model.
For an opt-in native Windows control/screenshot check, run
`python3 scripts/agents_gui.py --smoke-test`. For a full GUI batch-preview and launch test
through Windows Terminal using only fake CLIs, run
`python3 scripts/tests/probe_agents_gui.py`. Both open and close test windows;
they leave their evidence under the printed local cache or temporary directory.
The batch probe checks background refresh with prepared settings preserved,
cancellation, mixed runtimes and separate tasks, two
concurrent fake CLI processes, and continuation after a missing-folder failure.
Dry-run checks paths, required startup files, and executable presence, not account
access, model availability, full runtime behavior, or whether another owner is
running. A real Windows Terminal-to-WSL test passed with a harmless fake CLI,
including an interactive terminal and exact special-character path/task transfer.
The first test exposed WSL shell parsing; the final route uses `wsl.exe --exec`
to bypass that shell. Live model/account startup remains the next observation.

Windows Terminal behavior uses Microsoft's documented
[`-w new`, titles, and `--suppressApplicationTitle`](https://learn.microsoft.com/en-us/windows/terminal/command-line-arguments).

## NEON and Gemini (Antigravity)

NEON appears under Research & decisions and defaults to Gemini 4 Neon High.
It launches `agy --model gemini-4-neon-high --prompt-interactive <instructions>`
in `reviews/`, explicitly loading `reviews/NEON_BOOT.md`. Optional task text is
appended. It is a standalone reviewer, with no fleet registration. Antigravity's
normal permission prompts remain enabled; the read-only default is an instruction,
not an enforced filesystem sandbox. Resume uses `--continue`, continuing the most
recent conversation, not a session picker. Use New for a fresh boot.
Gemini is also available in the model selectors and terminal menu (`--gemini`);
CATO keeps its existing Codex-only choices. Saved groups and history retain Gemini.

On the laptop, sync the repository and reopen the existing launcher. The boot file
travels with Git. Antigravity itself and its login do not: `agy` must be installed
and on the laptop's WSL PATH, with access to `gemini-4-neon-high` (`agy models`).
If absent, launch preflight reports the missing executable. Desktop conversations
and authentication are not transferred by this update. No shortcut reinstall is
needed for an existing launcher pointed at this checkout.
