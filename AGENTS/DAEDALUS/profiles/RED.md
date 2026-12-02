# Agent Profile — RED

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `MAINTENANCE.md` (top 3 entries plus targeted lines), `SCRATCH.md`, `CALENDAR.md`, `NEXUS_BRIEF.md`, `MEMORY.md`, `thesis/CHANGELOG.md` (top), the 6 `registry/` files, `docket/` (2), `workbook/` TSV headers and state counts, `scripts/closeout_check.py`, `status_mirrors.py`, `boot.py`, `schema_check.py` (docstrings and the lines cited), the 2 unprocessed inbox packets, frozen-file banners · only listed: `archive/`, `inbox/processed/`, `inbox/WALTER/`, `reports/`, `research/`, `challenges/`, `outbox/`, `handoff_WALTER/`
**Staleness:** refresh when ANY fires — the charter's `## ` section list changes (now 11: IDENTITY … ANTI-PATTERNS) · the charter's "Boot-read (whole)" set changes (now STATUS · MEMORY · CALENDAR · SCRATCH · board_log) · a file appears in or leaves `registry/` or `scripts/` · RED's FLEET_MAP class leaves Utility or its ROSTER class leaves REVIEW / QC · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && grep -c '^## ' AGENTS/RED/CLAUDE.md && grep -o '^\*\*Boot-read (whole):\*\*.\{0,120\}' AGENTS/RED/CLAUDE.md && ls AGENTS/RED/registry AGENTS/RED/scripts | tr '\n' ' ' && echo && grep -P '^RED\t' AGENTS/DAEDALUS/FLEET_MAP.tsv | cut -f2,3`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | adversarial analysis: thesis stress-testing, counter-evidence, confirmation-bias detection | `CLAUDE.md:3` |
| Class | **Utility** (FLEET_MAP at cutoff: Utility L5 M, last scored 11-18); ROSTER responsibility class REVIEW / QC (sole member) | `FLEET_MAP.tsv:22`; `PROME/ROSTER.md:51`, `:56` |
| Owns | no domain data and no domain thesis; `research/` holds counter-case work and decision trees only | `CLAUDE.md:14` |
| Produces | bull-case steelman → honest odds (hypothesis weights, counter-signal weights, falsification triggers); formal challenges | `CLAUDE.md:24` |
| Consumed by | PROME (`PROME/inbox/` packets), domain desks (`challenges/` + inbox packets), Will via PROME | `CLAUDE.md:25` |
| Write power | none across the fleet; flags only (sole exception carve-out ① packets) | `CLAUDE.md:27` |
| Cadence | EVENT-DRIVEN, owner-declared 2026-09-29 | `PROME/ROSTER.md:243` |
| Market-desk wording | RED trades nothing and holds no positions; "trade surface" is N/A, position implications route to TERRY as a tradeability read | `CLAUDE.md:157` |

## 2. File anatomy (measured at cutoff)

Tracked: **707 files, 5,912,123 B.** Top level, by folder:

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root files) | 12 | 614,356 | charter, STATUS, boot reads, logs |
| `inbox/` | 422 | 1,002,460 | 2 unprocessed at top level; rest `processed/`, `WALTER/` |
| `workbook/` | 10 | 1,056,456 | permanent record (ML 535,818 · KB 193,588 · CHALLENGES 143,639 · VX 73,945 · PREDICTIONS 50,074) |
| `reports/` | 84 | 901,441 | finished reports, verbatim STATUS folds, rotated NEXUS briefs |
| `archive/` | 58 | 766,787 | retired files, MEMORY and board_log rotations |
| `research/` | 64 | 475,956 | decision trees, specs |
| `challenges/` | 18 | 230,622 | formal challenge reports |
| `thesis/` | 4 | 217,022 | CHANGELOG 203,268; FRAMEWORK; TIMELINE (FROZEN); PREDICTIONS_README (moved notice) |
| `registry/` | 6 | 201,383 | trigger canon 135,350; SCAN view 21,591; outcome spec/grades; corrections; basis hashes |
| `scripts/` | 15 | 171,519 | 10 tools + 5 `test_*.py` |
| `docket/` | 2 | 94,819 | CATALYSTS 90,119 · WATCHLINES 4,700 |
| `handoff_WALTER/` · `outbox/` · `counter-evidence/` · `design/` | 3 · 7 · 1 · 1 | 80,219 · 59,384 · 20,503 · 19,196 | liaison history, dated memos + `outbox/kernel/`, KRE bull case, a May proposal |

Key root files:

| File | Bytes | Read how | Holds |
|---|---:|---|---|
| `CLAUDE.md` | 29,657 | spawn | rules only; reasons in `CHARTER_PROVENANCE.md` (55,060, never boot-read) |
| `STATUS.md` | 23,666 (73% of 32,550) | boot, whole | session header lines 2–6, CURRENT ASSESSMENT :10, steelman :31, counter-signals :43, falsification table :60, GEN challenge table :82, priorities, GEN tally :117, BOTTOM LINE :124 |
| `MEMORY.md` · `SCRATCH.md` · `CALENDAR.md` · `board_log.tsv` | 22,486 · 4,026 · 21,220 · 19,494 | boot, whole | lessons · handoff · catalyst narrative · signal disposition log |
| `NEXUS_BRIEF.md` | 9,225 | written at closeout | NEXUS input |
| `MAINTENANCE.md` | 168,613 | written, not boot-read | structural log, newest first |
| `OUTBOX.md` · `CHALLENGE_IMPACT_LEDGER.md` | 216,761 · 20,620 | FROZEN | history only |

## 3. Per-dimension local representation (utility floor)

| Dimension | Where it lives | Local form |
|---|---|---|
| Contract | `CLAUDE.md:22-27` | PRODUCES / CONSUMED BY / PROOF OF CONSUMPTION |
| Current judgment | `STATUS.md:10-27` | HOLD (confidence) 72 · net-bear 69, six hypotheses, every move dated and labelled MECHANICAL or DISCRETIONARY; bounds 2%–60% per hypothesis (`CLAUDE.md:163`) |
| Role rubric | `CLAUDE.md:100-115`, `thesis/FRAMEWORK.md` | three modes; WEAK/MODERATE/STRONG/COMPELLING grade with set actions; steelman section in STATUS before counter-signals |
| Structured record | `workbook/` per `workbook/SCHEMA.tsv` (column contract co-signed with WALTER, `CLAUDE.md:136`) | KB (Admiralty + `Stale_By`), VX (vectors with `Flip_If`), ML (append-only), CHALLENGES, PREDICTIONS, VX_HISTORY |
| Calibration | `workbook/PREDICTIONS.tsv` + `registry/TRIGGER_OUTCOMES.tsv` | 31 predictions: 14 CORRECT / 11 WRONG / 6 ACTIVE (`STATUS.md:118`); trigger fires graded at horizon, never at fire (`CLAUDE.md:57`) |
| Cross-agent routing | `CLAUDE.md:73`, `:157` | W8 dated packet to `PROME/inbox/`, a NEW file per state-changing ending; TERRY for tradeability; peers by inbox packet |
| Intake | `CLAUDE.md:39-49` | BOARD pull (primary) + `inbox/WALTER/` lane + general inbox; every signal logged via `board_log_append.py` |
| Closeout gate | `CLAUDE.md:75`; `scripts/closeout_check.py:13-47` | checks a–g; rc 1 and rc 2 both block the commit |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `registry/FALSIFICATION_TRIGGERS.tsv` (12 rows FT-01…12, 19 columns) | hypothesis weights by a registered `action_magnitude` (e.g. FT-02 NET-BEAR +3) | per-row `last_reviewed` column; dated text inside `state`, e.g. `exit 0-of-3 [2026-11-24]` (`:3`) | `state` lead token: `FIRED <date> obs (… EXECUTED <date>); exit armed …`; legacy tokens `UN-FIRED`, `FIRING-BANKED`, `CLASSIFIED <branch>` named as off-vocabulary residue (`MAINTENANCE.md:18`) |
| `registry/FALSIFICATION_TRIGGERS_SCAN.tsv` (GENERATED) | nothing itself; WALTER's auto-fire read of canon | line 1 banner: `# GENERATED VIEW — do not hand-edit.` + canon sha256 | copies canon `state` |
| `registry/TRIGGER_OUTCOMES.tsv` + `OUTCOME_SPEC.tsv` | whether a fire was right (proxy at horizon) | `resolve_after` / `graded_date` columns; spec line 1 `Last real data refresh: 2026-10-14` | `outcome` CORRECT / WRONG |
| `workbook/PREDICTIONS.tsv` | RED's own calls | `Timeframe` column (must parse) | `Status` RESOLVED + `Outcome` CORRECT/WRONG |
| `workbook/CHALLENGES.tsv` | a desk's thesis claim | `Resolved_Date` reused as re-review date (`CLAUDE.md:67`) | `Status` RESOLVED / RESOLVED-CONVERGED |
| `workbook/VX.tsv` | per-vector bull/bear weights | `Last_Reviewed` column; line 1 `Last real data refresh: 2026-10-14` (oldest live row, deliberate) | `Strength` FLIPPED-BEAR etc.; grade text in `Counter_Evidence` |
| `docket/WATCHLINES.tsv` | nothing (display only, no weight) | none in-row; boot.py evaluates live | STATUS prose "FIRING" |

## 4. Deviations from standard

| Item | Verdict | Evidence |
|---|---|---|
| Rules-only charter with a separate provenance file (`→ PROV L<n>` pointers) | better | `CLAUDE.md:6` |
| STATUS open-challenge table and prediction tally GENERATED between `<!-- GEN:… -->` markers; trigger table still hand-mirrored and graded by check c | better (partial) | `CLAUDE.md:66`; `STATUS.md:82` |
| Registry `state` carries three legacy off-vocabulary words; RED closed the state-token draft as unneeded on 11-26 because WALTER reads the SCAN view and evaluates thresholds itself | equivalent per RED; premise not confirmed by DAEDALUS (section 7) | `MAINTENANCE.md:18`; `STATUS.md:111` |
| `Resolved_Date` column reused as the open-row re-review date | equivalent, deliberate, parsed by boot.py | `CLAUDE.md:67` |
| Canon trigger registry 135,350 B, never a whole boot read; the SCAN view is the read surface | equivalent (by design) | `CLAUDE.md:53`, `:55` |
| Live ledgers with stale two-clock headers (VX, OUTCOME_SPEC at 10-14; WATCHLINES) owed since S73 | debt, self-declared | `SCRATCH.md` NEXT SESSION item 5; `VX.tsv:1` |
| CHANGELOG top entry is S71; S73–S75 moved no weight, so no W3 entry was owed | not a defect | `thesis/CHANGELOG.md:7`; `STATUS.md:2` |

## 5. Load-bearing context / DO NOT TOUCH

| # | Rule | Evidence |
|---|---|---|
| 1 | Workbook schema is RED's adversarial design and a column contract co-signed with WALTER; never generic-ize; verify with `schema_check.py`, never count columns in prose | `CLAUDE.md:136` |
| 2 | Hard triggers ONLY in the registry; display lines ONLY in WATCHLINES; never add display rows to the registry | `CLAUDE.md:53` |
| 3 | SCAN view is GENERATED: regenerate with `gen_trigger_scan.py --write` after any registry edit; never hand-edit | `CLAUDE.md:55`; `FALSIFICATION_TRIGGERS_SCAN.tsv:1` |
| 4 | Never parse RED TSVs with Python `csv`; split on tab (literal `"` in cells) | `CLAUDE.md:55`; `scripts/schema_check.py:27` |
| 5 | Never hand-edit between `<!-- GEN:… -->` markers; run `status_mirrors.py --write` | `CLAUDE.md:66` |
| 6 | `board_log.tsv` appended only via `board_log_append.py` (refuses past 24,412 B) | `CLAUDE.md:43` |
| 7 | Never auto-re-cut a threshold on base-rate drift; re-review the row | `CLAUDE.md:57` |
| 8 | `PREDICTIONS.tsv` is the only prediction canon | `CLAUDE.md:144` |
| 9 | Banner-line files (VX, FLOW, SCAN, OUTCOME_SPEC put a banner on line 1 and the header on line 2; PREDICTIONS has a comment on line 2): row counts need care; a naive `NR>1` miscounts | `VX.tsv:1`; `FLOW.tsv:1` |
| 10 | `outbox/kernel/submissions/*.json` are IMMUTABLE (carve-out ④) | `MAINTENANCE.md:936` |
| 11 | FT-10 grades off Cboe `SKEW_History.csv`; FT-08 core CPI deliberately unmapped in boot.py | `scripts/boot.py:83`, `:102` |
| 12 | W8: a NEW packet file per state-changing ending, never an addendum | `CLAUDE.md:73` |
| 13 | Steelman before attack; hypothesis bounds 2%–60% need a written override line to breach | `CLAUDE.md:119`, `:163` |
| 14 | New registry columns are appended LAST so positional consumers of earlier columns are unaffected | `workbook/SCHEMA.tsv:131` |
| 15 | `FLOW.tsv`, `thesis/TIMELINE.md`, `CHALLENGE_IMPACT_LEDGER.md`, `OUTBOX.md` are FROZEN; cite as history only | `CLAUDE.md:130`, `:146` |

**Dead from the old profile:** item 9 "WATCHLINES is CRLF" (converted to LF, `MAINTENANCE.md:148`; 0 CRLF TSVs at cutoff) · item 13 "VX clock 06-02 deliberate" (now 10-14) · item 6 `LAST_COMPLETION.md` (archived, `CLAUDE.md:131`) · the 41,489 B charter and STATUS 30,004 B / 92% figures · the D-1 state-token defect as an open item (closed by RED, item above) · "registry 18 columns" (19 now).

## 6. Maturity snapshot (where a grader reads; grade lives in FLEET_MAP)

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` section list (11 sections) |
| L1 current judgment | `STATUS.md:10-27` (weights, dated bases) |
| L2 logging | `workbook/ML.tsv` tail (ML-RED-347 last at cutoff); `CHALLENGES.tsv` |
| L3 role rubric applied | `STATUS.md:31-41` steelman; any recent `challenges/` report (e.g. CHG-RED-059) |
| L4 output consumed | committed `PROME/inbox/*from-RED*` packets; peer replies in `inbox/` (OTTO `c11db01dd0`) |
| L5 clean closeouts | closeout commit bodies quoting `closeout_check.py` rc 0 (S75 `7612fc11d6`); SCRATCH stamp |
| L5 mechanical-QC leg | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- **Premise of the state-token closure not confirmed.** At cutoff three files outside RED name the registry (`AGENTS/WALTER/tools/walter_doctor.py`, `PROME/tools/reads_check.py`, `scripts/read_cap_check.py`); I did not read how each uses the `state` column, so "no machine reader decides a fire on a RED state token" is RED's claim, not verified.
- **Two inbox packets unprocessed at cutoff:** OTTO's CHG-RED-059 reply (12-01 22:47, "CONVERGED on substance") arrived before the S75 closeout; STATUS still lists CHG-059 ACTIVE re-review 12/16 (`STATUS.md:90`). BOND's 12-02 FT-11 off-the-run read (`9039d5130d`) arrived after it.
- Not read: `CHARTER_PROVENANCE.md`, `thesis/FRAMEWORK.md` body, `review_debt.py`, `base_rate_review.py`, `basis_check.py`, `gen_trigger_scan.py`, test files, `handoff_WALTER/`, `design/`, any `reports/` or `research/` body. Review-debt counts and the read-cap result were not re-measured (no scripts run).
- Registry column 19 `state_detail` is declared in `workbook/SCHEMA.tsv:131`, and SCHEMA :85 lists `FIRING-BANKED` and `UN-FIRED` as allowed `state` values, so the "off-vocabulary" words are on RED's own contract. I did not run `schema_check.py`.
