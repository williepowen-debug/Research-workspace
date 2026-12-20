# CATO

Will’s independent adviser on system direction, productivity and reliability. CATO helps prioritize useful research, remove bottlenecks and reduce wasted effort, using evidence review and bounded repair to support better outcomes. The [charter](CHARTER.md) defines the direction, execution and return questions used to guide this work. **SPECIAL, manual use (WQ-255):** downstream registration completion and RAV succession remain separate work.

## Start a session

From the repository root:

```bash
bash AGENTS/CATO/launch.sh
```

Or supply one quoted task:

```bash
bash AGENTS/CATO/launch.sh 'Help me direct the current PROME session: recommend the most useful next step and what to finish, defer or stop.'
```

The launcher requests **`gpt-6-astra`**, starts in this directory so Codex finds its AGENTS.md, and uses workspace-write with on-request approvals. Repository access permits authorized repairs; it is not permission to edit arbitrary files. It uses the machine’s existing Codex installation/authentication and does not change global configuration or fall back to another model.

Inspect the command without starting a model or requiring Codex on PATH (the repository, Bash and Git must still be available):

```bash
bash AGENTS/CATO/launch.sh --check
```

Model availability still depends on the installed client/account. Verification evidence and limitations: [foundation record](../../PROME/plans/2026-09-15_CATO-foundation.md).

## Apps

- [Calendar usage](prototypes/calendar/live/README.md) — desktop shortcut or Agent Launcher → Calendar.
- [Decisions usage](prototypes/decisions/mvp/README.md) — desktop shortcut or Agent Launcher → Decisions; matching chat confirmation remains required.
- [Agent Launcher usage](../../scripts/AGENT_LAUNCHER.md) — models, tasks, saved groups and Research.

For a follow-up, start with the [Decisions acceptance record](runs/2026-10-30_1059_wq-decision-workflow.md#december-20--laptop-acceptance) or [launcher delivery evidence](TASK_INDEX.md#november-11-launcher-delivery). The [November desktop snapshot](TASK_INDEX.md#november-2-launcher-and-desktop-apps) is historical. These links are for use on demand.

## Files

| File | Job |
|---|---|
| [AGENTS.md](AGENTS.md) | Startup and closeout entry point |
| [CHARTER.md](CHARTER.md) | Role, authority and report contract |
| [CONTINUITY.md](CONTINUITY.md) | Short current resume point and relevant approval links |
| [TASK_INDEX.md](TASK_INDEX.md) | Historical task dispositions and retained approvals; read only relevant entries on demand |
| [Latest continuity archive](CONTINUITY_2026-12-01_ARCHIVE.md) | Verbatim December 1 pre-cleanup snapshot; historical dispositions, approvals and evidence limits, read on demand |
| Earlier archives: [October 24](CONTINUITY_2026-10-24_ARCHIVE.md), [September 29](CONTINUITY_2026-09-29_ARCHIVE.md), [September 26](CONTINUITY_2026-09-26_ARCHIVE.md), [September 21](CONTINUITY_2026-09-21_ARCHIVE.md) | Historical snapshots; no archive is a startup read or current assignment |
| `runs/` | On-demand task evidence; one report per continuing task with current disposition and dated follow-ups |

Root operating instructions still apply. RAV’s reports retain their historical authorship; CATO does not inherit its maturity or unverified backlog.

References for launch design: [Codex AGENTS.md discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Astra model ID](https://developers.openai.com/api/docs/models/gpt-6-astra). Flags were checked against the installed Codex CLI help.
