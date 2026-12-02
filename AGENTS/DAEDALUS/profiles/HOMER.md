# Agent Profile — HOMER

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `CLOSEOUT.md`, `thesis/FORMAL_GRADES.md` · by head and structure: `thesis/THESIS.md` (headings, §3 to §4 heads, §8a head, §9 whole), `thesis/PREDICTIONS.tsv` (preamble, header, Status and Resolve_By of every row, text of the 5 OPEN rows), `SCRATCH.md`, `LESSONS.md`, `MEMORY.md`, `NEXUS_BRIEF.md`, `MAINTENANCE.md`, `COVERAGE.md`, `OBLIGATIONS_OTHERS.md`, `registry/{THRESHOLDS.tsv,SERVICER_WATCH.md,PREREG_2026-10_TREPP_MF_PRINT.md,FILING_LABELS.tsv}`, the four `tools/*.py` docstrings, `docket/CATALYSTS.tsv` (header, counts, rows 3, 32, 36), first two lines of every `workbook/` ledger and `LEDGER_GLOB`, HOMER rows in `PROME/registry/READS.tsv` and `PROME/GATES.tsv` · listed only: `archive/`, `reports/`, `inbox/` (incl. `processed/`), `outbox/`, `state_vectors/`, `data/series/`, cold registers beyond line 1.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the BOOT step set (1 to 11 with 6a, 6b, 9a: whole reads STATUS, SCRATCH, LESSONS; scoped reads of docket, PREDICTIONS, board_log) or the CLOSEOUT step set (1, 1b, 1c, 2, 3, 4, 4b, 5, 6) changes · (T3) `workbook/KB.tsv` or `LAST_COMPLETION.md` loses its FROZEN first line, the `thesis/` file set changes, or a root-level TRADE file appears · (T4) `THESIS.md` line 3 kill-rail stamp changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} H=AGENTS/HOMER && echo "T1 $(git show $R:$H/CLAUDE.md | grep "^## " | cut -c4-24 | tr "\n" "|")" && echo "T2 boot=$(git show $R:$H/CLAUDE.md | sed -n "/^## BOOT/,/^## CLOSEOUT/p" | grep -oE "^[0-9]+[ab]?\." | tr "\n" " ")close=$(git show $R:$H/CLOSEOUT.md | grep -oE "^[0-9]+[bc]?\." | tr "\n" " ")" && echo "T3 $(for f in workbook/KB.tsv LAST_COMPLETION.md; do git show $R:$H/$f | head -1 | cut -c1-9; done | tr "\n" "|") thesis=$(git ls-tree --name-only $R $H/thesis/ | xargs -n1 basename | tr "\n" ",") trade=$(git ls-tree -r --name-only $R $H | grep -c "^AGENTS/HOMER/[^/]*TRADE")" && echo "T4 $(git show $R:$H/thesis/THESIS.md | sed -n 3p | cut -c1-36)"`
*Values at cutoff:* T1 = 12 headings (BOOT, CLOSEOUT, Role, Scope, Key Signals, Key Thresholds, Key Data Sources, Transmission Pathways, Why This Domain Matters, State Vector Protocol, FILES, CARL Cross-References) · T2 = boot `1 2 3 4 5 6 6b 6a 7 8 9 9a 10 11`, close `1 1b 1c 2 3 4 4b 5 6` · T3 = `# FROZEN`, `# FROZEN`, thesis = FORMAL_GRADES.md, PREDICTIONS.tsv, THESIS.md, trade = 0 · T4 = `**Kill rail re-derived: 2026-09-29**`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | U.S. housing and mortgage stress: foreclosure pipeline, multifamily (GSE and CMBS books), mortgage-rate surface, builders, pricing and inventory, state housing (FL, TX, NV, CA) | CLAUDE:35, :37 |
| Class | Market (FLEET_MAP Class column picks the ladder); ROSTER responsibility class "Full domain authority" is a separate axis | CLAUDE:38; FLEET_MAP:35; ROSTER:96 |
| Book | none by charter: reaches TERRY only through thesis and data | CLAUDE:39 |
| Chain edges (peer) | → CARL (consumer transmission) · → REGINALD (Path C collateral) · → HENRY (wealth effect; packet on an HPI direction change, a real-decline record, or a HOMER metro past −20% from peak) | CLAUDE:39, :207-209 |
| Ruled ownerships | Trepp CMBS-MF row, GSE-vs-CMBS divergence, Sun-Belt MF realization; mortgage-rate surface (PMMS, 10Y-FRM spread, FHA-vs-Conv) | CLAUDE:54, :57 |
| Florida boundary | publishes no statewide Florida figure; owns metro foreclosure rates and the Miami-Dade condo cut only | CLAUDE:63 |
| Not owned | consumer interpretation (CARL), bank exposure (REGINALD), FL migration (MARCO), FL statewide (CORAL), wildfire and insurance (AEOLUS), named MF cases (CREED's case ledger) | CLAUDE:54, :60-63, :107 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 15 | 514,597 | charter, CLOSEOUT, STATUS, SCRATCH, LESSONS (index), MEMORY, NEXUS_BRIEF, COVERAGE, MAINTENANCE, OBLIGATIONS_OTHERS, LAST_COMPLETION (frozen), three cold registers, `board_log.tsv` |
| `thesis/` | 3 | 76,228 | THESIS (kill rail inside), PREDICTIONS, FORMAL_GRADES |
| `workbook/` | 15 | 915,645 | six LIVE ledgers, KB_LIVE, KB (FROZEN), SCHEMA, LEDGER_GLOB, rent roster and three monthly roster extracts |
| `registry/` | 5 | 27,824 | THRESHOLDS, SERVICER_WATCH, one PREREG, FILING_LABELS, corrections receipts |
| `tools/` | 4 | 73,397 | `threshold_scan.py`, `rent_breadth.py`, `fetch_series.py`, `filing_reader.py` |
| `docket/` | 1 | 120,908 | `CATALYSTS.tsv`, 65 rows, 62 unresolved |
| `data/` | 8 | 355,274 | `series/` dated fetches + `FETCH_LOG.tsv` (not a ledger) |
| `reports/` | 102 | 1,953,970 | session reports, grading sheets, pre-registrations, 4 filing drafts |
| `inbox/` | 283 | 793,036 | 2 top-level packets + 4 WALTER signals unprocessed at cutoff |
| `outbox/` | 6 | 31,595 | record only, not a delivery channel |
| `archive/` | 42 | 525,955 | rotated STATUS, THESIS history, charter history |
| `state_vectors/` | 5 | 29,546 | retired channel, historical |

Key sizes: `CLAUDE.md` 39,026 B (under the 50,000 B charter ceiling) · `STATUS.md` 22,750 B, 148 lines (35 B under HOMER's own soft line 22,785 B) · `LESSONS.md` 18,599 B · `THESIS.md` 21,953 B · `PREDICTIONS.tsv` 52,753 B (scoped read only).

| Question | Read |
|---|---|
| Current judgment | `thesis/THESIS.md` §1 (:10-12), adopted by Will 11/25 (§12); live values STATUS:15-90 |
| What session work is owed | SCRATCH § Due next (:18-24); docket awk (CLAUDE:13) |
| Band levels | CLAUDE:117-133 (wins); `registry/THRESHOLDS.tsv` is the transcription |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form | Rich? |
|---|---|---|---|
| Thesis | THESIS §1 paragraph; 2 core legs (C1 residential conversion, C2 MF realization) + 3 amplifiers (A1 FHA-bottom, A2 rate, A3 builder) | paragraph + per-leg kill blocks (:36-66) | yes |
| Convergence / scoring | THESIS §8a 5-point handle, re-scored at each formal grade (11/20 current); §8b join into CARL's matrix ("CARL scores its vectors; HOMER feeds") | handle + join | yes |
| Invalidation / exit | THESIS §3 frozen kill criteria; §4 pre-registered decision rule; §9 live fired-count ledger; grades of record in FORMAL_GRADES | dated, frozen, GATES-registered (`GATE-HOMER-THESIS-KILL`) | yes |
| Thresholds | CLAUDE Key Thresholds (12 live bands, 1 retired row) + rung census + reporting rule "highest UNCROSSED rung"; graded by `threshold_scan.py` over THRESHOLDS.tsv (HB-01 to HB-12) | bands with derivations and basis locks | yes |
| Predictions | `thesis/PREDICTIONS.tsv` 11 rows: 3 RESOLVED HIT (HOM-03, -04, -06), 3 RESOLVED MISSED (HOM-01, -02, -05), 5 OPEN (HOM-07 to HOM-11). Columns include `Invalidation` and `Resolve_By` | 11-column ledger | yes |
| Cross-agent routing | `NEXUS_BRIEF.md` read at peers' boot; acute packets into the recipient's `inbox/` (carve-out ①); outbox is not delivery | brief + packets | yes |

Open predictions at cutoff (every OPEN row):

| ID | Call | Conf | Resolve_By |
|---|---|---|---|
| HOM-07 | ICE First Look Oct: FC sales YoY below +10.0% | 55% | 2026-12-15 |
| HOM-08 | ICE First Look Oct: FC starts YoY above 0.0% | 60% | 2026-12-15 |
| HOM-09 | NAR Nov existing-home sales first print below 3.65M SAAR | 88% | 2026-12-31 |
| HOM-10 | Case-Shiller National NSA Oct annual gain at or below +2.0% | 60% | 2027-01-31 |
| HOM-11 | Freddie MF DQ Nov 0.62% or higher | 60% | 2027-01-31 |

Changed since the prior body: the ledger went from 2 rows to 11; HENRY and TERRY now receive packets (STATUS:148).

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` §3, §4, §9 | the thesis: both cores killed ⇒ FALSIFIED; one core ⇒ PARTIAL | line 3 `**Kill rail re-derived: 2026-09-29** · **Criteria FROZEN from this commit**`; §9 entry heads `### 2026-11-25 — prints since the 11/20 grade` | §9 per-leg `N / 3` or `N / 4`; summary `LITERAL FIRED-COUNT: 0 of 5 legs` (:169) |
| `thesis/FORMAL_GRADES.md` | grade of record per formal grade (frozen blocks) | `## 10. FORMAL GRADE — 2026-11-20` | `0 of 5 legs KILLED (4 NOT FIRED, 1 UNGRADED)`; next block 2027-02-20 |
| `thesis/PREDICTIONS.tsv` | each HOM row via its `Invalidation` column (early-kill arms) | `Date_Made` column; line 1 preamble dated 2026-07-12 | Status `RESOLVED HIT <date>` / `RESOLVED MISSED <date>`; Date_Resolved and Outcome stay empty while one arm of a two-arm kill has fired (STATUS:142) |
| `registry/SERVICER_WATCH.md` | any class A to G ⇒ 🟠→🔴 plus REGINALD note | line 3 `Moved 2026-11-25 from docket/CATALYSTS.tsv row 3` | firings on the docket row 3 and STATUS:33 (`CLASS A FIRED AGAIN 2026-11-16`) |
| `registry/THRESHOLDS.tsv` | band rungs (incl. rent breadth, national FC starts) | per-row `reading_as_of` | scan prints highest uncrossed rung or `NO UNCROSSED RUNG`; STALE / UNGRADED / NEAR flags |
| `registry/PREREG_2026-10_TREPP_MF_PRINT.md` | outcome buckets for reading Trepp MF prints (not kill criteria) | `**Written:** 2026-10-28` | dated grading record appended under §5 |
| Dead instruments | `$160B+`/`$270B+` MF wall (kill on sight); FL Foreclosures YoY (retired 2026-07-31) | CLAUDE:82, :125 | do not scan as live |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Kill rail inside the thesis file; grades of record split to FORMAL_GRADES | THESIS:3; FORMAL_GRADES:3 | better (one frozen letter, GATES-mirrored) |
| Charter calls PREDICTIONS "~36 KB"; READS.tsv says "~41 KB"; measured 52,753 B | CLAUDE:23; READS:739 | debt: stale figure in two places; the read itself is correctly scoped |
| BOOT numbering runs 6, 6b, 6a | CLAUDE:16-19 | cosmetic debt; order of execution is the printed order |
| STATUS sits 35 B under its own soft line; the binding check is CLOSEOUT 1b's one-liner, not `read_cap_check` | CLOSEOUT:12-13 | fragile but governed: next session's write-back must rotate |
| LESSONS hot index carries a dated re-measure "by 2026-12-02" (docket row 36) | LESSONS:6; CATALYSTS:36 | due on the cutoff day; not done at cutoff |
| Six LIVE ledgers keep prior headers on line 2 so the staleness reader sees one clock | PIPELINE.tsv:2 | resolved (old two-clock debt dead) |
| Docket is 120,908 B with 62 unresolved rows; `reports/` actions are reachable only through a docket row | CLAUDE:249 | equivalent by design; awk enumeration is the control |
| No TRADE surface | CLAUDE:39 | by design |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it matters | Evidence |
|---|---|---|---|
| 1 | THESIS §3 criteria frozen; only §9 changes at a print | re-wording a criterion voids the pre-registration | THESIS:3, :154 |
| 2 | FORMAL_GRADES blocks frozen; never a new print there | grade-of-record integrity | FORMAL_GRADES:3 |
| 3 | Re-levelling a pinned rung is a Will-gated retune; rent roster change is a re-spec; FL ratio band annual-only | band calibration rules | CLAUDE:142, :144, :175 |
| 4 | CLAUDE Key Thresholds wins over THRESHOLDS.tsv | registry is a transcription; "THIS FILE MOVES NOTHING" | THRESHOLDS.tsv:2 |
| 5 | `board_log.tsv` never rotated; membership test is a grep | a whole read truncates the tail where new signals sit | CLAUDE:24 |
| 6 | `workbook/KB.tsv` FROZEN; new rows go to KB_LIVE | row-ID contract with CARL's KB | KB.tsv:1; MEMORY:19 |
| 7 | `state_vectors/corrected/` is a retrieval hazard | holds one withdrawn SV | CLAUDE:222; MEMORY:20 |
| 8 | `LESSONS.md` is an index; full text in crc-pinned cold registers | rewriting the cold file breaks the pin | LESSONS:5 |
| 9 | PREDICTIONS line 1 preamble (CRL-06/23 stay CARL's) | ownership ruling | PREDICTIONS:1 |
| 10 | `SERVICER_WATCH.md` is the trigger's single home, moved verbatim | Will-gated; read before grading a servicer event | CLAUDE:255 |
| 11 | `fetch_series.py` writes only `data/series/`; `filing_reader.py` writes one DRAFT and `FILING_LABELS.tsv` only via its `confirm` | tools grade nothing by Will's scope | fetch_series:5; filing_reader:6; CLAUDE:257 |
| 12 | PREREG files and the 9/29 PMMS pre-registration card are frozen on commit | value is the date | PREREG:4 |
| 13 | Retired figures stay dead: MF wall `$160B+/$270B+`, FL YoY band, Google Trends | kill on sight | CLAUDE:82, :114, :125 |
| 14 | No statewide Florida figure | CORAL rules | CLAUDE:63 |
| 15 | CLOSEOUT step numbers stay citable | other surfaces cite them | CLAUDE:31 |

Old-profile items that are **dead**: "no no-book clause" (charter now declares it, CLAUDE:39); "HENRY never" and "TERRY none since 7/24" (packets 12/01, STATUS:148); "desk dark since 10/19" (sessions through 12/01); "no READS.tsv row" (32 HOMER rows, READS:717-747); "eight files absent from the FILES table" (table now lists them, CLAUDE:258-263); two-clock ledger header debt (fixed, PIPELINE.tsv:2); the spread "Wednesday 10Y" wording (now the survey-matched 10Y, STATUS:53-54); NEXUS VIEW ceiling item (not re-verified, dropped).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / H at the cutoff, Last_scored 2026-11-18). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | charter sections (T1); 39,026 B |
| L1 current judgment | THESIS:10-12 (§1 paragraph); STATUS BOTTOM LINE :146-148 is a session log |
| L2 logging | six LIVE ledger line-1 clocks; PREDICTIONS `Date_Made` |
| L3 convergence | THESIS §8a/§8b (:127-153) |
| L3 exit rules | THESIS §3-§4 (:34-93), §9 (:154-169) |
| L3 predictions resolving | PREDICTIONS Status column (6 resolved on dates) |
| L3 dated falsification | § 3b rows; next grade 2027-02-20 (docket row 32) |
| L4 trade leg | no book by charter (CLAUDE:39) and signals reach consumers |
| L4 signals flowing | NEXUS_BRIEF; peer `inbox/processed/*from-HOMER*` |
| L5 clean closeouts | `CLOSEOUT.md` whole; SCRATCH:1; STATUS bytes vs 22,785 B |
| L5 mechanical QC | N/A (WQ-181 ②) |

`upgrades/HOMER_CARD.md` exists at the cutoff and was not re-read.

## 7. Open questions / comprehension gaps

1. **L5 closeout read** is DAEDALUS's own owed work (FLEET_MAP Next_upgrade): whether same-day self-corrections (11/25 chain) count as clean. Not judged here.
2. **Unprocessed at cutoff**: DAEDALUS gate-basis sweep #4 packet (`GATE-HOMER-THESIS-KILL`), PROME 12/02 packet, and four WALTER signals `SIG-W-20261202-014/-020/-031/-033` not in `board_log.tsv`; all post-date the 12/01 closeout.
3. **Reader F correction**: it said HOMER has no READS.tsv row; it has 32 (READS:717-747).
4. **Not read**: workbook ledger bodies, docket rows beyond 3/32/36, THESIS §1 to §8 bodies beyond heads, LESSONS rows, cold registers, `reports/`, `archive/`, inbox packets, the tools' code beyond docstrings, `upgrades/HOMER_CARD.md`.
5. **Plan of record**: keep-or-delete decision on `fetch_series.py` by the end of the December refreshes (SCRATCH:28); a structural trigger if it is deleted.
