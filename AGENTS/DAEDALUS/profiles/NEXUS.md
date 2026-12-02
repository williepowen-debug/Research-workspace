# Agent Profile — NEXUS

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` (long cells to about 900 characters) · by head and structure: `PREDICTIONS_MONITOR.md` (header, L-rows, ACTIVE), `LAST_COMPLETION.md`, `CONFIRMED.md`, `BRIEFS_MAP.md`, schema (title, headings, §4.1, §4.6), template, `brief_health.md`, `board_log.tsv`, `brief_fallback_log.tsv`, `registry/`, `SIGNALS.md`, `README.md`, the 08-29 briefing, `CHARTER_PROVENANCE.md`, both cold files (heads); outside: `PROME/ROSTER.md`, `PROME/registry/READS.tsv` :332-365, `PROME/GATES.tsv`, `PROME/DOCKET.tsv` L554 (NEXUS rows) · listed only: `research/`, `inbox/` processed folders, `archive/`, `recon/`, `outbox/`, `signals_archive/`, `workbook/`, `analysis/`, `proposals/`.
**Staleness:** refresh when ANY fires — (T1) the `AGENTS/NEXUS/CLAUDE.md` `## ` section list changes (today: IDENTITY · CONTRACT · SPAWN PROTOCOL · SYNTHESIS FRAMEWORKS · SYNTHESIS DISCIPLINES · WHAT YOU READ · WHAT YOU OWN · CROSS-AGENT SIGNALS · OUTPUT RULES · WHEN TO RUN · ANTI-PATTERNS; an `## AUTHORITY` heading appearing fires it) · (T2) the set of NEXUS `whole` boot reads (steps 1 to 7) in `PROME/registry/READS.tsv` changes (today: `AGENTS/*/NEXUS_BRIEF.md`, `AGENTS/*/STATUS.md` (conditional), `BRIEFS_MAP.md`, `CONFIRMED.md`, `LAST_COMPLETION.md`, `PREDICTIONS_MONITOR.md`, `STATUS.md`, `inbox/*.md`, `inbox/WALTER/*.md`) · (T3) the brief schema's title line changes (amendment set, cap, or its list of Will-ruled exceptions) · (T4) NEXUS's ROSTER section changes, `SIGNALS.md` loses its FROZEN banner, or `LAST_COMPLETION.md` disappears · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} && echo "T1 $(git show $R:AGENTS/NEXUS/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:PROME/registry/READS.tsv | awk -F'\t' '$1=="READ" && $2=="NEXUS" && $4=="whole" && $5 ~ /^NEXUS:[0-7]a?$/ {print $3}' | sort -u | tr '\n' '|')" && echo "T3 $(git show $R:AGENTS/NEXUS/templates/NEXUS_BRIEF_SCHEMA.md | head -1 | cut -c3-200)" && echo "T4 roster=$(git show $R:PROME/ROSTER.md | awk '/^### /{h=$0} /^\| NEXUS \|/{print h; exit}' | cut -c5-40) signals=$(git show $R:AGENTS/NEXUS/SIGNALS.md | head -1 | grep -o FROZEN) last_completion=$(git cat-file -e $R:AGENTS/NEXUS/LAST_COMPLETION.md 2>/dev/null && echo present || echo absent)"`
*Values at cutoff:* T1 = the eleven headings above · T2 = the nine paths above · T3 = `NEXUS Brief Schema — LOCKED (R3 + amendments 7, 9, 10, 11, 12) · 🔒 AMENDMENT CAP IN FORCE (12 of 12; two Will-ruled exceptions, WQ-719 A and WQ-721 A 2026-11-18, §4.6)` · T4 = roster `ORGANIZING / SERVICE (3)`, signals FROZEN, last_completion present.

---

## 1. Identity

Not a market-data desk: it holds no thesis, kill tree or trade surface of its own. Market-desk wording in sections 3 and 3b is adapted below.

| Field | Value | Evidence |
|---|---|---|
| Domain | cross-agent signal synthesis: convergence detection, contradiction flagging, narrative formation; no original research, no domain | CLAUDE:3, :11 |
| Role | analytical layer between domain desks and PROME | CLAUDE:4 |
| Class | ROSTER: ORGANIZING / SERVICE ("Dense cross-agent synthesis + brief schema and freshness/order invariants"); FLEET_MAP: Utility. Not in ROSTER § SPECIAL | ROSTER:42, :49 |
| Produces | STATUS synthesis (matrix, antecedent map, chain, thresholds, narrative gap), alert packets, the fleet `NEXUS_BRIEF` schema and template | CLAUDE:17 |
| Consumed by | PROME and Will, RED, up/down-stream desks; proof = receipt in `PROME/inbox/processed/` or a consumer commit | CLAUDE:17 |
| Cadence | ROSTER token ON-DEMAND; standing wake DOCKET L554, every Tuesday | CLAUDE:163; ROSTER:242; DOCKET:554 |
| Not owned | domain data, trading decisions (TERRY card → Will), original research | CLAUDE:129 |

## 2. File anatomy (tracked at `46bee4f26c`: 1,049 files)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 15 | 1,008,180 | charter, boards, ledgers, logs |
| `research/` | 548 | 5,663,097 | pass records (`<date>_…/RECORD.md`), letters; listed only |
| `inbox/` | 399 | 1,109,482 | no top-level packets at cutoff; `WALTER/` holds 3 unlogged 12/02 handoffs (-009, -016, -017); rest in `processed/` |
| `archive/` | 39 | 530,819 | cold rotations (LAST_COMPLETION, BRIEFS_MAP, CONFIRMED, schema decision log) |
| `recon/` | 12 | 169,917 | cold-read ledgers, 6/06 C-ID index |
| `outbox/` · `signals_archive/` | 11 · 7 | 53,859 · 32,048 | RETIRED 2026-09-29, historical only |
| `proposals/` · `analysis/` · `templates/` · `workbook/` · `registry/` | 2 · 3 · 2 · 10 · 1 | 50,783 · 36,986 · 31,131 · 30,442 · 6,886 | slates · grading logs · the fleet brief standard · dated 11/02 and 11/04 test tables · correction receipts |

| File | Bytes (lines) | Share of 32,550 B read cap | Holds |
|---|---:|---:|---|
| `CLAUDE.md` | 32,230 (171) | charter ceiling 50,000 B: 64% | rules only; history in `CHARTER_PROVENANCE.md` 75,316 B |
| `STATUS.md` | 22,783 (95) | 70.0% | header :3-7 · matrix :9-24 · antecedent map :26-43 · chain :45-54 · tensions :56-67 · thresholds :69-79 · docket :81-89 · narrative gap :91-95 |
| `PREDICTIONS_MONITOR.md` | 24,149 (58) | 74.2% | pass headers :2-18 · LIVE OBLIGATIONS :20-31 · rubric :37-41 · ACTIVE :45-52 · COLD index :56 |
| `BRIEFS_MAP.md` | 24,090 (75) | 74.0% | ★ dated intake layers on top; `order` conformance cell :42-46 |
| `LAST_COMPLETION.md` | 23,981 (47) | 73.7% | session handoff blocks, newest first |
| `CONFIRMED.md` | 14,074 (39) | 43.2% | C-ID scorecard; C-35, C-36 rows :29-30 |
| `STATUS_COLD.md` · `PREDICTIONS_COLD.md` | 482,410 (2,186) · 123,749 (403) | on demand only | verbatim crc32 blocks; STATUS §H up to §H41 (:2183) |
| `board_log.tsv` · `brief_fallback_log.tsv` · `brief_health.md` | 123,821 (373) · 21,291 (92) · 15,176 | grep / 9a only | disposition log · fallback instrumentation · rollup home (#7 at :7) |
| `templates/NEXUS_BRIEF_SCHEMA.md` · `…_TEMPLATE.md` | 20,407 (158) · 10,724 (210) | | fleet brief standard; both last committed `376a66c550` (11/18) |
| `SIGNALS.md` · `README.md` · `BRIEFING_2026-08-29_…` | 10,537 · 2,172 · 12,401 | | FROZEN · stale index (§ 4) · consumed briefing |

Brief census at cutoff: 31 `AGENTS/*/NEXUS_BRIEF.md` files. NEXUS owns no check scripts; its boot and closeout call repo-root `scripts/` (READS:332, :350, :359-364).

## 3. Per-dimension local representation (synthesis form)

| Dimension | Where it lives | Local form |
|---|---|---|
| Thesis structure | N/A: no thesis; the STATUS matrix M-01…M-11 is the synthesis object | every Conf cell "judgment, no number" since WQ-664 B (STATUS:7, :15-24) |
| Convergence scoring | Frameworks 1-5 (CLAUDE:75-81); Disciplines A-J (:85-96) | gating count = Disc-F root count on the antecedent map (CLAUDE:77); STATUS:28 "No three-root convergence alert" |
| Invalidation / falsifiers | Disc-J (CLAUDE:96); PREDICTIONS_MONITOR L-rows and ACTIVE rows | § 3b |
| Thresholds | STATUS threshold table :69-79, owner instruments only; NEXUS letters on them all fired or closed | sorted BREACHED → PROXIMATE → NOT CONFIRMING (CLAUDE:55) |
| Predictions | `PREDICTIONS_MONITOR.md` ACTIVE: PRED-24, PRED-41, PRED-51, PRED-52 (:49-52); closed rows in COLD | token set HIT · MISS · TRUE-in-letter-FALSE-in-spirit · FALSIFIED · RESOLUTION-UNVERIFIED (CLAUDE:30) |
| Cross-agent routing | CROSS-AGENT SIGNALS table (CLAUDE:133-147); raw signals → WALTER (:135) | direct packets under root carve-out ① |
| Intake | briefs via three digest readers (BOOT 6, CLAUDE:33); inbox and WALTER lane (BOOT 4, 7) | fallback cause tags (CLAUDE:34) |
| Standing disciplines | BOOT 0a-7a ↔ CLOSEOUT 9-16 with LIGHT / STANDARD / HEAVY tiers (CLAUDE:49-53) | `skipped:` line in each commit body |
| Schema authority | `templates/` + §4.6 cap (SCHEMA:145-153) | Will-ruled exceptions listed on the title line |
| Trade surface | N/A (CLAUDE:129) | |

## 3b. Invalidation-surface inventory

NEXUS has no market thesis to kill; its falsification surfaces are its own registered letters. All three NEXUS-owned GATES rows are terminal at cutoff (GATES:10, :19, :23), and every matrix letter is closed or withdrawn without successor (STATUS:15-24), so the live set is small.

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `PREDICTIONS_MONITOR.md` ACTIVE :49-52 | PRED-24 (conditional watch), PRED-41 (Q4-26 print), PRED-51 (HY cell ≤ 12/31), PRED-52 (claims first print w/e 12/26) | :3 `**L554 weekly + L850 2026-11-25T00:33:45-05:00` (later 11/30 stamp inside the same line) | Status cell token per rubric :41 (✅ HIT · ❌ MISS · ⚪ NO-VERDICT …); graded row moves to COLD §P with crc32 |
| `PREDICTIONS_MONITOR.md` LIVE OBLIGATIONS :20-31 | L4 standing HY <260 guard; L10 dated resolvers; L12 Hormuz instrument fence; L13/L15/L16/L17 terminal records | same header line | ✅ prefix on terminal rows (:27); closed list :31 |
| `STATUS.md` matrix :13-24 | M-rows' "forcing letter" column | :3 `**OTTO ADDITION — 2026-12-02T00:11:10-05:00` | "CLOSED NEITHER", "DOWN HIT", "withdrawn, no successor" in the cell |
| `CONFIRMED.md` | promoted convergences (fired legs only, CLAUDE:118) | :2 `**Correction 2026-11-02T10:01:47-05:00:**` | one-liner row with date; C-36 label SPLIT (:30) |
| `templates/NEXUS_BRIEF_SCHEMA.md` :153 | the amendment cap itself | none machine-readable; title line :1 | "the cap is wrong and must be re-ruled — grade at the first refusal" |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| `LAST_COMPLETION.md` replaces SCRATCH as handoff | CLAUDE:120 | by design; do not re-flag |
| Matrix carries no numbers; split retired to judgment | STATUS:7 | ruled (WQ-664 B, 11/10); a successor needs Will's word |
| Schema cap at 12 of 12 admits Will-ruled exceptions past the cap | SCHEMA:1, :152 | ruled; whether this is a bounded write authority is the open Conf-H question (FLEET_MAP) |
| No `## AUTHORITY & SAFETY` section though NEXUS holds fleet-wide schema write power | T1 heading list | debt, carried |
| Four boot-read surfaces sit between 70.0% and 74.2% of the read cap (STATUS, PREDICTIONS_MONITOR, BRIEFS_MAP, LAST_COMPLETION); 0a rotates at 75% | § 2 sizes; CLAUDE:26 | live risk: 263 to 431 B of headroom on three of them |
| `README.md` says "Latest pass November 6" | README:3 | debt (stale index) |
| `BRIEFING_2026-08-29_…` still headed READ THIS FIRST | BRIEFING:1 | debt, carried; not a boot read |
| Retired surfaces kept (SIGNALS FROZEN, outbox, signals_archive) | SIGNALS:1; CLAUDE:126 | by design, historical |
| Briefs read through digest readers; NEXUS reads load-bearing owner artifacts itself | CLAUDE:33 | by design; disclosed per pass with `digest` fallback rows |

Changed since the prior body: charter split 10/24 (52,632 → 32,230 B); STATUS rotated 12/02 to 22,783 B; ACTIVE predictions 9 → 4.

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why | Evidence |
|---|---|---|---|
| 1 | BOOT/EXECUTE/CLOSEOUT step numbers are a citation API; retired steps keep their numbers (5, 12, 13) | READS rows, packets and DOCKET cite `NEXUS:<step>` | CLAUDE:5, :32, :61 |
| 2 | Schema §4.1-§4.6 is a citation API; a change that would be amendment 13 is a Will-gated R4 re-spec sitting; only a named Will ruling passes the cap | ~31 desks write to it | CLAUDE:122; SCHEMA:151-152 |
| 3 | Cold files are verbatim crc32 blocks; edit a block and its stamp breaks; hot pointers name lines and crc32 | the rotation audit | CLAUDE:116; STATUS:5 |
| 4 | 0a rotation is audited by obligation (every live L-row, ACTIVE row, matrix row, docket row), never by bytes; to under 70% | bytes alone pass a lost obligation | CLAUDE:26 |
| 5 | Fallback cause tags: only `brief-gap` is a defect; `digest` rows excluded from 9a; a window spanning 2026-11-18 reports two periods | the rollup metric | CLAUDE:34, :56 |
| 6 | `board_log.tsv` source tokens `INBOX_<SENDER>` / `INBOX_TOPLEVEL` / `INBOX_WALTER`; `git mv`, never `mv` | the logged-already check greps it | CLAUDE:31, :35 |
| 7 | Bare `L<n>` = PREDICTIONS row; PROME rows always `DOCKET L<n>` | two numbering systems | CLAUDE:156; STATUS:11 |
| 8 | CONFIRMED holds fired legs only; forward legs go to PREDICTIONS_MONITOR | the closed-container failure | CLAUDE:118 |
| 9 | Raw signals go to WALTER's inbox, never direct | WALTER owns routing | CLAUDE:135 |
| 10 | `BRIEFS_MAP.md` `order` cell is regenerated by command, not hand-edited | | CLAUDE:121; BRIEFS_MAP:44 |
| 11 | Stamps come from `date` / `git log`, never typed | other desks grade from them | CLAUDE:70 |
| 12 | Commits use explicit pathspecs under `AGENTS/NEXUS/`; the `skipped:` line discloses, never waives | | CLAUDE:49, :66 |

Old-profile items still true and kept: LAST_COMPLETION is the handoff (now § 4); matrix and monitor are core output; cause tags (5); raw signals → WALTER (9). **Dead:** "42 B of STATUS headroom" (22,783 B now); "25 crc32 blocks" count (not re-counted; §H runs to §H41); C#2 window "PINNED … STANDS" and the non-renewable admission gate (L13 EXHAUSTED, TERMINAL, PM:27; GATES:19); "13th = re-spec, any amendment breaches the cap" without exceptions (SCHEMA:152); "L1-L7 obligation register" (rows are now L4, L10, L12, L13, L15, L16, L17); `source=INBOX_ROOT` (now INBOX_<SENDER> / INBOX_TOPLEVEL); C-36 stale in CONFIRMED (now SPLIT, CONFIRMED:30); template "last commit 6/7" (11/18); every byte figure and line anchor in the old body. Not re-verified: "Discipline I has no STATUS field".

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L5 / M, last scored 2026-12-02). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` section list (T1); CONTRACT :15-17 |
| L1 current judgment | STATUS:7, narrative gap :91-95 |
| L2 logging | PREDICTIONS_MONITOR ACTIVE :45-52 and COLD §P; `STATUS_COLD.md` §H; `board_log.tsv`; `research/<date>/RECORD.md` |
| L3 role rubric applied | EXECUTE 8 (CLAUDE:42); pass RECORDs cite Disciplines; STATUS:28 root count |
| L4 output consumed | receipts in `PROME/inbox/processed/` and consumer commits (CLAUDE:17); DOCKET L554 launches |
| L5 clean closeouts, current | LAST_COMPLETION:3 tier line; commit bodies' `skipped:` lines; STATUS:3 stamp |
| L5 mechanical QC | N/A (WQ-181 ②) |
| Conf H gate | FLEET_MAP Next_upgrade: DAEDALUS read of SCHEMA:1-7 and §4.6 against CLAUDE:122 |

## 7. Open questions / comprehension gaps

1. **Class label: settled at install.** ROSTER's ORGANIZING / SERVICE and FLEET_MAP's Utility both stand (§ 1); "Special" in the drafter's spawn note was DAEDALUS's error.
2. **Schema authority.** Whether a cap with a Will-ruled exception path is a bounded write authority is not adjudicated (FLEET_MAP Conf-H leg). I read §4.6 and the title line only.
3. **Read-cap headroom** was measured with `git cat-file -s`; I did not run `read_cap_check.py`. Three boot reads are within 431 B of the 75% trigger.
4. **Not read:** `research/`, cold-file and `CHARTER_PROVENANCE.md` bodies, `brief_health.md` past rollup #7's head, `workbook/`, `proposals/`, the 31 briefs, `archive/`. Long STATUS and PREDICTIONS cells were read to a character limit.
5. **WALTER lane:** three handoffs (SIG-W-20261202-009, -016, -017) have no `board_log.tsv` row at cutoff; they post-date the 00:35 close (LAST_COMPLETION:3), so likely pending, not a miss. Not verified by timestamp.
6. Reader B's L4 and L5 commit-message evidence was not re-read.
