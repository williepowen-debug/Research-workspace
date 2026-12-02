# Independent read: OTTO charter batch (AGENTS/OTTO/CLAUDE.md), 04f0367727^ to 10ee1e09d9

Reader: independent reviewer, read-only (git show / cat-file / diff / grep only). 2026-12-01.
Baseline 04f0367727^ (48,965 B, 567 lines). Result 10ee1e09d9 (43,759 B, 513 lines).
Line numbers below are in the result file unless marked "base".

## Verdicts

| Commit | Item | Verdict |
|---|---|---|
| 04f0367727 | 7, history moved, File Structure tree retired | CLEAN WITH RESIDUE (conservation exact; one descriptor with no boot-path home, see B1; dangling referents M1, M2, M3) |
| 8571215a7b | 8, inbox rule | NOT CLEAN (new rule can be read two ways that lead to different actions, B2; step 6 conflicts with the consumption spec, B1) |
| fac80fa681 | 9, root Git cites | CLEAN WITH RESIDUE (cites resolve; a desk-local pull stop was dropped, which the commit body discloses, M6; 1e path gap M7) |
| 6b29b4c87b | 13, OUTBOX retired, two Doc Ownership rows | CLEAN |
| 0f56162a00 | 15, re-spacing | CLEAN (whitespace-only, proven) |
| 10ee1e09d9 | v3.2 stamp and MAINTENANCE entry | CLEAN WITH RESIDUE (item-7 MAINTENANCE entry says "no rule changed / Boot-impact: none", M10) |

Counts: blocking 2, minor 10.

## Blocking findings

### B1. The board_log consumption duty left the boot path, and the inbox steps contradict the consumption spec (items 7 and 8 together)
- Claim: the retired tree held the charter's only statement that `board_log.tsv` is the "Inbox consumption log (one row per packet consumed)". No file OTTO reads at boot states it now. VERIFIED.
- Lines: base 510 `├── board_log.tsv       # Inbox consumption log (one row per packet consumed)` (now only in MAINTENANCE.md § 2026-12-01 charter history). Result line 122: `6. **Mark processed** — move signal file from `inbox/` to `inbox/processed/``.
- Commands: `git grep -n board_log 04f0367727^ -- AGENTS/OTTO/CLAUDE.md` gives 2 hits (397, 510). At 10ee1e09d9, grepping CLAUDE/STATUS/LAST_COMPLETION/MEMORY/LESSONS gives 1 hit each in CLAUDE.md line 386 (Hindenburg history) and in LAST_COMPLETION line 3 (a CHANGED list). Neither is an instruction.
- Canonical rule elsewhere, not a boot read for OTTO: `AGENTS/WALTER/design/BOARD_CONSUMPTION_SPEC.md` line 30: *"**consumed** | Recipient processed it: logged a disposition in its `board_log.tsv` **and** moved the handoff file to `inbox/WALTER/processed/`."* and §5 line 413: "one row per consumed signal".
- Why blocking: item 8 widens when the inbox gets processed, and the protocol's own step 6 defines "processed" as a file move to `inbox/processed/`. Under WALTER's spec, that is not "consumed": it has no board_log row, and WALTER cards live in `inbox/WALTER/`, which exists at 10ee1e09d9 alongside `inbox/processed`. Current practice still writes board_log rows: it was touched in s048 to s051 and 4a2febd14a. That is INFERRED from commit history. The habit now has no written home on OTTO's boot path.
- Proposed change: step 6 reads "Mark consumed: append one row to `board_log.tsv` (search it with `grep -F <signal_id>` first, per BOARD_CONSUMPTION_SPEC §5), then move the file to `inbox/WALTER/processed/` for WALTER cards or `inbox/processed/` for direct packets. A read-only instance does not mark consumed (spec §3.5.2)." This adds one sentence. It is a wording or rule addition, so the operator should treat it as such.

### B2. The new inbox rule can be read two ways
- Old (base 114 and 116, verbatim): `**INBOX:** Do NOT process on normal spawns. INBOX processing is a separate task — wait to be spawned specifically for it.` and heading `### INBOX Processing Protocol (when spawned for it)`.
- New (line 113, verbatim): `**INBOX:** Process the inbox when spawned for it or directed by Will or PROME; small news is logged whenever a card is read (step 3a below). *(Will, 2026-12-01 21:07 ET, "yes" to this wording; replaced "Do NOT process on normal spawns".)*`, with heading `### INBOX Processing Protocol`.
- Now allowed: an ordinary session (not spawned for the inbox) processes the inbox when Will or PROME directs it. Before, that was forbidden. VERIFIED.
- No longer forbidden, but not clearly allowed: processing on the desk's own initiative. The prohibition is gone and the new sentence lists triggers without saying "only". Reading A treats the list as the only triggers: undirected sessions leave cards alone. Reading B treats the list as triggers that make processing required, with the old ban lifted: a session may drain whenever it sees cards. The commit body says the rule now "matches practice" because "sessions did process it". MAINTENANCE Boot-impact says "inbox may be processed on a normal session **when directed**". These two records point to different readings. INFERRED.
- Second ambiguity: "small news is logged whenever a card is read (step 3a below)". Step 3a (line 119) fires "in the session a card, sweep or print arrives", which is wider than "a card is read". It also sits inside the Processing Protocol, so it is unclear whether a session that reads a card without processing it (reading A) still runs 3a. The sentence implies yes. Also, "step 3a" names two different steps in this file: Startup 3a is LESSONS.md (line 84) and Inbox 3a is the combination watch (line 119). "below" picks the right one, but only by position.
- Unclear trigger: is a WALTER card addressed `to: OTTO (ACTION)` a "direction"? The rule names only Will and PROME.
- Root agreement: root says "Read `AGENTS/<NAME>/inbox/` for incoming signals." No startup step reads or even lists the inbox (lines 74 to 108). Under reading A, an undirected session never looks. This gap is older than the batch, but the batch kept it. A coordinator-spawned drain is "spawned for it" and is covered. The text does not say the drain covers the whole inbox from every sender (PROME/CLAUDE.md dark-owner triage ①). It also does not say that a read-only instance must not mark items consumed. No conflict, just silence. INFERRED.
- Other places that still state or assume the old rule: none. `grep -niE 'inbox|process|drain'` over the result finds no residue of "do NOT process". VERIFIED. The footer (line 513) says "inbox rule changed", which is consistent.
- Proposed change (needs the operator's word, because it settles a rule's meaning): "**INBOX:** Process it when spawned for it, or when Will or PROME directs it; otherwise list the unconsumed count in the boot report and leave cards for a directed session [or: a session may also process it on its own initiative]. Step 3a (combination watch) applies to any card, sweep or print read in any session." Pick one reading.

## Minor findings

- **M1. Dead pointer, "the routing conflict below".** Line 467: *"Two were found on this desk the day the rule was written: the routing conflict below, and an unperimetered recovery trigger…"* The routing-conflict note was in How to Signal, base 328 to 329. That is above the Thresholds section, and item 7 moved it to MAINTENANCE. The pointer now resolves to nothing in the charter. It was already wrong in the base. VERIFIED. Change to "the routing conflict (MAINTENANCE.md § 2026-12-01 charter history)".
- **M2. Dangling referents in the Carvana block.** Line 434 *"the version of this line that stood until today was OVER-SCOPED"* and line 442 *"OTTO's restatement collapsed them, and that restatement is dead"* refer to the wording moved out at base 449. The pointer on line 438 covers the gap, and the perimeter rule (0.117% is a third-party whole-loan estimate, the ABS trusts pay 3.50%) still stands in lines 436 to 442. "until today" is also a stale relative date, older than the batch. VERIFIED.
- **M3. "one row per file or folder" overclaims.** Line 494: *"The Doc Ownership table above is the map: one row per file or folder"*. There are no rows for `STATUS_COLD.md`, `board_log.tsv`, `registry/`, `research/`, `sources/`, `inbox/` or `archive/`. All of these exist at 10ee1e09d9 (`git cat-file -t`). STATUS_COLD is still described in closeout step 1, registry in boot 5a, research/outputs in Research Convention. `board_log.tsv` (B1) and `sources/` lost their only charter description. VERIFIED. Change "one row per file or folder" to "the live files", or add the missing rows.
- **M4. A route sentence moved to MAINTENANCE.** The 7a rationale ended *"Objections route to NEXUS, which owns the schema — not PROME."* It is now only in MAINTENANCE.md on OTTO's side. It is not blocking because 7a still cites the NEXUS schema by path, and that file names itself owner-of-record (`NEXUS_BRIEF_SCHEMA.md` line 3, "OWNER — NEXUS" line 115). VERIFIED.
- **M5. Two conventions left the boot path, both currently satisfied.** (a) The header stamp note's rule that header and footer stamps must agree ("two stamps that disagree mean neither can be trusted"). At v3.2 they agree, VERIFIED. (b) The tree's `STATUS_COLD.md … (NOT a boot read; hot STATUS wins)` precedence. Root Data Hygiene "STATUS is canonical truth" covers it in substance. INFERRED.
- **M6. Item 9 relaxed a desk-local pull stop.** Base 75 to 76: *"Follow the pull protocol in root `CLAUDE.md` (do NOT pull if other agents have uncommitted work outside your dir)"*. That was stricter than root, whose `GIT_WORKTREE_PROCEDURES.md` "Before pulling" step 2 says *"The dirty-owner stop is Git's own refusal"*. The new text defers to root, which is correct. The body says "No new rule", yet a desk-local behaviour did change toward root. The body discloses it ("Git's own refusal is the stop"). Record as residue, not a defect. VERIFIED.
- **M7. The 1e claim check would skip OTTO's catalyst feed.** Root 1e (GIT_WORKTREE_PROCEDURES line 28) lists `AGENTS/<YOU>/workbook/CATALYSTS.tsv … (omit paths you lack)`. OTTO's feed is `docket/CATALYSTS.tsv`, so the literal recipe drops it. Item 9 makes this step part of OTTO's closeout. Proposed: step 8 adds "(1e: pass `AGENTS/OTTO/docket/CATALYSTS.tsv`)". INFERRED that this matters, since it depends on claim_check scope, which I did not run.
- **M8. "MEMORY.md FOLLOW-UP" has no target.** Line 209 says *"If a push was deferred/aborted, note it in MEMORY.md FOLLOW-UP."* MEMORY.md at 10ee1e09d9 has no FOLLOW-UP section: its headings are Desk boundaries, Reading traps, Tooling, LAST SESSION, SESSION BEFORE, NEXT SESSION. FOLLOW-UP is a LAST_COMPLETION field (line 184). The problem is older than the batch, but item 9 rewrote this line and kept it. VERIFIED. Change to "LAST_COMPLETION.md FOLLOW-UP" or "MEMORY.md NEXT SESSION".
- **M9. Step 6's inbox path.** Folded into B1. Step 6 names `inbox/processed/` only, while WALTER cards use `inbox/WALTER/processed/`. VERIFIED by `git ls-tree`.
- **M10. The MAINTENANCE item-7 entry slightly overclaims.** *"the blocks below left `CLAUDE.md` byte-for-byte … no rule changed. **Boot-impact:** none."* The bytes did move exactly. But B1's consumption descriptor and M4's route sentence left the boot path, so "Boot-impact: none" is not quite true. "File Structure tree (was lines 503-550)": 503 is the heading, which stayed in the charter. The 10ee1e09d9 entry claims no verification ("PROME ran two independent reads", and both files exist: `PROME/reports/2026-12-01_otto-tuneup/{CODE_READ,MOVES_READ}.md`). Its Lessons line is accurate and fits M1. VERIFIED.

## Checks requested

1. **Item 7 conservation.** I listed the 62 removed lines (`git diff -U0`) and matched each with `grep -Fx` against MAINTENANCE.md at 04f0367727. 60 match exactly as whole lines. The other 2 are the step-7a lines, whose removed parentheticals I checked as exact substrings: the rationale (358 chars) and the pre-s048 text (260 chars) are both present verbatim (python `in`). Nothing removed is missing. VERIFIED. Rules found in the removed blocks: B1, M4, M5(a), M5(b). The rest is history, and its operative rules still stand in the charter: carve-out ① commit (lines 218 to 221), route via WALTER (line 320), Carvana perimeter (lines 436 to 442). Tree annotations checked against the result: STATUS byte cap (258 ✓), TRADE FROZEN (281 ✓), STALE_PUNCHLIST re-audit (283 ✓), PREDICTIONS 9-col (263, 358 ✓), CATALYSTS_ARCHIVE not a boot read (276 ✓), WINTERKORN cadence (277, 328 ✓), WINTERKORN_MEMORY_ARCHIVE not a read (278 ✓), ML append-only (265 ✓), VX/FLOW FROZEN (266, 268 ✓), severity_divergence "quarterly" (STATUS.md line 110 ✓), board_log (✗, B1), STATUS_COLD "hot STATUS wins" (✗, M5b).
2. **Item 8:** see B2. Old and new text are quoted there. There is no residual statement of the old rule.
3. **Item 9.** Root "Before pulling" exists (root CLAUDE.md and GIT_WORKTREE_PROCEDURES line 16). "§ At session end" steps 1b orphan, 1c consumer, 1c-bis ledger nudge, 1d memory index, 1e claim and step 3 all exist under those names and numbers (lines 23 to 29). VERIFIED. The only own-words pull text left is `git pull --rebase` in boot 0 (line 74), which is root's form. There is no plain `git pull`, no `--autostash` (step 3 is cited and its overlap check is named first), no force (the text says "never force" / "NEVER force"), and no `git add -A` or `git add .`. VERIFIED. Desk-local steps lost: none. "note it in MEMORY.md FOLLOW-UP" survives (M8). The dropped "do NOT pull if…" line is covered in M6.
4. **Item 13.** `workbook/HOLMAN_MONTHLY.tsv` exists as a blob, and its line 1 carries `Last real data refresh: 2026-11-06` as the row claims. `thesis/THESIS_HISTORY.md` exists as a blob. Creating commits 5dd03faffc and e0dd4f1b61 exist. `archive/OUTBOX_deprecated.md` is a 100% rename (`git show -M --summary`). Line 121 is the only other OUTBOX mention, and it says retired. Outside AGENTS/OTTO/archive, the only references to `AGENTS/OTTO/OUTBOX.md` are a dated research inventory and a processed PROME packet, both history. VERIFIED.
5. **Item 15.** With all whitespace stripped, 6b29b4c87b and 0f56162a00 have the same md5 (1a434c424d5dfd1844f59acb006a40b6) and the same 37,020 non-space characters. The word-diff shows only inserted spaces, for example `FROZEN2026-07-04` → `FROZEN 2026-07-04` and `boot3a` → `boot 3a`. No punctuation changed. A grep for remaining glued month-digit and FROZEN-digit patterns in the result finds 0. VERIFIED.
6. **Stamp.** The header (line 3) and footer (line 513) both read v3.2, 2026-12-01, s052, and both list items 7, 8, 9, 13 and 15. The footer's "inbox rule changed; no threshold or routing authority changed" is accurate. On the MAINTENANCE entry, see M10. VERIFIED.
7. **Whole file.** `git cat-file -s 10ee1e09d9:AGENTS/OTTO/CLAUDE.md` = 43,759 B, under the 50,000 B ceiling. Per commit: 42,738 (matches the claim) / 42,831 / 42,988 / 43,521 / 43,549 / 43,759. Every file-path pointer in the result resolves (13 checked by `git cat-file -t`), including the `MAINTENANCE.md § 2026-12-01 charter history` heading, which occurs exactly once. Dead positional pointer: M1. Step numbering: boot runs 0 to 6 with 3a and 5a; inbox runs 1 to 6 with 3a; closeout runs 1, 1a, 1b, 2 to 7, 7a, 7b, 8. There are no gaps or duplicates within any list. "3a" is reused across lists (B2). The read/write pairing note (lines 131 to 133) still matches. Internal contradiction: line 494's "one row per file or folder" against the table (M3). No rule contradicts another.
   **Stale shelf line.** Base 530 `shelf_halt_monitor.py   # OTTO-07 shelf-halt probe → workbook/SHELF_ACTIVITY.tsv` (and base 543 "event-driven") were removed with the tree, so the batch fixed them in the charter by retiring the tree. The text survives only in MAINTENANCE as dated history. The scripts row (line 275) makes no write claim. The SHELF_ACTIVITY row (line 273) says FROZEN, which is consistent with `shelf_halt_monitor.py` lines 47 to 48 ("--write refuses any file whose first line is a FROZEN banner"). VERIFIED.

## My own checks (beyond the brief)
- A1. Strict whole-line conservation (`grep -Fx`, not substring) plus a substring proof for the two split lines. Clean.
- A2. Whether MAINTENANCE.md is a boot read. Charter lines 136 to 138 say "CHANGELOG/MAINTENANCE are reference-only", and boot steps 0 to 6 don't list it. This confirms the blocking criterion applies. VERIFIED.
- A3. Cross-checked the inbox protocol against WALTER's BOARD_CONSUMPTION_SPEC definition of "consumed". This produced B1 and M9.
- A4. Grepped OTTO's boot-read set (STATUS, LAST_COMPLETION, MEMORY, LESSONS at 10ee1e09d9) for each rule-bearing phrase from the removed blocks.
- A5. Checked that each new Doc Ownership row's factual claim holds at the artifact (the HOLMAN header line). Also checked that root step 1e's path template fits OTTO's layout, which produced M7.
- A6. Checked that the existing MEMORY.md section the closeout points at actually exists (M8).

## Not checked
- Whether the operator's "yes" at 21:07 ET covers the exact item-8 wording. I did not open OTTO's window record or the DAEDALUS changelist or dispositions. UNKNOWN.
- Whether OTTO's s048 to s051 inbox drains were directed or self-initiated, which decides what "practice" means in B2. UNKNOWN.
- PROME's two reads (`PROME/reports/2026-12-01_otto-tuneup/`): content not read.
- Whether `ledger_staleness.py` discovers HOLMAN_MONTHLY.tsv by default (OTTO has no `workbook/LEDGER_GLOB`). I saw the default-glob help text but did not run it. INFERRED covered.
- I did not run claim_check.py, read_cap_check.py or any script. MAINTENANCE.md's own byte size and read status were not checked, beyond the fact that it is not a boot read.

---

# Result read of ef08c2771b

Scope: `git show ef08c2771b -- AGENTS/OTTO/CLAUDE.md` and the charter at that commit, read-only. The parent is f3072fc1f4, and CLAUDE.md is identical between 10ee1e09d9 and f3072fc1f4 (`git diff --stat` is empty). The applied text matches option A in `research/2026-12-01_tuneup/CHARTER_DRAFT_WQ802.md` at f3072fc1f4 word for word, including B1 and m1 to m4. VERIFIED.

## Verdicts
- **B2: NOT FIXED (narrowed).** The trigger can now be read only one way: every session drains. The completion half can still be read two ways, and nothing at closeout carries it (R2 below).
- **B1: NOT FIXED (half fixed).** The board_log row is back on the boot path and the columns match. Step 6 still sends every file to `inbox/processed/`, which is wrong for the WALTER lane (R3).
- **New blocking: the restored pull stop conflicts with root (R4).**
- Pointer fixes m1 and m2: FIXED. The m3 sentence is improved but still over-claims (minor).

## (1) B2: who must do what
| Session | What the text requires |
|---|---|
| Opened by the operator, no task | Full startup sequence. At step 5b: run the census on both lanes, name the count and senders in the report, process every packet per the protocol. The drain happens before step 6, the report. |
| Spawned by the coordinator for a named task | The specific-task shortcut applies: STATUS.md, then the task, then step 5b (list and drain), and the hand-off names anything left undrained. |
| Spawned with no task | Same as the operator-opened session ("whoever opened the session"). |

How the three texts compare:
- INBOX paragraph (line 115): "At every startup, whoever opened the session, list both lanes … (boot step 5b), and process every packet in both … a session opened for a specific task does that task first, then drains the inbox, and its hand-off names any packet it left undrained."
- Step 5b (line 105): "list both lanes … name the count and senders in the report; process each packet … after the session's task if it has one."
- Shortcut (lines 110 to 111): "go direct after step 1 (load STATUS.md) and skip the rest of the sweep for now; the inbox drain (step 5b) still runs after the task, and the hand-off names any packet left undrained."

They agree on drain-after-task. They do not agree exactly on two points:

- **R1 (minor), when a task session lists.** The INBOX paragraph says the listing happens "At every startup". Step 5b defers only the processing ("process … after the session's task") and keeps the listing in the report. The shortcut defers all of step 5b, listing included ("skip the rest of the sweep for now"). So a task session either reports the inbox count at boot or only after the task, depending on which text it follows. Nobody skips the listing entirely: it happens after the task at the latest. VERIFIED (text). Fix: in the shortcut, write "the inbox listing (step 5b) still runs now; the drain runs after the task".
- **R2 (BLOCKING), "names any packet it left undrained".** The clause gives no condition. Reading A: draining is mandatory, and naming is only for packets the session could not reach before it ended. Reading B: naming discharges the duty, so a task session may leave packets on purpose. These lead to different actions, and Will's ruling ("drain the whole inbox") supports only A.
- The Closing Protocol, which runs "at EVERY session end", has no inbox step. Step 6 lists the LAST_COMPLETION fields (STATUS / CHANGED / RESULT / GAPS / WILL_NEEDS / FOLLOW-UP) and says nothing about undrained packets. So a long task that goes straight to closeout meets no reminder to drain or to write the hand-off line. The duty lives only in text the session read at boot. "After the task" can therefore end with neither the drain nor the line. VERIFIED (grep: no inbox or drain mention in lines 129 to 223).
- Fix: in the INBOX paragraph, "…names any packet it could not drain before the session ended". At the top of closeout step 6: "If the inbox census is not zero, finish the drain now, or list each undrained packet under FOLLOW-UP."
- **R5 (minor), read-only spawned instances.** "whoever opened the session … process every packet" makes no exception for a read-only spawned instance. Under BOARD_CONSUMPTION_SPEC §3.5.2, such an instance "MUST NOT move it to `processed/`", and PROME's charter repeats this for its read-only pre-fetch spawns. Fix: add "(a read-only spawned instance lists but does not mark consumed, spec §3.5.2)".
- **R6 (minor), relative path.** The census command in step 5b and the INBOX paragraph is the relative `python3 PROME/tools/inbox_census.py OTTO`. The tool's usage line says "(repo-root or PROME/ cwd both fine)", and root's launch example is `cd AGENTS/<NAME> && claude`, so the command fails from OTTO's own folder. Every other command in the charter uses `"$(git rev-parse --show-toplevel)/…"`. INFERRED (not run).

## (2) B1
- On the boot-read path: yes. Step 6 (line 123) reads "write one row per packet to `board_log.tsv` (timestamp, signal id, disposition, source, notes), then move … A packet is consumed only when both are done". There is also a new Doc Ownership row (line 283). VERIFIED.
- Columns: the actual header is `timestamp_read	signal_id	disposition	source	notes` (`git show ef08c2771b:AGENTS/OTTO/board_log.tsv | head -1`). All five match in order. "timestamp" is short for `timestamp_read` (minor naming only).
- **R3 (BLOCKING), wrong lane.** Step 6 says "move the file from `inbox/` to `inbox/processed/`". Spec §1 (lines 22 to 34) defines consumed as "logged a disposition in its `board_log.tsv` **and** moved the handoff file to `inbox/WALTER/processed/`". Step 5b now makes the desk drain the `inbox/WALTER/` lane explicitly. A WALTER card handled by the letter of step 6 lands in the wrong folder and does not meet the definition step 6 itself cites. Practice follows the spec: at ef08c2771b, `inbox/WALTER/processed/` holds 67 files, against 3 `SIG-W` files in `inbox/processed/`. VERIFIED. Fix: "then move it to the `processed/` folder of its own lane (`inbox/WALTER/processed/` for WALTER cards, `inbox/processed/` for direct packets)".

## (3) Pull stop (R4, BLOCKING)
- Text (line 75): "Do NOT pull if other desks have uncommitted work outside `AGENTS/OTTO/`. **If the pull is blocked or skipped, proceed on local state and note it in the boot report**".
- Root says "Pull at session start" (CLAUDE.md line 74). `GIT_WORKTREE_PROCEDURES.md` § Before pulling, step 2, says "**The dirty-owner stop is Git's own refusal.** … If the blocking files are another agent's: STOP; … continue on your current checkout, `git fetch origin` and read from `origin/master`; pull again after they commit."
- OTTO's clause skips the pull whenever any other desk has dirty files, whether or not Git would refuse. On a shared tree with live sessions that is the usual state, so the clause turns a root "pull at session start" into a routine skip. It is more than stricter: it overrides a root requirement in the common case. INFERRED that the tree is usually dirty; it was clean at the start of this review.
- When skipped, the text says only "proceed on local state". It loses root's fetch-and-read-`origin/master` route and its "pull again after they commit", so the desk boots on stale repo state with no retry.
- It is also unclear whether the stop applies to closeout. Root session-end step 3 non-ff recovery is itself a `git pull --rebase --autostash`, and the stop sits only in boot step 0, so it reads as boot-scoped. That is not stated.
- This was the pre-batch baseline's rule (base lines 75 to 76), restored. The conflict is old, not new. Whether Will's "Okay A" covered m4 is UNKNOWN: the draft listed the minors as "same edit", and its header now says "with B1 and m1 to m4".
- Fix: drop the clause, or replace it with "When Git refuses because of another desk's files: do not stash or commit them; `git fetch origin`, read `origin/master`, and retry after they commit (root Before pulling, step 2)."

## (4) Pointer fixes
- m1 (line 470): "the routing conflict (now in `MAINTENANCE.md` § 2026-12-01 charter history)". It resolves: the heading occurs once and holds the How-to-Signal correction note. True. VERIFIED.
- m2 (line 210): "LAST_COMPLETION.md FOLLOW-UP". `LAST_COMPLETION.md` line 7 starts `FOLLOW-UP:`, and closeout step 6 names the field. Resolves. VERIFIED.
- m3 (line 497): "one row per file with an owner role …; the folders `research/`, `sources/`, `inbox/`, `archive/` and `registry/` hold dated records and have no row." This is better but not fully true. `outbox/` is a folder with no row and is not named. `workbook/PANEL_10D_SCHEMA.md` and the six `workbook/STATUS_archive_2026*.md` files have no row and sit outside the named folders. `scripts/` is a folder that does have a row. `registry/corrections_receipts.tsv` is a live receipts ledger, not a dated record. Minor. Fix: "…have no row, nor do `outbox/`, `workbook/PANEL_10D_SCHEMA.md` and the `workbook/STATUS_archive_*` snapshots".
- STATUS_COLD row (line 260): "not a boot read; hot STATUS wins". This restores my earlier M5(b). VERIFIED.

## (5) Every CLAUDE.md line that changed
The full diff has 11 hunks. Line 3 (header stamp), boot step 0, new 5b, the shortcut, the INBOX paragraph, inbox step 6, closeout step 8 FOLLOW-UP, the +STATUS_COLD row, the +board_log row, the Thresholds pointer and the File Structure sentence. All are declared items plus the header stamp. Nothing undeclared changed in the charter. VERIFIED. Outside the charter, the same commit changed the MAINTENANCE.md entry (+4 lines) and the CHARTER_DRAFT_WQ802.md title line ("NOT APPLIED" became "option A APPLIED … with B1 and m1 to m4").
- **R7 (minor), stamps disagree.** The header was updated to name WQ-802 A. The footer (line 516) was not: it still reads "items 7, 8, 9, 13 and 15 on Will's word; inbox rule changed". The version is v3.2 in both, but the two summaries now differ.

## (6) Size
`git cat-file -s ef08c2771b:AGENTS/OTTO/CLAUDE.md` = 45,407 B, which matches the commit message and is 4,593 B under the 50,000 B ceiling. VERIFIED.

## Not checked (this round)
I did not run inbox_census.py or any WALTER consumption tool against the lane question. I did not check whether Will's "Okay A" covered m1 to m4, so that is UNKNOWN; I did not open OTTO's window record. The MAINTENANCE entry was only skimmed (its first 700 characters): it makes no claim to verification in the part read.
