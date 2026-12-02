# OTTO boot audit, second pass — 2026-12-01 22:25–22:35 ET (s054, Claude Code, Opus 5.5)

**Ask (Will, 12/01):** boot, review and audit the protocol, report efficacy, highlight friction.
**Method:** cleared context; ran Startup steps 0–5b as written; re-tested the s053 fixes (`AUDIT.md`, same folder); checked each boot surface against the artifact it summarizes. This pass is scoped to what changed since s053 and what s053 did not test.

## Step results

| Step | Time | Result | Note |
|---|---|---|---|
| 0 pull | 0.5 s | up to date, tree clean, no staged files from other desks | s053 F1 (pull-rule conflict) CLOSED by the 22:16 charter edit; F9 moot tonight |
| 1 STATUS | read | 23,663 B (73% of 32,550 B) | 6 B over s053; rotate trigger 75% = 24,413 B, 750 B away |
| 2 LAST_COMPLETION | read | 2,155 B | WILL_NEEDS line stale (G2) |
| 3 MEMORY | read | 10,856 B | correct and newest; NEXT SESSION is the action spine |
| 3a LESSONS | read | 11,427 B | 9 glued words (G4) |
| 4–5 boot.py | 4.8 s, rc 0 | 6 OPEN, 0 overdue, 2 non-OPEN (OTTO-10, OTTO-11); 5/5 fired rows acknowledged | F2/F3 fixes HOLD; new G1 |
| 5a corrections | 0.06 s, rc 0 | 0 NAMED unreceipted; 1 expired broadcast (INFO) | s053 F7a "still BLOCKING" wording no longer printed |
| 5b inbox census | 0.04 s, rc 0 | 3 top-level (NEXUS, PROME ×2), 0 WALTER | all three carried from s053 (G3) |
| read-cap | rc 0 | 5 whole reads under budget; charter 46,158 B (92% of 50,000) | WINTERKORN.md and its memory both 98% (owner notice) |

Total before any work: 4 desk reads 48.1 KB + charter 46.2 KB + root 21.3 KB = **115.6 KB**; the inbox drain adds 10.7 KB of packets and 27.9 KB of referenced reviews (ONE_LIST 9.0 KB, CATO 18.9 KB).

## Findings, ranked by cost of a miss

| # | Finding | Evidence | Fix (owner) |
|---|---|---|---|
| **G1** | **boot.py's default view hides every 🟡 catalyst row, including rows dated today or inside the IMMINENT window.** Hidden tonight: Hertz fleet-disposal watch dated **12/01 (0 days)**; EART 2026-5 pricing ~12/08 (5 trading days, inside IMMINENT); the **12/31 year-end resolve row for six predictions**; Tricolor §341 3/17/27. The keep-list keys on the 🔴/🟠 glyph; the July 25 fix made only RECENTLY FIRED glyph-blind. Same miss class as July 25, one section later. | `scripts/boot.py` L141–164; `catalyst_countdown.py` standalone prints 4 🟡 rows, boot shows 0 | Extend the section-sticky pass to IMMINENT (every row ≤5 trading days prints, any glyph); add one count line "🟡 rows in horizon: N (run --verbose)". (OTTO script; Will's go) |
| G2 | **Hand-off files disagreed on PROME's third charter read.** STATUS s053 pointer and LAST_COMPLETION WILL_NEEDS said "PROME owes the third read"; MEMORY (committed 25 s later) said DONE. In charter order a cold model meets "owes" twice before "done" once. Cause: s053's last commit touched MEMORY only. | commits `3c6f1df9f4` 22:21:13, `881224a26b` 22:21:38; PROME `93683ba78f` | **FIXED this session** (STATUS L7, LAST_COMPLETION L6). Lesson: a late fact goes to all three hand-off files in one commit |
| G3 | **The inbox drain has no size budget, so a boot can be unbounded.** WQ-802 A requires draining after the task; s053 closed with 3 undrained (landed mid-session). Draining them means ~38.6 KB of reading plus a disposition per ONE_LIST row, CATO-file read before any C row, an independent reader for B1/B2, and outbound packets to PROME: a work session, not a boot step. | census; MEMORY NEXT item 0 | Charter (next ordinary touch, with F4/F5): allow "drain started, N rows dispositioned, rest dated" as a valid boot outcome when the drain exceeds the session. (OTTO, Will-gated) |
| G4 | **LESSONS.md carries 9 glued words** (October14, since2018, for47, returned404, row10, closing7, CATO59…, October15/19), against root Output Canon. The charter was re-spaced in s052; LESSONS was not. | `grep` this session | Re-space only, no content change. (OTTO; Will-approved file, so on his go) |
| G5 | **Two tools take no flags safely.** `catalyst_countdown.py --help` runs the full countdown (the flag is ignored); `ledger_staleness.py --agent OTTO` fails, the agent is positional. `panel_10d.py` and `shelf_halt_monitor.py` already refuse unknown flags (s052). | this session | Add argument parsing to the countdown. (OTTO, low) |
| G6 | **Ledger and trade staleness still print no verdict at boot** (s053 F7d, open). Shown: only the "22 TSVs NOT scanned" caveat. Unquieted: PANEL_10D ok, SHELF/VX/VX_HISTORY FROZEN, nothing owed. | boot.py staleness steps | One-line verdict count. (OTTO script) |
| G7 | **Charter step 5 still tells the model to sort swept from unswept fired rows by hand**; the countdown now does it (s053 F2). Two statements of one job. | CLAUDE.md Startup step 5 | Point step 5 at the countdown's ACKNOWLEDGED list; fold into the F4/F5 charter touch. |
| G8 | **Price snapshot is 60% of boot time (2.9 of 4.8 s) for CVNA and ALLY**: Carvana is DORMANT (V5 = 1) and positions are off-repo. Low value per second, not wrong. | boot summary | Keep, or `--no-price` by default with prices fetched when a row needs one. (OTTO, Will's taste) |

## Fixes from s053, re-tested

| s053 item | State now |
|---|---|
| F1 pull-rule conflict | CLOSED (charter 22:16, PROME third read done) |
| F2 catalyst sweep noise | HOLDS: 5/5 acknowledged rows shown as one block; OTTO-36 shown "RESOLVED EARLY" |
| F3 boot.py footer | HOLDS: names 5a, 5b, step 6 |
| F4/F5 charter weight, numbering | OPEN, residue for next ordinary charter touch (charter now 46,158 B) |
| F6 MEMORY Verita how-tos | HOLDS: fenced as history |
| F7a corrections wording | Not printed tonight |
| F7d staleness verdict | OPEN (G6) |

## What works

One command gives prices, prediction due-dates, catalyst countdown, WINTERKORN cadence and staleness in under 5 s; 5a and 5b are single commands with clear rc. Read order ends on dated action items. The matrix arithmetic is reproducible. LAST_COMPLETION names skipped controls. The s053 fixes held on a cold re-run.
