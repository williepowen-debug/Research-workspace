# DAEDALUS self-review of process and architecture — 2026-12-09

**Written:** 2026-12-09 19:59 ET (`date`), DAEDALUS, Will's window (laptop, hostname WilliePOwen; Claude Code, Fable 5.2). Will's ask 19:57 ET: "look at your own processes and architecture ... report back to me your findings and suggestions."

**Limits.** A solo self-read of about fifteen minutes, not independently read. Counts are measured today at the files named. I did not read each sweep playbook or script whole. "Outside consumers" is a grep for the name in root docs, `PROME/*.md`, `PROME/tools`, `scripts/` and every desk charter; a file can be used without being named there. Nothing was changed by this review.

## Measures (all 2026-12-09)

| Measure | Value | Source |
|---|---|---|
| Boot reading before any work | 143,077 B in 10 files, plus inbox and HANDOFF (20,746 B) | `wc -c` |
| Desk size | 31 MB; `runs/` 659 files 14 MB; `inbox/` 502 files; `profiles/` 148 files 2.7 MB | `du`, `git ls-files` |
| Commits in my directory, 11/10 to 12/09 | 255 on 19 of 30 days (98 on 12/02) | `git log` |
| Gate runs on record | 60 boot, 142 closeout, 60 verify | `runs/GATE_LOG.tsv` |
| Closeout gate results | rc 0: 81 · rc 1 (blocking): 7 · rc 2 (something unknown): 54 | same |
| Recurring items in `sweeps/REGISTRY.tsv` | 15 active, 2 retired; about 275 scheduled runs a year at the stated cadences | registry, my arithmetic |
| Lessons | 198 rows, 411,181 B; 11 in the boot index; by month: Jun 30, Jul 45, Aug 63, Sep 49, Oct 4, Nov 1, Dec 7 | `PATTERNS.tsv` |
| Outside consumers | `profiles/` 0 · `SURFACES.tsv` 0 · `CHECKS.tsv` 1 · `PATTERNS.tsv` 2 · `FLEET_DIRECTORY.md` 4 · `FLEET_MAP.tsv` 8 · `STRICT_TEXT` 10 · `READ_CAP.md` 11 · `STATE_VOCABULARY` 15 · `CHECK_STANDARD` 31 | grep, scope above |
| STATUS | 22,586 B after today's rotation; 48 table rows, 9 or more finished with nothing owed; 11 phrases of the kind "solo", "not independently read", "bounded reader depth", "NOT RUN" | `STATUS.md` |
| HANDOFF | 17 stacked continuation blocks; `OPERATIONS.md:98` says it "holds one current continuation" | `HANDOFF.md` |
| Tests | 193 test functions; first suite OK in 0.7 s | unittest |

## Findings

| # | Finding | Evidence | Suggestion | Whose word |
|---|---|---|---|---|
| 1 | Closeout is the heaviest and least reliable part of my process. | 142 closeout gate runs for 60 boots (2.4 per session); 38 percent ended "something unknown"; charter step 9 is the densest text I own; two closeouts (12/02, 12/05) left a log row that blocked other desks' pulls, and the fix added a second commit and a second push. | The post-push verify prints its receipt and stops writing to the tracked log; the second commit and push go away. Then cut step 9 to the steps that have ever fired. | Will (charter and script behaviour) |
| 2 | The standing sweep load is sized for an always-on desk. My charter says on-demand. | 15 active recurring items, about 275 runs a year, about 5 a week; I was active 19 of the last 30 days. Five 21-day "queues" already use the Production Review playbook. Prose-remedy census #3 read 171 lines and no remedy warranted a build. | Fold the five queues into the Production Review (one clock). Run the prose-remedy census on demand only (my 11/25 idea, on PROME's list, not ruled). Then decide whether the charter line or the load is the true one. | Will |
| 3 | I maintain registers nobody else reads. | `profiles/` (0 outside consumers; 34 bodies refreshed by eight Opus readers on 12/02), `SURFACES.tsv` (0; 12 of 13 rows were stale at its last check), `CHECKS.tsv` (1; 89 KB). The standards in `BLUEPRINTS/` are widely cited and the directory is read. | Profiles refresh only when I am about to work that desk, never on a clock. Freeze `SURFACES.tsv` with a banner or fold its 13 rows into `CHECKS.tsv`'s header. Keep `CHECKS.tsv` only if PROME says it uses it. | Will; PROME for the consumer question |
| 4 | Reading lessons at boot does not stop the error; a check at the moment of action does. | Today I stamped three times 6 to 8 minutes ahead of the clock. That is PAT-188, held in my boot index, read 15 minutes earlier. The commit-time stamp check caught it. I also wrote "desktop" without running `hostname`. | No new rule. When a lesson recurs, move it into an existing check or drop it. The stamp check could refuse instead of warn. | Will (shared hook) |
| 5 | Most of my output is checked only by me, and I grade 46 agents including myself. | 11 self-declared limits in STATUS; my own map row lists four items "not independently read"; Production Review step 3c has not run since 11/18 (the tool held 6.8 GB). Grades do move down (BRENT, OTTO L5 to L4 on 12/02), so the map is not only inflating. | One outside read a month of a small sample of my grades and one of my builds (CATO or RAV, Will-driven), or an explicit decision that solo-and-labelled is acceptable. Fix or strike step 3c. | Will |
| 6 | My state pages carry history and I pay for it every session. | Today's boot write-back needed a rotation of both pages before I could add four lines. STATUS's judgment line is one 2,900-character paragraph covering two weeks. HANDOFF repeats STATUS's OPEN line. | HANDOFF holds one block and the rest goes to the archive at each closeout, or HANDOFF is retired into STATUS's BOTTOM LINE. A finished row with nothing owed leaves STATUS at the closeout that finishes it. | Mine (own files); done at your say-so |
| 7 | Small drift. | `OPERATIONS.md` FILES table omits `registry/`, `reports/`, `scorecards/`, `tests/`, `workbook/`, `reference/`; `MATURITY_MAP.md` and `HARNESS_AUDIT_2026-07-07.md` sit at the top level, past 60 days. | Fix at the next doc-retirement pass. | Mine |

## What works and should stay

- The gate reports UNKNOWN and DUE as themselves; rc 0 never claims the work is whole.
- Path-scoped commits: no commit of mine has swept another desk's staged files on record in the last 30 days of session records.
- The four standards (`CHECK_STANDARD`, `STATE_VOCABULARY`, `READ_CAP`, `STRICT_TEXT`) are the part of my output the fleet demonstrably uses.
- Every session record names my errors.

## Earlier rulings on the same ground

| Ruling | Bearing |
|---|---|
| Will 2026-10-31 15:18 ET, "limit our excess amount of checkers and rules" | Every suggestion above removes or merges; none adds a checker. |
| WQ-678 B (2026-11-12) | Trimmed the charter; step 9 has grown since. |
| WQ-654 A (2026-11-07) | Retired the separate profile-refresh queue; whole refreshes still ran inside Production Review 11. |
| Backlog prune (Will 2026-11-12 12:28 ET) | 16 carry lines closed; same method would apply to finding 6. |
| Ideas list 2026-11-25 and 2026-12-02 | Prose-remedy on demand, and the DECLARED FLAT recogniser: both "for discussion; not approved". |

## Addendum — CATO's review of this report (Will pasted it 20:13 ET 2026-12-09; CATO commit 1d2f8f9262, not read at the file by DAEDALUS)

CATO's review was informed by this report, so it is not the blind counterpart of `UPGRADE_PROTOCOL.md:74` (rule 1). Checked by DAEDALUS at the files:

| CATO's point | Checked at | Result |
|---|---|---|
| Only the legacy post-push `verify` writes the tracked log row; `candidate-verify --delivery` does not; the charter says both do | `scripts/daedalus_gate.py:707-714` (no log write), `:1451-1454` and `:773-780` (legacy path logs); `CLAUDE.md` step 9 | TRUE by code read, not run. My charter sentence of 12/08 is wrong for `--delivery`. Finding 1's remedy narrows to the legacy path plus the sentence. |
| "Keep only steps that have ever fired" should be rejected | n/a | ACCEPTED. Withdrawn. |
| 38 percent UNKNOWN is disclosed uncertainty, not failure | `runs/GATE_LOG.tsv` | ACCEPTED. The count stands; "least reliable" overstated it. |
| Folding 21-day queues into a 14-day review raises their frequency by half unless something is subtracted | `sweeps/REGISTRY.tsv` | ACCEPTED. I named no subtraction; I have not read the playbooks whole. |
| About 275 a year counts scheduled checks, not sessions or time | my arithmetic | ACCEPTED. No time cost was measured; my "largest standing cost" ranking is withdrawn. |
| Profiles and `CHECKS.tsv` have inside uses; WQ-654 A retained profile clocks | `sweeps/PRODUCTION_REVIEW.md:26`, `UPGRADE_PROTOCOL.md`, `sweeps/FALSIFICATION_SWEEP.md` | TRUE. "Refresh on use" would be a deliberate change to WQ-654 A. Zero outside readers was weak evidence. |
| Existing rules already cover outside reads and reject a standing reviewer cadence | `UPGRADE_PROTOCOL.md:74-79` (rules 1, 3, 4, 4a) | TRUE. My monthly-review suggestion contradicted my own rules 1 and 3, and I offered it without checking them. Withdrawn. The open question is whether rules 1 and 4 are being followed. |
| The newest handoff block points to earlier blocks for open obligations | `HANDOFF.md` item 4 | TRUE. Reconcile before archiving. |
| One timestamp incident does not show lessons fail in general | this session | ACCEPTED. Narrowed to that mistake; the "refuse instead of warn" suggestion is withdrawn pending a false-positive count. |
