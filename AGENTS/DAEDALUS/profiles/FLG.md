# Agent Profile — FLG

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `workbook/EXIT_PROTOCOL.md` (headings, Q3 RE-DERIVATION table, K-4, BIDIRECTIONAL FLIP, re-derivation log), `TRADE.md` (whole, 47 lines), `workbook/PREDICTIONS.tsv` (header, all 3 rows), `workbook/KB.tsv` (header, Status and Stale_By counts), `workbook/TRIGGERS.tsv` (header, row IDs), `workbook/{MI3_FLG,NONACCRUAL_FLOW,MATURITY_WALL,RGB_GUIDELINES}.tsv` (headers), `THESIS.md`, `CALENDAR.md`, `NEXUS_BRIEF.md`, `inbox/PROTOCOL.md` (heads and headings), `boot.py` (docstring, functions, exit paths), `scripts/ffiec_pull.py` (docstring), `scripts/extract_filings.py` (head; it has no docstring), `board_log.tsv`, `registry/corrections_receipts.tsv` (heads) · listed only: `archive/`, `inbox/processed/`, `inbox/WALTER/processed/`, `sources/`, `reports/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes (13 headings today) · (T2) the spawned-mode boot card's desk read set changes (today: `CLAUDE.md`, `STATUS.md`, `workbook/TRIGGERS.tsv`) · (T3) the `workbook/` file set changes, or any workbook TSV's first line stops starting `# LIVE` · (T4) `TRADE.md` line 3 stops reading LIVE, its `> FROZEN` position banner is removed, or `EXIT_PROTOCOL.md` loses its `**Kill rail re-derived:` line · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} H=AGENTS/FLG && echo "T1 $(git show $R:$H/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$H/CLAUDE.md | grep -o 'Then read:\*\* .*' | grep -oE '`AGENTS/FLG/[^`]+`' | tr '\n' '|')" && echo "T3 $(git ls-tree --name-only $R $H/workbook/ | sed 's#.*/##' | tr '\n' '|') first-lines=$(for f in $(git ls-tree --name-only $R $H/workbook/ | grep 'tsv$'); do git show $R:$f | head -1 | cut -c3-6; done | sort | uniq -c | tr -s ' ' | tr '\n' '|')" && echo "T4 trade_line3=$(git show $R:$H/TRADE.md | sed -n 3p | cut -c5-8) frozen_banners=$(git show $R:$H/TRADE.md | grep -c '^> FROZEN') stamp=$(git show $R:$H/workbook/EXIT_PROTOCOL.md | grep -c '^\*\*Kill rail re-derived:')"`
*Values at cutoff:* T1 = 13 headings, BOOT CARD through BOTTOM LINE · T2 = `AGENTS/FLG/CLAUDE.md`, `AGENTS/FLG/STATUS.md`, `AGENTS/FLG/workbook/TRIGGERS.tsv` · T3 = EXIT_PROTOCOL.md + 7 TSVs (KB, MATURITY_WALL, MI3_FLG, NONACCRUAL_FLOW, PREDICTIONS, RGB_GUIDELINES, TRIGGERS), 7 LIVE · T4 = LIVE, 1, 1.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Flagstar Bank, N.A. (NYSE: FLG), RSSD 694904, CIK 0000910073; one legal entity since the October 2025 holdco merger | CLAUDE:37 |
| Mechanism owned | NYC rent-regulated multifamily repricing → CRE concentration → nonaccrual formation → reserve adequacy → capital | CLAUDE:41 |
| Class | Market; "PRINT-DRIVEN SINGLE-NAME SPECIALIST" (wakes on filings and named triggers) | CLAUDE:3; ROSTER:108 |
| Map grade | L4 / M (FLEET_MAP row; not restated here). STATUS still self-describes L3 | STATUS:7 |
| Parent / seam | REGINALD owns the cohort view and the matrix; FLG owns FLG depth; tie-break is the primary | CLAUDE:157 |
| Not owned | cohort ranking, WAL, OZK, CRE as a sector, private credit, rates, funding stress, trade execution | CLAUDE:56 |
| Thesis now | bear case = a $155M specific reserve (5.5%) on a $2.8B nonaccrual book that leans on a refinance channel the bank does not control; concentration and nonaccrual level both improving | STATUS:27, :35 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 8 | 114,051 | `CLAUDE.md`, `STATUS.md`, `THESIS.md`, `TRADE.md`, `CALENDAR.md`, `NEXUS_BRIEF.md`, `boot.py`, `board_log.tsv` |
| `workbook/` | 8 | 265,657 | kill rail + 7 TSV ledgers (KB 164,934 B is most of it) |
| `reports/` | 9 | 121,425 | dated analyses; the Q3 pre-print frame is frozen |
| `scripts/` | 2 | 8,060 | `ffiec_pull.py`, `extract_filings.py` |
| `registry/` | 1 | 1,017 | `corrections_receipts.tsv` |
| `inbox/` | 71 | 163,594 | `PROTOCOL.md` + `processed/` + `WALTER/processed/`; no unprocessed packet at cutoff |
| `outbox/` | 1 | 0 | `.gitkeep` only |
| `sources/` | 37 | 1,608,802 | EDGAR text, FFIEC CDR facsimiles, OCC order |
| `archive/` | 20 | 92,790 | rotated STATUS blocks, charter history, rotated thesis and trigger notes |
| **Total** | 157 | 2,375,396 | |

Key sizes: `CLAUDE.md` 21,929 B (203 lines) · `STATUS.md` 21,900 B (162 lines; 67% of the 32,550 B read cap) · `THESIS.md` 31,530 B · `workbook/EXIT_PROTOCOL.md` 42,566 B · `boot.py` 10,221 B.

| Question | Read |
|---|---|
| Current judgment | STATUS § START HERE (:25-38), channel table :29-36; BOTTOM LINE :160 |
| Kill / falsification | `workbook/EXIT_PROTOCOL.md` § Q3 RE-DERIVATION (:18-31) and § BIDIRECTIONAL FLIP (:228) |
| Predictions | `workbook/PREDICTIONS.tsv` (3 rows); STATUS :93-101 |
| Wake clock | `workbook/TRIGGERS.tsv` (12 rows, T-01..T-12; T-13 retired); `CALENDAR.md`; STATUS § WHAT WAKES ME NEXT :107 |
| Trade | `TRADE.md` re-arm table A–D (:16-21) |
| Session record | STATUS top session block (:11-21); older blocks are rotation pointers :130-156 |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `THESIS.md` v1.0.6 (version header :3); compact form STATUS § START HERE | one-paragraph thesis, mechanism, three open questions, Independence section, version log | yes |
| Convergence / scoring | STATUS channel table :29-36 (Level / Trajectory / Read per channel); composite lives in REGINALD's matrix | charter asks 5-point score + Independence column (CLAUDE:165); the STATUS table carries arrows, not a 5-point column | partial |
| Invalidation / exit | `workbook/EXIT_PROTOCOL.md` K-1..K-4 + confirm legs + bidirectional flip | per-leg table: fires-from state, instrument, kill condition, what HEALTHY looks like | yes |
| Thresholds | `workbook/TRIGGERS.tsv` = wake prompts, not gates (CLAUDE:103); gates only in `PROME/GATES.tsv` | STATUS:89 "ZERO LIVE; one TERMINAL" (GATE-FLG-T08) | by design thin |
| Predictions | `workbook/PREDICTIONS.tsv` | enum OPEN/HIT/MISS/VOID/STUCK (CLAUDE:130); FLG-01 OPEN (Resolve_By 2027-03-15), FLG-02 and FLG-03 HIT | yes, n=3 |
| Cross-agent routing | CLAUDE § CROSS-AGENT ROUTING send table :144-153; `TRADE.md` re-arm table for TERRY; `NEXUS_BRIEF.md`; `board_log.tsv` for WALTER receipts | packets committed under carve-out ① (CLAUDE:140) | yes |

Changed since the prior body: grade, kill stamp, prediction states and the TRADE surface all moved; the prior body predated the first grade.

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` | K-1 thesis-kill (multifamily HFI rising 2 filed quarters AND nonaccrual rate falling); K-2 (RESOLVED, retained); K-3 repair kill (UNSET, re-justified); K-4 mechanism kill (RGB guideline ≥ 6.0% at 2 votes AND MF nonaccrual falling); confirm leg (coverage < 31.04%, SATISFIED and spent) | line 3: `**Kill rail re-derived: 2026-11-07 (FLG, Q3-2026 10-Q session, ...` | `State 11/07` column of the Q3 RE-DERIVATION table (:22-29): NOT FIRED · RESOLVED · UNSET · SATISFIED, each with a next dated test; dated row in the Re-derivation log (:267) |
| `workbook/PREDICTIONS.tsv` | FLG-01 (H2-2026 formation < $600M; If_Falsified_Action on the row) | line 1: `# LIVE — Last real data refresh: 2026-11-07 ...`; per row `Resolve_By` | `Status` cell HIT / MISS / VOID / STUCK + `Date_Resolved` + `Outcome` |
| `TRADE.md` re-arm table | reading D (K-1 fires) stands any downside idea down | line 3 banner: `re-arm table updated 2026-11-07` | `State 11/07` column: `FIRED <date>` or `NOT FIRED` |

`workbook/TRIGGERS.tsv` is not a falsification surface: its rows are wake prompts (TRIGGERS:4). `THESIS.md` carries no kill of its own; it points to the rail.

## 4. Deviations from standard (+ why)

| Deviation | Verdict |
|---|---|
| Kill rail lives in `workbook/EXIT_PROTOCOL.md`, not in STATUS or THESIS | better: one dated surface the sweep reads by its in-content stamp (CLAUDE:116) |
| Falsifying direction of the bidirectional flip is UNSET (EXIT:237); K-3 UNSET | equivalent, declared: six candidates failed base-rating; the desk argues the base-rate requirement assumes one regime (STATUS:65). A declared UNSET is an answer, not a gap, but it means only the confirm direction can fire today |
| Confirm leg's 31.04% level is spent and no successor is registered (EXIT:28) | debt, named by the desk: "any successor level is a rail change, not made here" |
| KB uses a desk-local `CONFIRMED` status (26 rows) alongside ACTIVE/STALE/SUPERSEDED/OPEN | debt: 16 rows (14 CONFIRMED, 2 OPEN) are past `Stale_By`, oldest 2026-10-23 (KB-FLG-068, -074, -081 among them); a scan keyed on ACTIVE sees 0 |
| Quarterly ledgers marked "EXPECTED-STALE BY CONSTRUCTION" with a `Cadence: SCHEDULED next_due=` line (MI3:2,5) | equivalent: correct two-state handling |
| Convergence state carries arrows, not the 5-point score the charter itself asks for (CLAUDE:165) | debt, minor; the composite is REGINALD's by design |
| `scripts/extract_filings.py` has no docstring; its contract lives only in the charter FILES table (CLAUDE:190) | debt, minor |
| STATUS line 7 says L3; TRADE.md line 3 lists only readings A and B as fired, while reading C fired 11/07 (TRADE:20) | debt: self-description lags the record |

## 5. Load-bearing context / DO NOT TOUCH

1. **Denominator discipline is the charter's spine** (CLAUDE:72-85). SR 07-1 = construction + multifamily + non-owner-occupied NFNR over **total risk-based capital** (CLAUDE:78). Coverage = ACL over **nonaccrual**, graded on the **10-Q basis**; grading on the Call Report basis flips FLG-02 (CLAUDE:80).
2. **The October 2025 entity break** inside the seed series: any comparison spanning 2025Q3/2025Q4 is a basis change (CLAUDE:85).
3. **`Kill rail re-derived:` stamp at EXIT_PROTOCOL:3** is what the Falsification Freshness Sweep dates from, never mtime (CLAUDE:116). Keep it on its own bold line.
4. **K-1 is listed first deliberately and reads multifamily HFI dollars, not total loans** (EXIT:37, :42); the 8/28 re-cut fixed a construct-validity defect (EXIT:52). Do not re-key it to `total_loans_k`.
5. **K-4's comparator carries its base rate** ("base rate 0 of 5 post-HSTPA votes", EXIT:188). Never compress it to a bare threshold. *(Kept from the old profile; verified.)*
6. **FLG-01's threshold ($600M) is frozen; only its confidence was amended pre-print** (STATUS:101). Do not void or re-level it.
7. **TRIGGERS.tsv rows are prompts, not gates** (CLAUDE:103, TRIGGERS:4). A trigger that must wake an idle FLG needs a `PROME/GATES.tsv` row (CLAUDE:95). No live FLG gate exists today (STATUS:89).
8. **TRADE.md's position section is FROZEN** (TRADE:8); position truth is `FORGE/STATUS.md` and Will's broker. FLG proposes no trade (TRADE:14).
9. **REGINALD seam:** REGINALD owns the cohort view and the `VX-REG-6.03` ladder (STATUS:103); FLG's T-07 is backup only.
10. **Exclusions register with two NO OWNER rows** (MSR residual, governance/capital event) (CLAUDE:64-65). Removing them hides a known blind spot.
11. **boot.py rc contract** 0 quiet / 1 REVIEW / 2 leg failed; rc 2 is never quiet (boot.py:23-26).

Old-profile items: K-4 comparator, in-content stamp, quarterly EXPECTED-STALE ledgers, REGINALD boundary and the struck first-live-session banner (STATUS:5) are still true. **Dead:** "L3 (M)"; "Kill rail re-derived: 2026-08-28"; "3 OPEN rows, first grade 2026-11-06"; "PREDICTIONS.tsv (9)"; "no confirmed reader-side consumption" (TERRY recorded a PASS on reading C, `AGENTS/TERRY/research/2026-11-08_wq650-pass/IDEAS.md:35`, and NO CARD on the 11/29 packet, `AGENTS/TERRY/research/2026-11-29_fix-now/TABLE.md:3`); "does FLG need a TRADE surface" (it has one).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / M at this cutoff). No `upgrades/FLG_CARD.md` exists. Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1 list) |
| L1 current judgment | STATUS § START HERE :25-38; top session block :11-21 |
| L2 structured record | `workbook/KB.tsv` (134 rows, newest KB-FLG-133/134); `NONACCRUAL_FLOW.tsv`; `MI3_FLG.tsv` |
| L3 convergence | STATUS:29-36; REGINALD matrix for the composite |
| L3 exit rules | EXIT_PROTOCOL:18-31 (every leg with a state and next dated test) |
| L3 predictions resolving | PREDICTIONS.tsv Status column (FLG-02, FLG-03 HIT) |
| L3 dated falsification | § 3b rows; EXIT_PROTOCOL:3 stamp |
| L4 trade leg | TRADE:16-21 re-arm table; TERRY decisions at IDEAS.md:35 and TABLE.md:3 |
| L4 signals flowing | CLAUDE:144-153 send table; `NEXUS_BRIEF.md`; `board_log.tsv` |
| L5 clean closeouts | KB rows past Stale_By by any non-retired status; STATUS:7 and TRADE:3 self-description; STATUS bytes vs 32,550 B |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- **Not read:** `THESIS.md` body past its headings; EXIT_PROTOCOL K-2 and K-3 bodies (:60-181) beyond headings; the nine `reports/` files; KB row contents beyond Status and Stale_By; `NEXUS_BRIEF.md` and `CALENDAR.md` past their heads.
- **Not verified by running:** no script was run. `boot.py` calls the shared `ledger_staleness.py` twice, once with `--trade` (boot.py:193-194), so TRADE.md is in its staleness scope; whether that script parses TRADE.md's banner as LIVE was not checked.
- **Open design question:** whether the 16 past-Stale_By CONFIRMED/OPEN KB rows are rot or settled facts that need no expiry; the desk has not said. Whether `CONFIRMED` should become a fleet token or be mapped to ACTIVE is a vocabulary call above FLG.
- **Open design question:** the confirm leg has no successor level and the falsify direction is UNSET, so between now and the FY2026 10-K (~2027-03-01) no rail leg can produce a new fired state except K-1 (earliest Q1-2027 10-Q, EXIT:24) and K-4 (2027 RGB vote).
- The FFIEC token expiry (2027-01-31, STATUS:117) sits before the T-01 Q4 Call Report pull; not a design defect, but a dependency a maintainer should know.
