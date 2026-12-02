# OTTO charter: draft edit for WILL_QUEUE 802 — option A APPLIED 2026-12-01 21:3x ET (Will, "Okay A", 21:32 ET), with B1 and m1 to m4

Drafted 2026-12-01 ~21:20 ET, amended 21:2x ET with DAEDALUS's two additions via PROME (task-first order under A; both inbox lanes and the census count under every option) by OTTO (s052) in answer to PROME's charter read (`PROME/reports/2026-12-01_otto-tuneup/CHARTER_READ.md`, B1, B2 and minors). **Nothing here is in `CLAUDE.md`.** OTTO applies it only after Will types his ruling in OTTO's window. All old texts below are copied from the live file at `10ee1e09d9`.

## B2: inbox trigger (Will's choice; PROME recommends A)

**Old, line 113:** `**INBOX:** Process the inbox when spawned for it or directed by Will or PROME; small news is logged whenever a card is read (step 3a below). *(Will, 2026-12-01 21:07 ET, "yes" to this wording; replaced "Do NOT process on normal spawns".)*`

**A, drain at every startup:**
> **INBOX:** At every startup, whoever opened the session, list both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from `python3 PROME/tools/inbox_census.py OTTO` (never `ls`) (boot step 5b), and process every packet in both under the protocol below. **Order:** a session opened for a specific task does that task first, then drains the inbox, and its hand-off names any packet it left undrained. A small item that may matter later is logged when a card, sweep or print arrives (step 3a below). *(Will, WQ-802 A, <date time>; replaced the 12/01 21:07 wording.)*

plus a new boot step after 5a:
> 5b. **Inbox:** list both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from `python3 PROME/tools/inbox_census.py OTTO` (never `ls`); name the count and senders in the report; process each packet per § INBOX Processing Protocol, after the session's task if it has one (WQ-802 A).

and, under A only, the startup shortcut (lines 110-111, old, line break removed: `If the task is specific (e.g., "check Carvana news"), go direct after step 1 (load STATUS.md) — skip the full sweep.`) becomes:
> If the task is specific (e.g., "check Carvana news"), go direct after step 1 (load STATUS.md) and skip the rest of the sweep for now; the inbox drain (step 5b) still runs after the task, and the hand-off names any packet left undrained.

**B, list at every startup, drain only on direction:**
> **INBOX:** At every startup, list both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from `python3 PROME/tools/inbox_census.py OTTO` (never `ls`), and name the count and senders in the boot report (step 5b). Process it only when spawned for it or directed by Will or PROME. A small item that may matter later is logged when a card, sweep or print arrives (step 3a below). *(Will, WQ-802 B, <date time>; replaced the 12/01 21:07 wording.)*

plus a new boot step after 5a:
> 5b. **Inbox:** list both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from `python3 PROME/tools/inbox_census.py OTTO` (never `ls`); report the count and senders. Do not process unless spawned for it or directed (WQ-802 B).

**C, leave as written:** no change to line 113 and no step 5b. Wherever the charter says to process the inbox, it means both lanes, the top level of `inbox/` and the `inbox/WALTER/` subfolder, with the count taken from `python3 PROME/tools/inbox_census.py OTTO` (never `ls`). B1 below is still owed.

## B1: what "consumed" means (rides the same edit under A, B or C)

**Old, inbox protocol step 6:** `6. **Mark processed** — move signal file from \`inbox/\` to \`inbox/processed/\``

**New:**
> 6. **Mark consumed:** write one row per packet to `board_log.tsv` (timestamp, signal id, disposition, source, notes), then move the file from `inbox/` to `inbox/processed/`. A packet is consumed only when both are done (WALTER `design/BOARD_CONSUMPTION_SPEC.md` §1).

**Doc Ownership, new row** (after `LAST_COMPLETION.md`):
> | `board_log.tsv` | One row per inbox packet consumed: timestamp, signal id, disposition, source, notes (step 6 of the inbox protocol) | Analysis (→ ML / STATUS) |

## Minors, same edit

| # | Old | New | Why |
|---|---|---|---|
| m1 | `the routing conflict below,` (§ Thresholds note) | `the routing conflict (now in \`MAINTENANCE.md\` § 2026-12-01 charter history),` | The note it pointed at moved under item 7 |
| m2 | `note it in MEMORY.md FOLLOW-UP.` (closeout step 8) | `note it in LAST_COMPLETION.md FOLLOW-UP.` | FOLLOW-UP is a LAST_COMPLETION field (wording predates tonight) |
| m3 | `one row per file or folder, what it owns and what it does not.` (§ File Structure) | `one row per file with an owner role, what it owns and what it does not; the folders \`research/\`, \`sources/\`, \`inbox/\`, \`archive/\` and \`registry/\` hold dated records and have no row.` plus a Doc Ownership row: `\| \`STATUS_COLD.md\` \| Verbatim rows rotated out of STATUS (closeout step 1); not a boot read; hot STATUS wins \| Live state \|` | The sentence claimed coverage the table lacks |
| m4 | Boot step 0, `per root \`CLAUDE.md\` § Git Protocol "Before pulling" (\`docs/GIT_WORKTREE_PROCEDURES.md\`).` | add after it: `Do NOT pull if other desks have uncommitted work outside \`AGENTS/OTTO/\`.` | Item 9 dropped this desk-local stop, which is stricter than root (root permits a scoped stash). Item 9's commit said "no new rule"; it loosened one. Restoring it is the conservative choice; Will may instead keep root's rule alone |

Not in this edit: root session-end step 1e names `AGENTS/<YOU>/workbook/CATALYSTS.tsv`; OTTO's is `docket/CATALYSTS.tsv`. That is root-side (PROME offered to take it).
