# Agent Profile — OZK

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `TRADE.md` · by head and structure: `CHARTER_REFERENCE.md`, `THESIS.md` (header and § WHAT WOULD INVALIDATE whole), `workbook/PREDICTIONS.tsv` (header, all row states), `workbook/KB.tsv` (header, status counts, Stale_By count), `workbook/KB_INDEX.md`, `workbook/README.md`, `LESSONS.md`, `CALENDAR.md`, `MEMORY.md`, `INDEX.md`, `POSITIONS.md`, `CHANGELOG.md`, `MAINTENANCE.md`, `REGINALD_CHANNEL.md`, `SCENARIOS.md`, `WEAKNESSES.md`, `TODO.md`, `IQHQ_PLAYBOOK.md` (headings), `scripts/boot.py` and `scripts/flng_watch.py` (docstrings and checks) · only listed: `archive/`, `inbox/processed/`, `inbox/WALTER/processed/`, `outbox/delivered/`, `raw/`, `sources/`, `historical/`, `research/`, `reports/`, the four subdomain folders.
**Staleness:** refresh when ANY fires — the charter's `## ` section list changes · the boot read set (STATUS, LESSONS, CALENDAR, MEMORY, then `scripts/boot.py`) changes · a file appears in or leaves `scripts/`, or the FROZEN banner on `TRADE.md` or `POSITIONS.md` is lifted · the numbered item set in `THESIS.md` § WHAT WOULD INVALIDATE (now 1–8) changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && git show HEAD:AGENTS/OZK/CLAUDE.md | grep '^## ' | tr '\n' '|'; echo; git show HEAD:AGENTS/OZK/CLAUDE.md | grep -oE '^[0-9]+[a-z]?\. \*\*Read `[A-Za-z_]+\.md`' | tr '\n' ' '; echo; git ls-tree --name-only HEAD AGENTS/OZK/scripts/ | tr '\n' ' '; echo; for f in TRADE POSITIONS; do printf "$f FROZEN: "; git show HEAD:AGENTS/OZK/$f.md | grep -c '^> FROZEN'; done; git show HEAD:AGENTS/OZK/THESIS.md | grep -oE '^\*\*[0-9]+\. ' | tr -d '*. \n'; echo`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Bank OZK (ticker OZK, FDIC cert #110), single-name bank specialist | `CLAUDE.md:3` |
| Class / roster | Market; ACTIVE (revived 2026-07-18, moved dormant → ACTIVE 2026-07-22) | `PROME/ROSTER.md:106`, `:139` |
| Role in chain | Directed edge OZK → REGINALD (single-name print and credit reads); OZK is one row in REGINALD's convergence matrix | `AGENTS/_NETWORK.md:103`; `CLAUDE.md:169` |
| Thesis now | RESERVOIR v1.7, conviction LOW (cut from HIGH 2026-10-22, WQ-483); residual = OREO marks untested by sales, an earnings drag, not a capital event | `THESIS.md:3`; `STATUS.md:5` |
| Spawnable by | PROME (spawned-mode boot card) or a direct launch | `CLAUDE.md:25-27` |
| What it is for | Owning one bank deeply: RESG problem credits, IQHQ/RaDD record, sub-notes call watch, insider filings at FDIC (not EDGAR) | `CLAUDE.md:11`, `:19` |

*Changed since the prior body:* conviction is LOW, not HIGH; the RaDD catalyst is removed (executed Dec-2029 extension, 10/9).

## 2. File anatomy

Tracked at the cutoff: **448 files, 93,006,246 B**. Root: 23 files, 482,966 B.

| Top-level folder | Files | Bytes | Read how |
|---|---|---|---|
| `raw/` | 53 | 69,327,799 | list only (PDFs: 8-K bundles, 10-Qs) |
| `sources/` | 144 | 21,112,782 | list only |
| `archive/` | 32 | 774,525 | list only, never boot-read |
| `research/` | 45 | 405,833 | on demand (`research/threads/`) |
| `workbook/` | 9 | 313,727 | KB, PREDICTIONS, scoring cards, Call Report series |
| `inbox/` | 84 | 193,358 | all processed at cutoff (root holds `.gitkeep`, `processed/`, `WALTER/processed/`) |
| `outbox/` | 26 | 96,627 | root holds only `.gitkeep`; 25 in `delivered/` |
| `reports/` | 5 | 72,866 | dated reads (Q3 10-Q, catch-up, self-sweeps) |
| `PRIVATE_CREDIT/` · `GEOGRAPHY/` · `INSIDERS/` · `LIFE_SCI/` | 5 · 5 · 5 · 3 | 55,706 · 46,374 · 35,100 · 25,611 | subdomain STATUS files, touched when worked |
| `historical/` | 6 | 35,604 | list only |
| `scripts/` | 2 | 25,918 | `boot.py`, `flng_watch.py` |
| `registry/` | 1 | 1,450 | `corrections_receipts.tsv` |

| Key file | Bytes | Holds |
|---|---|---|
| `CLAUDE.md` | 21,193 | hot charter (boot, close checklist, scope, thresholds) |
| `CHARTER_REFERENCE.md` | 10,186 | cold half: MI3 retraction record §1, doc-ownership table §2, file map §3 |
| `STATUS.md` | 24,561 (119 lines) | live dashboard; 75.5% of the 32,550 B read cap |
| `THESIS.md` | 40,961 | RESERVOIR thesis, invalidation items 1–8 and state table |
| `workbook/KB.tsv` | 197,551 | 281 rows, 13 columns incl. `Status` and `Stale_By` |
| `workbook/PREDICTIONS.tsv` | 22,588 | OZK-01..12 |
| `TRADE.md` | 6,925 | FROZEN Now table + live Candidate-idea route → TERRY |
| `INDEX.md` | 16,073 | cold-spawn entry point; mirrors thesis version and KB count |

*Changed since the prior body:* outbox root is drained (old item 2 is gone); STATUS is 119 lines, not 163.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `THESIS.md` (version header L3); identity line carries no figures (`CLAUDE.md:13`); history in `CHANGELOG.md` | RESERVOIR mechanism sections + "WHAT WOULD INVALIDATE" | Rich |
| Convergence / scoring | Delegated: REGINALD's matrix scores OZK 2 (`AGENTS/REGINALD/STATUS.md:54`); desk-side weights in `SCENARIOS.md` (Bear 20 / Base 50 / Bull 28 / Tail 2, EV $48.56) | "you are one row in theirs" | Equivalent by charter |
| Invalidation / exit | `THESIS.md:168-206` items 1–8 with a state table; Signal Dashboard kill line NCO ≤55bps (`STATUS.md:71`) | "Concentrated kill criteria", FIRED / FIRED-LITERAL / UNKNOWN tokens | Rich |
| Thresholds | `CLAUDE.md:184-195` (send table: price <$45 / <$40, past-due, classified, IQHQ reserve, sub-notes call); `STATUS.md:65-79` Signal Dashboard | "Watch Level / Fires" columns | Rich |
| Predictions | `workbook/PREDICTIONS.tsv` (header L18): 12 rows, 6 OPEN (02, 03, 04, 09, 11, 12), 6 RESOLVED; RESOLVE_BY tokens only on 10–12 | two-clock header L2 | Rich |
| Knowledge base | `workbook/KB.tsv`: 281 rows; Status ACTIVE 245 · SUPERSEDED 29 · REFUTED 2 · CORRECTED 2 · LIVE 2 · ACTIVE_PARTIAL 1; 146 ACTIVE rows past `Stale_By` (recounted here) | `KB-OZK-xxx`; groups in `KB_INDEX.md` | Rich, upkeep owed |
| Trade leg | `TRADE.md:18-30` Candidate-idea route (NOT-FIRED/FIRED label, triggers); Now table FROZEN 2026-11-29 (`TRADE.md:9`) | evidence only; TERRY builds, Will approves | Present, currency weak |
| Cross-agent routing | `REGINALD_CHANNEL.md` top entries (directed edge, WQ-484), `PROME/inbox/` memos, recipient inboxes (carve-out ①) | `CLAUDE.md:58`, `:73` | Rich |
| Dated falsification | `CALENDAR.md` (NOV / DEC 2026, Q4 PRINT, OWED CHECKS sections); `STATUS.md:85-91` | forward-only table | Rich |

*Changed since the prior body:* predictions grew to 12 rows with RESOLVE_BY tokens; KB is 281 rows, not 229.

## §3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `THESIS.md` § WHAT WOULD INVALIDATE (L168-206) | Items 1–5 (pre-Q3, spent or near-spent); items 6–8 test the v1.7 residual; 6 + 7 together = desk proposes retiring RESERVOIR to Will (L192) | L170 "Section stamped 2026-10-22"; L194 "rows 6–8 stamped 2026-11-07" | State column token: `FIRED 2026-11-07` (item 8), `FIRED-LITERAL` (1), `UNKNOWN on the letter` (6), `OPEN, not fired` (7) |
| `workbook/PREDICTIONS.tsv` | OZK-xx confidence and status; OZK-09 resolver choice is Will's (`STATUS.md:97`) | L2 `# Last real data refresh: 2026-11-11` | `Status` = RESOLVED + `Date_Resolved` + `Outcome` |
| `STATUS.md` Signal Dashboard (L65-79) | Watch levels incl. NCO ≤55bps kill-§2 | per-cell `[date]`; header L3 `**Updated:** 2026-11-29` | `Fires` column text |
| `CLAUDE.md` CROSS-AGENT SIGNALS (L184-195) | Threshold fires that page REGINALD / PROME / BROCK / CREED | none in-content (charter) | packet to recipient inbox + row in `AGENTS/SIGNALS.md` (L123-126) |
| `TRADE.md` triggers (L30) | Bear-side idea triggers; invalidation 6 + 7 as the case for no short | none dated beyond `## Now (2026-10-22)` (FROZEN) | TERRY packet labelled NOT-FIRED / FIRED |
| `WEAKNESSES.md` | Living counter-argument (C1–C10) | L2 "Last updated: 2026-10-22" | single invalidation item fired is recorded here (`THESIS.md:192`) |

`IQHQ_PLAYBOOK.md` §3–§4 is a pre-outcome record and §6 is RETIRED (L243): not a live surface.

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| Convergence matrix owned by REGINALD, not the desk | Equivalent (one source of truth) | `CLAUDE.md:169` |
| Charter's STATUS cap is 250 lines; the binding fleet cap is 32,550 B and STATUS is 24,561 B (75.5%) | Debt: the local cap is not the one that binds | `CLAUDE.md:140` |
| `KB_INDEX.md` group lists lag rows 264–279; the header says so ("owed") | Debt, self-declared | `workbook/KB_INDEX.md:3` |
| 146 ACTIVE KB rows past `Stale_By`; 58 ACTIVE rows carry a blank `Stale_By` and 12 carry prose | Debt | `STATUS.md:3`; recount at cutoff |
| `KB.tsv` header "Last reviewed: 2026-08-28" (227 rows) under a 2026-11-29 data refresh | Debt: review clock not advanced | `workbook/KB.tsv:7` |
| `boot.py` inlines its catalyst list, hand-synced to CALENDAR; entries from July remain | Debt (docstring names the planned decomposition) | `scripts/boot.py:11-12`, `:32-35` |
| CHARTER_REFERENCE §2 says STATUS owns a "convergence score" and IQHQ_PLAYBOOK the Aug 2026 tree; neither is current | Debt (cold table not re-cut) | `CHARTER_REFERENCE.md:18`, `:21` |
| TRADE Now table dated 10/22 under a FROZEN banner; Nov-20 $40P outcome unknown | Debt for the trade leg's currency | `TRADE.md:7-9`; `STATUS.md:11` |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence |
|---|---|---|
| 1 | **`$140M` is live as OZK-09's threshold**, dead only in the EL role (~$129M); never global-replace it | `CLAUDE.md:214` |
| 2 | **MI3 37.6% is retracted, kill-on-sight; scope fence:** RESG and secured books are untouched by the retraction | `CLAUDE.md:16` |
| 3 | **OZK-09's Option-2 event-anchored window is FROZEN (2026-07-23, Will-approved)**; a resolver change is Will's | `workbook/PREDICTIONS.tsv:27`; `STATUS.md:97` |
| 4 | **`boot.py` staleness is git-commit first, mtime last-resort, basis printed**; never re-key to mtime | `scripts/boot.py:338-352` |
| 5 | **`flng_watch.py` uses the honest client name**; if refused, read UNKNOWN (rc 2), never switch back; advance `BASELINE_ID` after each filing is read | `scripts/flng_watch.py:23-30` |
| 6 | **Insider and issuer filings live at FDIC cert #110, not EDGAR** | `CLAUDE.md:19` |
| 7 | **PREDICTIONS header: keep prose in key lines**; banner words in a non-key comment line above the data are read as a FROZEN token | `workbook/PREDICTIONS.tsv:12-13` |
| 8 | **Both price tokens** (STATUS header and Signal Dashboard row) are hand-synced together | `CLAUDE.md:65` |
| 9 | **The core-thesis line in the charter carries no figures**; THESIS.md is canonical for version and conviction | `CLAUDE.md:13` |
| 10 | **Desk supplies evidence only**: TERRY builds trades, Will manages his own expiries (no expiry reminders) | `CLAUDE.md:163` |
| 11 | **Nothing auto-retires**: invalidation 6 + 7 only lets the desk propose retirement to Will | `THESIS.md:192` |
| 12 | **The P-OZK proposal numbers and KB-OZK ids** are cited across STATUS, INDEX and research | `STATUS.md:104` |
| 13 | **The charter's outbox format block contains a literal `## YYYY-MM-DD — To:` line** inside a code fence; any `^## ` parser counts it as a section | `CLAUDE.md:112` |

Old items: 1 (P-OZK / KB-OZK numbering) kept as 12; 2 (frozen Option-2 framing) kept as 3; 3 (boot.py git-commit basis) kept as 4, now at `:338-352`, not `:278-292`; **4 is dead**: `KB_INDEX.md:3` is now the 11/29 update header, and the MI3 retraction record sits in the group table (`KB_INDEX.md:15`, `:66`).

## 6. Maturity snapshot

The grade lives in `FLEET_MAP.tsv` (row `OZK`). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` (size, section list) + `CHARTER_REFERENCE.md` |
| L1 current judgment | `STATUS.md:116-118` BOTTOM LINE, `:5` thesis line |
| L2 record accruing | `workbook/KB.tsv` header L2; `workbook/PREDICTIONS.tsv` header L2 |
| L3 convergence | `AGENTS/REGINALD/STATUS.md:54` (delegated by `CLAUDE.md:169`) |
| L3 exit / invalidation | `THESIS.md:168-206`; `STATUS.md:71` |
| L3 predictions resolving | `workbook/PREDICTIONS.tsv` rows L19-30 |
| L3 dated falsification | `CALENDAR.md`; `STATUS.md:85-91` |
| L4 trade leg | `TRADE.md:7-30` |
| L4 signals flowing | `REGINALD_CHANNEL.md` top entries; `git log -- PROME/inbox/*from-OZK*` |
| L5 clean and current | last own closeout commit (`a1ff803516`, 2026-11-29); `workbook/KB_INDEX.md:3` (owed lists); `STATUS.md:3` (146 past Stale_By) |

## 7. Open questions / comprehension gaps

- **Not read beyond listing:** subdomain folders, `research/`, `reports/` bodies, `archive/`, `raw/`, `sources/`, `historical/`. REGINALD's ACKs in `REGINALD_CHANNEL.md` were not checked entry by entry.
- **Not verified:** the Nov-20 $40P outcome (unknown at the desk, `STATUS.md:11`); whether `boot.py` still prints July catalysts at the default 120-day horizon (no script run, by rule).
- **OZK-09 resolver** has no WILL_QUEUE row per the reader report; not re-checked in `PROME/WILL_QUEUE.md` here.
- **KB status vocabulary:** `LIVE` and `ACTIVE_PARTIAL` appear beside `ACTIVE`; whether they are deliberate states is not stated in `workbook/README.md` (only its head was read).
- **REGINALD's QBP reading** (about three quarters of the regional foreclosed-CRE rise at Bank OZK, `AGENTS/REGINALD/STATUS.md:33`) is not cited in OZK's STATUS; compatible with the desk's "earnings drag" frame, unreconciled.
