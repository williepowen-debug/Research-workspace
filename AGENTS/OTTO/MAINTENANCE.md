# OTTO Maintenance Log

Reverse-chronological log of **structural** changes to OTTO's docs, folders, scripts, and
SPAWN/closeout protocol. Each entry: **Trigger / What changed / Files touched / Boot-impact /
Lessons**. Answers *"why is OTTO organized this way?"*

**Distinct from:**
- `CHANGELOG.md` — **analytical** changes (thesis/POV pivots, conviction shifts, prediction moves).
- `STALE_PUNCHLIST.md` — **forward** to-do (what's stale, needs fixing).

This log is the **structural** record (what infra/protocol changed and why). The CLAUDE.md version
stamp is the one-line index; the full entry lives here. Log material structural changes only — not
routine content edits. Archive to `archive/` if it grows past ~300 lines (SAM cautionary tale: 635).

---


### 2026-12-17 — s066: the panel reader's second-read batch, the pool factor, and STATUS's lead line

**Trigger:** PROME's packet of 12/16 (second independent read, HOLDS WITH LIMITS; DOCKET line 1677); CATO's C8, accepted 12/01.
**What changed:** `panel_10d.py` matches a row only with its own line number on both sides of the label, and accepts after a figure only the text listed per issuer in `NEXT`; bytes are decoded without dropping any; replaced figures on INVALID rows are listed; the pool factor is used as printed. The acceptance runner and the negative scan in `research/2026-12-16_sign-repair/` were extended in place. STATUS leads with three separate assessments in place of the matrix total.
**Files touched:** scripts/panel_10d.py, workbook/PANEL_10D.tsv, PANEL_10D_SCHEMA.md, research/2026-12-16_sign-repair/ (runner, scan, README), research/2026-12-17_reader-batch/, STATUS, NEXUS_BRIEF.
**Boot-impact:** none. A new label or heading at an issuer now gives a named blank and exit code 3 sooner than before; fix `NEXT` or the label by hand after reading the exhibit.
**Lessons:** LESSONS, last row.

### 2026-12-16 s065 — `panel_10d.py`: a figure is read only from its own cell (PROME D:L1677, independent read of the s064 repair)

**Trigger:** the reader refuted the s064 sign check (findings 1 to 3) and showed four gaps in what a run reports. **What changed:** the forward-searching patterns and the sign list are replaced by whole label + one line reference + a plain positive figure directly after; per-metric ceilings as a backstop; the delinquency buckets and their fallback removed; every print of a row must agree; a blank always has a named miss; same-day filings from two agents are never ordered by guess; changed, blanked, kept, partial and INVALID rows are all listed; exit codes 0, 2 and **3** (listed; was 1, which is also Python's crash code). `--selftest` 63 → 95. **Files touched:** `scripts/panel_10d.py`, `workbook/PANEL_10D_SCHEMA.md`, `research/2026-12-16_sign-repair/` (the 168 exhibits, the offline run); the ledger is byte-identical. **Boot-impact:** none. The selftest reads `research/2026-12-16_sign-repair/exhibits_168.tar.xz`: do not archive it. **Lessons:** LESSONS, last row.

### 2026-12-15 s064 — `panel_10d.py`: rounding, signs, and a worse re-read (PROME D:L1677, CATO RC15-6 residue)

**Trigger:** CATO's independent read of the s063 repair left two limits. **What changed:** the 0.0051 tolerance is replaced by exact two-decimal rounding; a value printed as a negative is refused on every field of all three issuers; `merge()` keeps the earlier row when the same filing comes back with a figure missing, lists it, and an amendment's blank stands unfilled; new flag `--accept-blanks`; the run now ends with code 1 when a filing was not read, came back worse, or blanked a figure (it was 0). `--selftest` 43 → 63. Conditions written first: `research/2026-12-15_santander-loss-reader/ACCEPTANCE_2.md`. **Files touched:** `scripts/panel_10d.py`, `workbook/PANEL_10D_SCHEMA.md`; the ledger is byte-identical. **Boot-impact:** none. **Lessons:** the overwrite hole was patched once on 8/27 for an all-blank read only; a partial blank passed through it for three and a half months.

### 2026-12-15 s063 — `panel_10d.py` Santander loss reader repaired (PROME D:L1675, CATO RC15-6)

**Trigger:** CATO found the reader takes the opening cumulative loss. **What changed:** the "(end of period)" qualifier is part of the label; the issuer's printed ratio is read and must agree with closing dollars / original pool, else the cell is EMPTY with a named miss; a label carrying two values is refused; the live positive control went from one Exeter exhibit to three (two Santander, one per line-number layout); `--selftest` went from 12 to 43 checks, 15 saved exhibits included. Acceptance conditions written first: `research/2026-12-15_santander-loss-reader/ACCEPTANCE.md`. **Files touched:** `scripts/panel_10d.py`, `workbook/PANEL_10D.tsv` (57 rows through the writer), `workbook/PANEL_10D_SCHEMA.md`. **Boot-impact:** none. The selftest reads `research/2026-10-19_quickwins/sources/SDART_*` and `research/2026-12-15_10d-november/raw/SDART_*`: do not archive them. **Lessons:** the control tested one shelf and was reported as if it covered the panel.

### 2026-12-11 s060 — WINTERKORN.md rotated under the read budget; Verita instructions corrected (PROME D:L76 brief item 4, due by 12/14)

**Trigger:** `read_cap_check.py` owner notice: `docket/WINTERKORN.md` at 31,750 B, 98% of the 32,550 B budget (read whole by every WINTERKORN spawn). **What changed:** § BASELINE AUDIT (8,909 B) moved verbatim to the new `docket/WINTERKORN_BASELINE_AUDIT.md`, which WINTERKORN reads whole when job step 2a fires and consults (its table) for date sources at steps 2 and 5. § CALIBRATION HINTS (2,457 B) moved verbatim to the new `docket/WINTERKORN_HISTORY.md` (not a read): its own heading names WINTERKORN_MEMORY § CALIBRATION as the live version, and each of its rules also stands in the spec or OTTO's charter. Pointers replaced the moved text; no remaining sentence was reworded or shortened. **Correction, separate from the move:** the baseline table's Tricolor Ch.7 cell and job step 5 still told WINTERKORN to POST to veritaglobal.net, stopped for this box since 12/01. Both now say never contact it and name the legitimate routes; the superseded wording is kept verbatim in WINTERKORN_HISTORY.md. The 12/07 spawn brief had already withheld those lines. **Files:** `docket/WINTERKORN.md` (31,750 → 21,145 B, 65%), `docket/WINTERKORN_BASELINE_AUDIT.md`, `docket/WINTERKORN_HISTORY.md`. **Boot impact:** none for OTTO. WINTERKORN reads one more file when it audits or verifies a date. **Lesson:** a sub-agent spec that holds its own rotating history sooner or later hits the cap. Keep history in a history file from the start.

### 2026-12-04 s056 — DOCKET line 1365 items (3) and (4) decided (owner decisions, no rule's meaning moved)

**Trigger:** PROME's due-row wake on DOCKET line 1365 (ONE_LIST D1, D2, D3; MOVES_READ M6). **What changed:** decisions only, in `research/2026-12-04_row-items/DECISIONS.md`: (3a) `docket/CATALYSTS.tsv` (101,581 B) falls under the root read cap, 32,550 B, because WINTERKORN reads it whole; met by the existing 30-day archive rule plus moving superseded `notes` history into archive rows verbatim; until then WINTERKORN briefs read it in pages; under the cap by 2026-12-31. (3b) the 8/14 'field-count every TSV' prose rule is not revived: the parsed ledgers are guarded by the scripts (f0ae91135d) and hand-appended TSVs are field-counted by the writer. (3c) the SDT instrument limit already has boot-read homes (STATUS § THESIS, STATUS OTTO-35 row, LESSONS); its full paragraph moves forward in D2 (2027-01-08). (4) PREDICTIONS.tsv stays one ledger, machine-read; the charter's manual fallback wording is changed at the next ordinary charter touch. **Files touched:** this entry, the DECISIONS file. **Boot-impact:** none today. **Lessons:** a size problem on a file a script parses is a read problem only where a session is told to read it whole; find that instruction before choosing a cap.

### 2026-12-02 s055 — hand-off agreement check; hand-off rewritten whole, no LATER lines (Will "yes go", 08:52 ET, after his closeout-process question)

**Trigger:** s055's first closeout (08:48 ET) left MEMORY's LAST SESSION naming s054 and the top LAST_COMPLETION block with appended LATER lines that contradicted its own STATUS and GAPS fields ("no full closeout"); earlier in the session the block said "inbox 0" and asked Will for a ruling he had already given, for about 8 hours. The ledger steps are script-checked and held; the prose hand-off surfaces had no check. **What changed:** `scripts/boot.py` gains a Hand-off Agreement step: the STATUS pointer, the top LAST_COMPLETION block and MEMORY's LAST SESSION heading must name the same sNNN, and the top block must carry no line starting LATER; mismatch or LATER = FINDINGS naming the stale surface, a missing id = FAIL (fails closed). Charter v3.3: closeout step 6 rewrites the block and the session notes whole at every end-of-block save; step 8 runs `boot.py --no-price` before the commit and says the memory-index check applies only to a fleet memory you wrote. **Files touched:** `scripts/boot.py`, `CLAUDE.md`, this file. **Boot-impact:** one more line in the boot report (about 0.0 s). Tested: live OK; MEMORY or STATUS id stale → FINDINGS naming it; LATER in the top block → FINDINGS; LATER in an older block → OK; file missing or heading renamed → FAIL. **Lessons / limit:** it compares the three surfaces with each other, not with the clock, so a session that writes none of them back passes; that is still caught by the human read at boot. It checks agreement, not content.

### 2026-12-01 s054 — boot grading contract: END markers, row-shape checks (Will "yes fix the boot summary", 22:27 ET; PROME B2_READ reads 1–3)

**Trigger:** second boot audit (`research/2026-12-01_boot-audit/AUDIT_2.md`) and PROME's independent reads of the boot fix (`PROME/reports/2026-12-01_otto-tuneup/B2_READ.md`): a missing, empty, malformed or shifted ledger, or a producer crash, could print an all-clear. **What changed:** `scripts/boot.py` grades each step on its producer's END line, which must be the last non-blank stdout line, plus rc (0 OK, 1 FINDINGS, else FAIL); any `ERROR:` or Traceback, read on the full stderr, is FAIL; a FAIL prints its last output and never "ran cleanly"; IMMINENT rows of any glyph shown, filtered rows counted (`3d133c3461`, `135ea27ad0`, `a670f64d33`, `f0ae91135d`). `predictions_due.py` and `catalyst_countdown.py` print END from one `__main__` exit, check the header, read utf-8-sig, and refuse a row with the wrong field count or (predictions) a blank Status (rc 2). `shelf_halt_monitor.py` verdict wording; `workbook/LEDGER_GLOB` adds CATALYSTS; SHELF_ACTIVITY FROZEN only. **Files touched:** the four scripts, LEDGER_GLOB, SHELF_ACTIVITY header, STALE_PUNCHLIST #25. **Boot-impact:** a damaged ledger now turns boot red with the reason shown; one stray tab fails the whole countdown step (loud). Known limit G5: an unparseable date on an OPEN prediction or any calendar row is still not graded (PUNCHLIST #25, interim awk check, fix by 2027-01-31, unreviewed). **Lessons:** each fix opened a neighbour of the same class (F1 was my own regression); writing the acceptance cases before the run, and an independent reader with fresh counterexamples, found what my own matrix passed.

### 2026-12-01 s053 — boot audit fixes F2, F3, F6 (Will "yes go ahead with fixes 2, 3 and 6", 22:17 ET)

**Trigger:** boot audit `research/2026-12-01_boot-audit/AUDIT.md`: the fired-catalyst list was 5/5 noise; boot.py's footer sent readers back to steps already done; MEMORY carried Verita how-tos beside the block notice. **What changed:** `scripts/catalyst_countdown.py` reads dated outcomes in the notes column (fail-closed `ack_marker()`, acknowledged rows still printed); `scripts/boot.py` footer and keep-list; MEMORY tooling lines rewritten. **Files touched:** those three, AUDIT.md, LAST_COMPLETION, this file. **Boot-impact:** step 5's swept/unswept split is now done by the script for rows whose notes carry a dated outcome; a row without one still alarms "sweep now". **Lessons:** keep a loosened alarm fail-closed and test the must-still-fire cases; a pointer written as "row 18" is a line number and breaks on the next edit (caught before commit).

### 2026-12-01 s053 — second WQ-802 charter edit applied, default pull rule (Will typed "apply the second edit, default pull rule" in OTTO's window, 22:16 ET)

**Trigger:** PROME result read 2 of `ef08c2771b` (3 blocking) and its withdrawn pull-stop recommendation; draft `research/2026-12-01_tuneup/CHARTER_DRAFT_WQ802.md` § Second edit. **What changed:** the seven drafted pairs, exactly as read, applied from `research/2026-12-01_tuneup/wq802b_pairs.py` (each old text asserted to occur once; charter unchanged since `ef08c2771b`): inbox census by git-root path; listing at every startup, a specific-task session included; an undrained packet goes to LAST_COMPLETION FOLLOW-UP (closeout step 6); a spawned instance that cannot write OTTO's state reads but never marks consumed; board_log real column names and each lane's own `processed/` folder; footer stamp; boot step 0 desk-local pull stop deleted in favour of root's rule with its fallback (fetch, read origin/master, pull again later). Charter 45,407 -> 46,158 B. **Files touched:** `CLAUDE.md`, this file. **Boot-impact:** step 0 no longer skips the pull because other desks are dirty; Git's own refusal is the only stop. **Lessons:** nothing else was folded in: audit fixes F4/F5 wait for PROME's third and last read.

### 2026-12-01 s052 — WQ-802 A applied: inbox drained at every startup; board_log consumption restored (Will typed "Okay A" in OTTO's window, 21:32 ET)

**Trigger:** PROME's charter read of the 12/01 batch (`PROME/reports/2026-12-01_otto-tuneup/CHARTER_READ.md`): B1, the board_log rule lost with the File Structure tree; B2, the 21:07 inbox wording read two ways. **What changed:** line 113 and new boot step 5b (both inbox lanes, counted by `PROME/tools/inbox_census.py`, drained after the session's task, undrained packets named in the hand-off); the specific-task shortcut reconciled with 5b; inbox step 6 "Mark consumed" (board_log row plus the move) and a Doc Ownership row for `board_log.tsv`; minors m1 to m4 from `research/2026-12-01_tuneup/CHARTER_DRAFT_WQ802.md` (dangling pointer, LAST_COMPLETION FOLLOW-UP, STATUS_COLD row and the File Structure sentence scoped, the stricter desk-local pull stop restored). **Boot-impact:** YES: every boot now runs step 5b. **Lessons:** a "pure move" of a descriptive block (the tree) can carry the only statement of a rule; grep a block for "one row per", "must", "only" before retiring it.

### 2026-12-01 s052 — tune-up pass on DAEDALUS's 17-item plumbing changelist (PROME split, Will's deep-pass ask; charter items on Will's own "yes" 21:07 ET)

**Trigger:** Will asked for OTTO "in top shape tonight"; DAEDALUS proposed 17 items (`AGENTS/DAEDALUS/upgrades/2026-12-01_OTTO_PLUMBING_CHANGELIST.md`), OTTO's dispositions at `AGENTS/DAEDALUS/inbox/2026-12-01_from-OTTO_plumbing-changelist-dispositions.md`; PROME ran two independent reads (`PROME/reports/2026-12-01_otto-tuneup/`).
**What changed:** WINTERKORN_MEMORY consumed sections archived and small sections first (126 -> 90 KB; PENDING pass still owed before 12/04; opens with a Verita-blocked banner) · THESIS history out, invalidation and prediction rules inside one read · MAINTENANCE pre-October entries archived · panel_10d.py and shelf_halt_monitor.py refuse bad flags before any fetch; shelf script dry-runs by default, writes only under research/, reports NO VERDICT when every probe fails · HOLMAN_MONTHLY.tsv to workbook/ as LIVE (V2's source) · SHELF_ACTIVITY banner to line 1 · backfill script and OUTBOX to archive · READS.tsv rows declared to PROME · charter v3.2 (history out, inbox rule, root cites, re-spacing).
**Files touched:** see commits 552cf996b2 through this one (`git log --since 2026-12-01T20:30 -- AGENTS/OTTO/`).
**Boot-impact:** inbox may be processed on a normal session when directed; closeout step 8 now names root session-end steps 1b–1e; the 12/04 WINTERKORN spawn brief must itself forbid any Verita request.
**Lessons:** a move that is byte-exact can still leave pointers aimed at text that moved ("above", "see LAST RUN"); grep the moved block's referents before committing a move.

### 2026-12-01 s052 — charter history moved out verbatim (DAEDALUS changelist item 7, Will "yes" 21:07 ET)

**Trigger:** charter at 48,965 of 50,000 B. **What changed:** the blocks below left `CLAUDE.md` byte-for-byte, each replaced by a one-line pointer here. **Boot-impact:** none was claimed, and that was wrong: ⚠ CORRECTED 2026-12-01 21:2x ET (PROME charter read, B1, `PROME/reports/2026-12-01_otto-tuneup/CHARTER_READ.md`): the retired tree held the charter's only statement that `board_log.tsv` gets one row per packet consumed, so that rule left the boot path. Restoration is drafted and waits on Will's WQ-802 ruling (inbox wording, B2). **Lessons:** history kept inside a charter crowds out the next rule.

#### 2026-12-01 charter history

**Header stamp note (was line 5):**

> *Stamp reconciled 2026-09-12 (s022), DAEDALUS profile finding **F-2**: this header read `v2.5 | 2026-06-08` while the footer read `v2.7 | 2026-06-09`, and the file had been edited as recently as 9/2. **The footer's version is the true one** — v2.7 is the WINTERKORN introduction — so the header is moved to it and the date to this session's edit. The 7/4, 8/27 and 9/2 content edits carried no version bump; that is a convention, not a defect. **Structural history is `MAINTENANCE.md`, not this line.** A booting reader takes the header at face value, and two stamps that disagree mean neither can be trusted.*

**§ Git, WALTER-drop amendment note (was lines 224-234):**

  > ⚠️ **AMENDED 2026-08-27 — this line previously read: *"the WALTER inbox signal drop stays
  > untracked — WALTER processes + commits it himself; never commit it."*** That wording stood from
  > its authoring until 2026-08-27 and **directly contradicted root carve-out ①.** The conflict went
  > live **twice in one day** (four OTTO-authored signal packets left untracked with the recipients
  > dark, including CARL's overdue V2 downgrade-leg spec; PROME repaired delivery both times with
  > committed pointer packets). **Will ruled it 2026-08-27, verbatim "row 102 ruled (a)": root
  > carve-out ① OVERRIDES this local line.** Ruling record — including the deciding check, that
  > WALTER's `BOARD_CONSUMPTION_SPEC.md` contains **no** requirement that drops stay untracked —
  > `PROME/proposals/2026-08-27_row102-carveout1-vs-otto-local-RULED-a.md` (`2dca890e8`).
  > **Amended with provenance, never silently deleted.** The PROME pointer-packet class retires for
  > future OTTO drops: the author's own commit is now the delivery guarantee.

**§ How to Signal, correction note (was lines 328-329):**

> ⛔ **CORRECTED 2026-09-02 — this section previously said *"Append to `AGENTS/SIGNALS.md`"* and the trigger table above still names recipient desks directly. Read together at 🔴 URGENT speed, that instructed OTTO to route AROUND WALTER, which root canon forbids and closeout step 7 explicitly contradicts (*"Do not write directly into other agents' inboxes"*).**
> **Found by auditing rules whose consequence is currently MOOT** (LIQUID, KB-LIQ-124, 2026-09-02): **not one of these triggers has ever fired**, so the conflict had never been exercised — and the first time it would be exercised is the single highest-consequence event on this desk, at maximum urgency, when nobody re-reads the protocol.

**§ Related-Party Manipulation, the superseded wording (was line 449):**

**What OTTO's line used to say:** *"Bridgecrest services $26B at 0.117% fee (below market)"* — stated as fact, **no `[EST]` tag, no attribution, and the perimeter widened from third-party whole-loan sales to the ENTIRE $26B managed portfolio.** That portfolio includes the ABS trusts, and **the trusts demonstrably do not pay 0.117%.**

**Step 7a, ordering-rule rationale:**

*(Why an ORDERING rule and not a reminder: the 7/31 fleet audit found 5-of-5 content-stale briefs had refreshed and then kept working — **zero** had skipped the refresh. "Refresh every closeout" cannot fix a brief that is written mid-session and then outrun by the session's own later findings. Objections route to NEXUS, which owns the schema — not PROME.)*

**Step 7a, wording before s048:**

*(Until s048, 2026-11-19, this step read "Mandatory every session, even no-change — minimum is refreshing the As of stamp + STATUS commit hash"; replaced on PROME's prome-36 letter relaying WQ-719 A / WQ-721 A. History: `git log -p -- AGENTS/OTTO/CLAUDE.md`.)*

**## File Structure tree (was lines 503-550; duplicated Doc Ownership and was wrong by 12/01):**

## File Structure

```
AGENTS/OTTO/
├── CLAUDE.md           # This file — instructions + domain
├── STATUS.md           # Live dashboard — signals, watchlists, timeline, thesis-state MIRROR (root byte cap 32,550 B)
├── STATUS_COLD.md      # Verbatim rotated rows + old session pointers (NOT a boot read; hot STATUS wins)
├── board_log.tsv       # Inbox consumption log (one row per packet consumed)
├── registry/corrections_receipts.tsv  # R1 correction receipts (WQ-399 field form)
├── MAINTENANCE.md      # Structural change-log — docs/scripts/protocol (why it's built this way)
├── NEXUS_BRIEF.md      # Cross-agent synthesis brief (Tier-2 opt-in; rewritten only when owed, WQ-719 A)
├── MEMORY.md           # Cross-session memory (feedback/findings/references)
├── LAST_COMPLETION.md  # Prior session hand-off
├── TRADE.md            # FROZEN 2026-07-04 — history only
├── RESEARCH_STATUS.md  # What's been researched
├── STALE_PUNCHLIST.md  # Standing stale-doc inventory + ordered refresh plan (re-audit each major session)
├── thesis/
│   ├── THESIS.md           # Canonical versioned thesis (v1.0+) — Primary/Secondary/Carvana sub-thesis/transmission/why-now/conviction/risk
│   ├── CHANGELOG.md        # Thesis/POV-pivot audit trail (analytical Was→Is + Trigger + Touches)
│   ├── PREDICTIONS.tsv     # Falsifiable claims (9-col standard schema)
│   └── PREDICTIONS_ARCHIVE.md  # Resolved-row post-mortems + calibration scoreboard
├── scripts/
│   ├── boot.py             # Boot orchestrator — price + predictions + catalysts + WINTERKORN cadence (~3s)
│   ├── predictions_due.py  # Boot step 4 — OVERDUE/DUE-SOON scan of thesis/PREDICTIONS.tsv
│   ├── catalyst_countdown.py # Boot step 5 — countdown off docket/CATALYSTS.tsv
│   ├── panel_10d.py        # 10-D performance panel → workbook/PANEL_10D.tsv (--backfill, --selftest, seasoning control)
│   ├── severity_divergence.py  # Severity-Divergence Test (Secondary-thesis falsifier; quarterly)
│   ├── shelf_halt_monitor.py   # OTTO-07 shelf-halt probe → workbook/SHELF_ACTIVITY.tsv
│   └── backfill_collection_period.py # one-off 2026-09-02 (spent)   [stubs abs_issuance_tracker.py + extension_proxy.py → archive/ 2026-10-14]
├── docket/
│   ├── CATALYSTS.tsv         # Machine-readable forward-event feed (8-col) — boot step 5 source; WINTERKORN-maintained
│   ├── CATALYSTS_ARCHIVE.tsv # Swept rows >30 days old, verbatim (not a boot read)
│   ├── WINTERKORN.md         # Sub-agent spec — docket steward (each OTTO session ≥7d since last run + T-3 pre-hearing)
│   ├── WINTERKORN_MEMORY.md  # Sub-agent state — LAST RUN / PENDING / STANDING MONITORS / CALIBRATION / NEXT RUN HINTS
│   └── WINTERKORN_MEMORY_ARCHIVE.md # Superseded run entries + cleared PENDING, verbatim (not a read)
├── research/
│   └── outputs/        # RP-OTT-x.x research packages
├── workbook/
│   ├── ML.tsv          # Master Log (append-only observations)
│   ├── PANEL_10D.tsv   # 10-D deal panel (LIVE; key = deal + collection_period)
│   ├── SHELF_ACTIVITY.tsv # OTTO-07 shelf probe (event-driven)
│   ├── VX.tsv          # Vectors (FROZEN — history only)
│   └── FLOW.tsv        # Transmission pathways (FROZEN)
├── sources/            # Raw materials
└── briefings/          # Audio briefings
```

---

### 2026-11-19 s048 — NEXUS_BRIEF write-back cadence moved to WQ-719 A / WQ-721 A

**Trigger:** PROME prome-36 launch letter (11/19), carrying Will's WQ-719 A (2026-11-18 12:10 ET) and WQ-721 A (15:44 ET) in NEXUS's wording (schema § 4.1). **What changed:** closing step 7a no longer says "Mandatory every session, even no-change"; the brief is rewritten only when a figure, threshold, or cross-desk send or wait in it changed, PIN-UNRESOLVED is repaired pin-only, STALE-PIN is advisory. Amendment 10 ordering kept for sessions that do rewrite. Doc Ownership row and File Structure comment updated to match. No version bump (wording within an existing step). **Files touched:** `CLAUDE.md` (step 7a, Doc Ownership row, File Structure line). **Boot-impact:** none at boot; closeout writes the brief less often. **Lessons:** the old line's "even no-change" refresh is what WQ-719 A retires; a lagging pin is now the normal state of an unchanged brief.

### 2026-11-12 s045 — WQ-678 instruction-file lines (DAEDALUS harness re-test)

**Trigger:** Will ruled WQ-678 A (2026-11-12 09:59 ET), DAEDALUS packet `inbox/processed/2026-11-12_from-DAEDALUS_WQ678-harness-lines.md`. **Changelist A applied (3):** S-12 auto-memory promotion now names repo path `memory/auto/` (carve-out ③) and no longer claims harness loading; S-13 WINTERKORN spawn uses the runtime's verified sub-agent method; S-17 Trade Flow diagram replaced by one line (TERRY card, root rule #5, root rule #10), file-tree TRADE.md marked FROZEN. **Changelist B applied (4):** S-15 closeout step 7 carries the own-ASK exception; S-16 short-seller alert routes by WALTER drop; S-19 `thesis/CHANGELOG.md` path; S-20 root-resolved script paths. **Deferred (13), none declined:** S-14, S-18, S-21 to S-31 (history strikes and the CATALYSTS editor question) to a non-bounded session. Text removed or replaced only; no rule, check or step added. No version bump. **Files:** `CLAUDE.md`. **Boot-impact:** none. **Lessons:** none structural.

### 2026-11-05 s041 — combination watch added to inbox processing

**Trigger:** Will WQ-622 A, every desk, `PROME/COMBINATION_WATCH.md`. **Changes:** new step 3a in the INBOX Processing Protocol; seven `combo:` theme rows at ML-OTTO-350 to 356; charter v3.1. ML has no Notes or Review column, so the tag and review date sit first and last in the Observation, with Category also carrying the tag. No new file, schema, script or checker. **Files:** `CLAUDE.md`, `workbook/ML.tsv`. **Boot-impact:** none. **Lessons:** none structural.

### 2026-10-25 s039 — accepted stale-file metadata/source reconciliation

**Trigger:** Will audit-first sweep, Phase1 consumed and Phase2 authorized atPROME`413f7d495`. **Changes:** dated inventory/findings/source/preimage/result receipts; factual Doc Ownership/frozen/retired reference metadata and duplicate LESSONS row corrected, OUTBOX historical transport warning, Tier2 completed-gate erratum; shelf producer docstring describes its actual annual-vintage probe and frozen ledger wrapper warns about its historical verdict label. **Controls:** source/forecast/case observations remain at their owners; no governance/routing/spawn/threshold change, no producer logic or emitted schema change, no tool build. Old records/preimages preserved. **Boot impact:** existing files/sequence unchanged; STATUS carries bounded results and residual gaps, final brief pin follows STATUS commit. **Lesson:** existing mirror/source-clock/scope correction patterns cover this pass; no new fleet-memory promotion. Analytical judgment unchanged; no new CHANGELOG pivot.

### 2026-10-19 s035 — finish omitted closeout checks

**Trigger:** Will accepted the bounded research repairs but explicitly withheld full procedural-closeout acceptance after OTTO admitted skipped semantic comparisons and lesson-promotion scan. **Changes:** reconcile nine live calendar rows to existing records, unroll dead instructions, explicitly compare all32 event identities/dates/classes/meanings and8 unresolved prediction claims, and review the thesis-conviction mirror. Save task-local review mapping, one-off verification and lesson-scan disposition under `research/2026-10-19_closeout-finish/`. No production monitor, new research, event date, forecast term, threshold or authority change. **Boot impact:** next-session calendar now agrees with the existing corrected timing/measurement rules; continuity records explain earlier incomplete closeout. **Lesson:** existing fleet correction/mirror/skipped-control memories already cover this class; no new auto-memory or index entry warranted. Fullv1.6 and independent cold read remain scheduled10/30.

### 2026-10-19 s034 — forecast provenance / charter timing consistency

**Trigger:** Will approved remaining forecast/thesis repairs. **Changes:** pre-migration forecast snapshots and retained-primary-source replay added under `research/2026-10-19_forecast-repair/`; CLAUDE prediction vocabulary recognizes fleet-canonical STUCK, and short-report monitoring no longer asserts a measured cadence or supplies a holding instruction. No production parser, monitor, threshold, ownership or approval change. **Boot impact:** existing prediction reader already surfaces nonterminal STUCK; no new scheduled study. Analytical judgments and score eligibility live in THESIS/CHANGELOG/PREDICTIONS_ARCHIVE, not here.

## 2026-10-19 — s032: bounded research source bundle and replay

**Trigger:** Will approved Ally preparation, overdue warehouse search and report-date evidence. **What:** added a task-local primary-source collector, deterministic compressed source bundle and hash/inventory/date replay; local loose sources and Python cache ignored. **Files:** `research/2026-10-19_readiness/` and its research index; original Ally synthesis receives a dated duration-correction banner, not a rewritten historical narrative. **Boot-impact:** no startup or production-instrument changes; current state links to the worksheet and unknowns. **Lesson:** include all8-K item classes in the bounded attempt; VRM's controlling short roll was Item8.01. Raw submissions clocks are not certified acceptance times. No new research monitor, threshold or cadence rule.

## 2026-10-19 (s031) — approved lessons rebuild, memory cleanup, calendar retirement and STATUS headroom

**Trigger:** Will10/19 approved the four follow-ups recommended after L708; lessons rebuild was already approved10/14. **Changed:** LESSONS becomes a Mistake → Rule → evidence table based on OTTO's own cases, new boot3a and ownership row (CLAUDEv3.0); old LESSONS/MEMORY archived byte-identically. MEMORY now carries navigation/current continuity rather than duplicated lessons and contradictory historical claims. STATUS superseded blocks rotated verbatim with SHA256 receipts into cold§16, target below70% of budget; no budget change. Thirteen settled calendar rows retired (including a future WINTERKORN task already completed10/14); exact rows and disposition index preserved. All remaining calendar events mirrored, including dates the prior hot timeline omitted. **Files:** LESSONS,CLAUDE,MEMORY,STATUS/STATUS_COLD,docket TSVs,punchlist, research quickwins receipts. **Boot-impact:** LESSONS is now explicitly read; next checks remain visible, settled work no longer reawakens. **Lessons:** receipt consumption differs from file creation; an old label can manufacture work inside an otherwise-live container. No new research system or threshold installed. Data/forecast changes → thesis/CHANGELOG.

## 2026-10-19 (s030) — label the BLAST seasoning basis at the ledger

**Trigger:** CARL's October 14/15 ruling (a) retains computed BLAST labels only if readers see the basis. **Changed:** added `workbook/PANEL_10D_SCHEMA.md`: BLAST is computed from two exhibit dates, not issuer-printed; EART/SDART retain issuer-printed labels. **Files:** schema only; parser and values unchanged. **Boot-impact:** no new boot step; schema travels with the ledger. **Lesson:** independent value verification does not prove every parser branch. L708 research package is this session's bounded output, not a new monitoring system.

## 2026-10-14 (s029) (e) — one to-do list; dead stubs and 27 old files archived; boot measures WINTERKORN's cadence; ledger as-made markers

**Trigger:** the rest of Will's parity pass ("carry on", 22:39 ET), worked down the new to-do list while WINTERKORN ran, then WINTERKORN's own escalations.

**What changed:**
- `STALE_PUNCHLIST.md` rewritten as the single forward list; the old list and `PEER_PARITY_ROADMAP.md` moved verbatim to `archive/` (`1084bc3d1`).
- `scripts/abs_issuance_tracker.py` + `extension_proxy.py` → `archive/` (run bare, each appended placeholder rows to a FROZEN ledger); `workbook/VX_HISTORY.tsv` FROZEN banner, CRLF kept (`765ee7534`).
- `scripts/boot.py` prints WINTERKORN's cadence (🟠 DUE at ≥7 days; FAIL closed if no dated LAST RUN heading); 5-case guard test; read the real run's heading correctly after it landed (`288cfceaa`).
- `EDGAR_8K_MONITOR.md` split (frozen watchlist half → `archive/`; the self-assigned FLG cc duty retired with reason); `RESEARCH_STATUS.md` index re-synced and queue rebuilt (`ec06e74da`).
- Archive sweep (`c7361651a`): **27** files to `archive/` (16 research prompts, **9** sources, 1 briefing, 1 recon) and one delivered outbox record to `outbox/delivered/`. ⚠️ **That commit's message says 26 and 8; the stat says 27 and 9.** Not amended (root 4b).
- `thesis/PREDICTIONS.tsv`: as-made markers on seven rows, each from git first appearance (the 9/12 audit had trusted the markers that existed).
- WINTERKORN run applied: docket +9 rows; EART 2026-4 swept and archived; four spec errata fixed (Tricolor Ch.7 judge is Larson, Burns is the trustee; bank list; RETURN template; Chu's docket ids); memory's 7/25 run entry and OTTO's consumed hints archived; OTTO's PENDING dispositions recorded.

**Files touched:** the files above, plus `CLAUDE.md` (file tree, stub and VX_HISTORY rows), `STATUS.md`, `STATUS_COLD.md` (§15 rotations).

**Boot-impact:** boot gains one step (WINTERKORN Cadence). STATUS 69% of budget.

**Lessons:** a pre-commit check that only PRINTS the shared index does not stop anything. The sweep's check printed four files RED had staged and the command carried on; the path-scoped commit is what kept them out (verified: 0 non-OTTO paths in `c7361651a`; RED's files still staged). The pathspec is the control; the print is decoration.

---

## 2026-10-14 (s029) (d) — WINTERKORN spec + memory refresh; docket archive split

**Trigger:** file review C (s028) H3/M3/M4/M5/M6/M8, owed before the 10/20 WINTERKORN run. The run's brief would have opened on July instructions ("sweep the Jul 28 First Brands confirmation first").

**What changed:**
- `docket/CATALYSTS.tsv` 67.0 KB → 32.4 KB: 28 swept rows dated ≤ 9/14 moved **verbatim** to new `docket/CATALYSTS_ARCHIVE.tsv` (rows chosen by inspection, not regex: the 8/17 EART 2026-4 row reads "UNSWEPT", which contains "SWEPT", and stays). Conservation asserted (61 = 33 + 28). File date-sorted. Annotated: 7/14 banks, 7/15 MTB, 7/21 Ally ("awaiting OTTO sweep" on reads that had happened), 8/31 First Brands entry (RESOLVED 9/30), 9/09 deliverable (DONE 9/2). 7/15 Fitch row RETIRED (unobservable, 91 days unswept). `catalyst_countdown.py` re-run: same forward set. The archive file is name-exempt from `ledger_staleness.py`.
- `docket/WINTERKORN.md`: "Last run: none — inaugural" replaced with a pointer (the spec is OTTO-edited only, so a state line in it can only go stale). Job step 1 delete-after-a-week → archive-after-30-days-with-outcome, never delete, count conserved (it contradicted closeout step 3). Universe: Fitch DECLINED; Manheim and the 10-D cycle added (review C H1's root cause); named-bank earnings narrowed to MTB + ALLY; First Brands re-scoped to Ch.7 administration; sources re-pointed to the CourtListener SEARCH API and the Verita POST that work from this box. Cadence: "weekly Tue" → every OTTO session with ≥7 days since the last run, plus T-3.
- `docket/WINTERKORN_MEMORY.md` 45,953 → 27,938 B: older run entries, cleared PENDING blocks and the July hints moved verbatim to new `docket/WINTERKORN_MEMORY_ARCHIVE.md`. STANDING MONITORS rewritten (one line still said the criminal track was "selective", contradicting the 7/25 ruling two sections down). CALIBRATION (OTTO-owned): Fitch and the non-MTB/ALLY banks DECLINED with reasons; the "keep proposing Fitch" pattern struck. New NEXT RUN HINTS.
- `CLAUDE.md` v2.9: ownership rows, sub-agent table and file tree carry the new cadence and the two archive files.

**Files touched:** `docket/CATALYSTS.tsv`, `docket/CATALYSTS_ARCHIVE.tsv` (new), `docket/WINTERKORN.md`, `docket/WINTERKORN_MEMORY.md`, `docket/WINTERKORN_MEMORY_ARCHIVE.md` (new), `CLAUDE.md`, this file.

**Boot-impact:** none on OTTO's boot (the countdown reads only the live file and looks back 10 days). WINTERKORN's three required whole-file reads drop from 141,653 B to 91,667 B (spec 31,292 · memory 27,938 · CATALYSTS 32,437; measured with `wc -c`).

**Lessons:** a state line inside a document its subject may not edit can only go stale. "Last run: none" sat in WINTERKORN's spec through three runs because the one agent that knew it had run was forbidden to touch it. Put state where its writer can write.

---

## 2026-10-14 (s029) (c) — §2 CONVERGENCE MATRIX on STATUS; ACTIVE VECTORS retired into it; CLAUDE.md v2.9

**Trigger:** Will-launched parity pass ("go ahead, start", 2026-10-14 22:22 ET). DAEDALUS FLEET_MAP (scored 10/01) names OTTO's L5 gate: *"the §2 5-pt + Independence overlay on SIGNAL DASHBOARD, with read_cap_check --agent OTTO rotation_due=0."* The handle had been DEFERRED since 7/25 (STALE_PUNCHLIST (a)); 15 desks already carried one.

**What changed:**
- `STATUS.md`: new `## CONVERGENCE MATRIX` before the dashboard, in the blueprint's required columns (`# | Vector | Score (1–5) | Local state | Independence | Key Signal | Upgrade Trigger`). 10 vectors, composite **33/50** written as arithmetic. **One written rule: each row names its source cell first, and the score is that cell's colour (5 🔴🔴 · 4 🔴 · 3 🟠 · 2 🟡/LOW · 1 🟢/⚪/DORMANT/DISCONFIRMED); transmission vectors source from THESIS § TRANSMISSION CHAIN.** Triggers cite registered events only, with no destination levels. ⛔ **The first draft (32/50) failed an independent Opus check** (44 verified / 14 wrong / 6 mismapped / 5 unsupported; report in the s029 scratchpad): V5 counted Carvana's collateral, already in V4, a second time; the mapping had no written tie-break, so the total could read 27–36; several triggers misquoted THESIS or invented destination scores; "replaces ACTIVE VECTORS" overstated it. Corrected before commit: V5 4→2, V8 1→3 (stage [4] 🟠 "fired, then CLOSED"), V10 2→3 (dashboard 🟠).
- `ACTIVE VECTORS` retired: each row's local label is carried word-for-word into the matrix's Local state column, and the table moved verbatim → `STATUS_COLD.md` §15. Same rotation: the s028 pointer, five long prediction cells (one-line forms keep ID, status and confidence) and the closed First Brands trigger row. The recovery <28% trigger (FIRED 9/2) is now in the Signal Triggers table (file-review B M10). Header names both disconfirmed systemic legs (B L7).
- `CLAUDE.md` v2.8 → v2.9: closeout step 1 re-scores the matrix by mapping, never fresh judgment; the STATUS ownership row names it.

**Files touched:** `STATUS.md`, `STATUS_COLD.md`, `CLAUDE.md`, `STALE_PUNCHLIST.md`, this file.

**Boot-impact:** STATUS 22,782 → peak 25,614 B (79%, rotation due) → 22,977 B (71%, `rotation_due=0`) after four verbatim rotation passes to `STATUS_COLD.md` §15 (lender watchlist `[STALE]`, long dashboard/timeline cells, thesis-mirror preamble). The last ~190 B to the 70% line close at closeout. The matrix sits before the dashboard, so it is the first triage read.

**Lessons:** building the handle surfaced three things the local forms hid. (1) The bank-losses dashboard row is 🔴 while its own sum (≈$767M `[EST]`) is under the $1.5B 🟡 band; the colour is composite, not mechanical. (2) V2 (recovery magnitude, scored 5) has no registered downgrade rung. (3) 21 of the 33 points are one root (the four fraud cases and the channels hanging off them). The handle's worth is the Independence column, not the number. (4) **Mapping "the local colour" is not one rule when a vector has several local colours.** The rule has to name the source cell, or the author picks the score while believing they are only transcribing it.

---

## 2026-10-14 (s028) (b) — CLAUDE.md v2.8 file-review bundle + boot predictions scan sees NEEDS_VERIFY

**Trigger:** Will-directed read-through of OTTO's files (three read-only Opus reviewers; reports in the s028 scratchpad). Will approved the CLAUDE.md bundle in session ("Yes, make the edits", 2026-10-14 ~21:50 ET).

**What changed:**
- `CLAUDE.md` v2.7 → v2.8: the recovery <28% trigger row now says **FIRED 2026-09-02** (its old text, "has never fired … what is owed is the TRIGGER STATE", survived its own firing and misled the s028 boot, OTTO's MEMORY, and PROME); recovery perimeter named in the thresholds table and both invalidation rows (on the Fitch aggregate the "rebounds >35%" weaken condition reads met permanently, while on the panel the "<28%" strengthen condition is met: two measures, opposite verdicts, now pinned to one); the thresholds table repaired (a quote block had split it in two); step 7a's Amendment-10 timestamp check replaced by `scripts/brief_pin_check.py` (NEXUS Amendment 11, DAEDALUS packet 10/14); closeout step 1 line cap → root byte cap + STATUS_COLD rotation; INBOX cross-reference re-pointed off the FROZEN VX/FLOW; the OUTBOX/HERMES reply route retired; the unqualified "$237M" BROCK figure retired; file tree + Doc Ownership gained STATUS_COLD, board_log, registry, PANEL_10D, SHELF_ACTIVITY and the four real scripts.
- `scripts/predictions_due.py`: surfaces every non-final status (NEEDS_VERIFY etc.) in its own ⚠️ section and in the summary line. Before, OTTO-10 (NEEDS_VERIFY, past its date) was invisible at boot while the scan read "0 overdue".

**Files touched:** `CLAUDE.md`, `scripts/predictions_due.py`, this file.

**Boot-impact:** boot step 4 now prints the NEEDS_VERIFY row (verified through `boot.py --no-price`).

**Lessons:** a trigger row that records its own state ("never fired", "owed") is a carried assertion with no expiry. It outlived the firing by six weeks and was re-asserted at every boot. State belongs in STATUS and the ledgers; the charter carries the rule.

---

## 2026-10-14 (s028) — 10-D panel: issuer seasoning clock + (deal, collection_period) upsert key

**Trigger:** OTTO's own CATALYSTS deliverable (due 10/1, done 10/14 = 13 days late) on CARL's 2026-09-17 ruling: `months_seasoned` must be the exhibit's issuer-stated "Months Seasoned" (distribution-date clock), and the 10-D/A upsert-key hole LIQUID registered 9/2 lands in the same pass.

**What changed (`scripts/panel_10d.py`):**
- `months_seasoned()` replaces `months_between(first 10-D, this filing)`. Exeter / Santander: label-anchored read of "Months Seasoned: NN". **Bridgecrest states no such figure** (checked 10/14): computed from the exhibit's own agreement date ("dated as of", = closing date, verified at BLAST 2024-1's 424B5) and its Distribution Date, on the same convention. Exhibit-derived, NOT issuer-stated; flagged to CARL.
- `SEASONING_CONTROL`: 11 frozen exhibits, >=3 per shelf, both Exeter double-filing dates; expected values read by a separate raw grep, not by the parser.
- Upsert key `(deal, filing_date)` → `(deal, collection_period)` (period-less rows fall back to the filing date). Supersede rule in `merge()`: same-or-later filing wins; an older filing never overwrites its amendment; an INVALID re-read never overwrites a good row. `deal_filings()` now also fetches `10-D/A`.
- `check_seasoning()`: fail-closed — the ledger is NOT written if any deal's clock repeats or skips relative to its collection months, or any OK row lacks a clock or a period.
- New flags `--backfill` (re-parse every ledger filing per deal + newer) and `--selftest` (12 offline tests incl. the 10-D/A-on-a-double-filing-date OVERLAP test).

**Files touched:** `scripts/panel_10d.py`, `workbook/PANEL_10D.tsv` (backfilled 137 → 147 rows).

**Boot-impact:** none on boot. PANEL_10D's staleness alarm clears.

**Verification, stated separately (WQ-229):** IMPLEMENTED (above). TESTED: selftest 12/12; three mutations each caught (supersede, INVALID-guard, seasoning-delta); the new check run on the PRE-repair ledger found exactly the 16 known double-filing defects; live run controls PASS (CNL + seasoning). VALUES: 0 of 137 overlapping rows moved on any metric, status, date or source cell; seasoning +1 on 129 ordinary rows, 0 on 8 double-filing rows; CARL's n=3 reproduces to the cent at 29/30/31. NOT INDEPENDENTLY VERIFIED (no second reader yet). STILL UNRESOLVED: BLAST clock is exhibit-derived; `read_ledger()`'s on-disk duplicate-key path and `check_seasoning()`'s same-month branch have no test (the merge makes the latter unreachable).

**Lessons:** a twin filing showed up (EART 2023-1 Nov-2025 collection, accessions 0000929638-25-004757 and -004758, same day, identical values) — the old key collapsed it silently, the new one collapses it on purpose. And an acceptance condition OTTO wrote ("issuer-stated on EVERY row") assumed all three shelves state the figure; one does not. Check the documents before writing the condition.

---

*Entries 2026-06-02 to 2026-08-27 (s020 and earlier) moved verbatim 2026-12-01 to [`archive/MAINTENANCE_2026-06-02_to_2026-08-27.md`](archive/MAINTENANCE_2026-06-02_to_2026-08-27.md).*
