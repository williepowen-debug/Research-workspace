# Agent Profile — ZHAO

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `TRADE.md`, `LAST_COMPLETION.md`, `NEXUS_BRIEF.md`, `board_log.tsv`, `workbook/PREDICTIONS.tsv` (header, every Status cell, open and stuck rows), `workbook/{VX,FLOW,KB,SCHEMA}.tsv` (header, row counts, line endings), `workbook/LEDGER_GLOB`, `docket/CATALYSTS.tsv` and `docket/README.md`, `scripts/boot.py` (docstring, `_read_tsv`, TIC watch, verdict layer), `scripts/catalyst_countdown.py` and `scripts/test_pboc_omo.py` (docstrings only), five `reports/` files (2026-10-29 RESPEC and DESK_SWEEP, 2026-11-06 two pre-registrations, 2026-12-02 pre-registration), `PROME/ROSTER.md` ZHAO rows, `PROME/registry/READS.tsv` (grep) · listed only: `archive/`, `sources/`, `inbox/`, `outbox/`, `registry/`, the rest of `reports/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the SPAWN PROTOCOL step set changes (today: 1 inbox triage, 1b boot.py, 2 STATUS, 3 SCHEMA, 3b VOCABULARIES, 3c corrections check, 4 to 7 execute and write back) · (T3) `TRADE.md` loses its RE-ARM first line, `LAST_COMPLETION.md` loses its FROZEN banner, or a `VX_HISTORY` file reappears under `workbook/` · (T4) STATUS loses `## CONVERGENCE MATRIX`, `## EXIT RULES` or `## PREDICTIONS`, or the PREDICTIONS.tsv header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} Z=AGENTS/ZHAO && echo "T1 $(git show $R:$Z/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$Z/CLAUDE.md | sed -n '/^## SPAWN PROTOCOL/,/^## CLOSEOUT/p' | grep -oE '^[0-9]+[a-c]?\. \*\*[^*]{0,24}' | tr '\n' '|')" && echo "T3 $(for f in TRADE.md LAST_COMPLETION.md; do git show $R:$Z/$f | head -1 | cut -c1-30; done | tr '\n' '|') vxhist_in_workbook=$(git ls-tree -r --name-only $R $Z/workbook | grep -c VX_HISTORY)" && echo "T4 status_sections=$(git show $R:$Z/STATUS.md | grep -cE '^## (CONVERGENCE MATRIX|EXIT RULES|PREDICTIONS)') pred=$(git show $R:$Z/workbook/PREDICTIONS.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = 14 headings, IDENTITY through FILES · T2 = 1, 1b, 2, 3, 3b, 3c, 4, 5, 6, 7 · T3 = RE-ARM RULE, FROZEN 2026-09-17, vxhist_in_workbook=0 · T4 = 3, `Pred_ID,Date_Made,Prediction,Confidence,Timeframe,Resolve_By,Anchor_Type,Status,Date_Resolved,Outcome,Invalidation,Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | China macro: property, PBOC, capital flows, trade war, HK peg, LGFV, Taiwan (economic), China sovereign yields; also India oil imports and Korea (USD/KRW, BoK, NPS, KOSPI) | CLAUDE:3, :78-85 |
| Class | Market (FLEET_MAP row, L4/H); ROSTER: active, "China macro — UST demand / capital flows / Korea" | FLEET_MAP `ZHAO` row; ROSTER:79 |
| Cadence | `WEEKLY`, declared by ZHAO 2026-09-30, recorded in ROSTER only; the charter carries no cadence | ROSTER:255 |
| Role in chain | China dynamics that transmit to U.S. markets; primary links LIQUID, SAM, HAWK | CLAUDE:6 |
| Not owned | Japan (SAM), Europe (HANS), U.S. Treasury mechanics (LIQUID), military (HAWK), oil price (HAWK/BRENT), CGB market clearing (BOND), single Chinese firms' capacity (VULCAN) | CLAUDE:5, :88-92, :97-98 |
| Position surface | none: research/signal, no book; TRADE.md frozen under a re-arm rule | TRADE:1; CLAUDE:260 |
| Delivery | dated memo `PROME/inbox/{date}_from-ZHAO_{slug}.md` with a COMPLETION block; `LAST_COMPLETION.md` frozen; outbox packets for PROME to route | CLAUDE:55, :214 |

## 2. File anatomy (tracked at `46bee4f26c`: 384 files, 2,568,005 B)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 6 | 124,307 | charter, STATUS, NEXUS_BRIEF, TRADE (frozen), LAST_COMPLETION (frozen), `board_log.tsv` (146 WALTER-card dispositions) |
| `workbook/` | 6 | 644,388 | KB (332 rows), VX (47), FLOW (15), PREDICTIONS (27), SCHEMA, `LEDGER_GLOB` |
| `docket/` | 2 | 52,675 | `CATALYSTS.tsv` (46 rows, 8 columns, `date_class` enum) + README |
| `scripts/` | 3 | 39,215 | `boot.py`, `catalyst_countdown.py`, `test_pboc_omo.py` |
| `reports/` | 23 | 254,571 | pre-registrations, results, re-specs, sessions, desk sweep (latest 2026-12-02) |
| `registry/` | 1 | 4,229 | `corrections_receipts.tsv` |
| `outbox/` | 39 | 143,894 | 21 top-level packets (2026-07-16 to 2026-12-02) + 18 in `delivered/` |
| `inbox/` | 252 | 740,651 | 1 unprocessed (`WALTER/SIG-W-20261202-030.md`); 159 in `WALTER/processed/`, 92 in `processed/` |
| `sources/` | 10 | 83,480 | RP-ZHAO-1 to 9 research packs + one LNG note |
| `archive/` | 42 | 480,595 | 17 STATUS_COLD files (20260902 to 20261202), older STATUS archives, NEXUS_BRIEF colds, `VX_HISTORY_FROZEN_20260213.tsv`, `CLAUDE_COLD_20261029.md` |

Key sizes: `CLAUDE.md` 32,796 B (266 lines; the desk-charter ceiling is 50,000 B) · `STATUS.md` 26,334 B (177 lines; 80.9% of the 32,550 B read cap) · `NEXUS_BRIEF.md` 20,163 B (95 lines) · `boot.py` 24,705 B · `PREDICTIONS.tsv` 75,324 B · `VX.tsv` 66,037 B.

| Question | Read |
|---|---|
| Current judgment | STATUS:3 (Updated line), :6 (Overall Status), :170 (BOTTOM LINE) |
| What is next | STATUS:4 (NEXT, in order), :150-166 (OWED list), :16-22 (RESUME NOTES) |
| Kill / falsification | STATUS:102-116; CLAUDE:141-187 |
| Score | STATUS:73-94 |
| Dated events | `docket/CATALYSTS.tsv` (source of truth); STATUS:118-129 is the hot mirror |
| Rotation map | STATUS:5, :8 (rotations 1 to 16) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | CLAUDE:141-187 (§BELGIUM PROXY METHODOLOGY); STATUS:175 points there | doctrine "SAFE-reported Treasury-line reduction"; proxy falsified, rotation refuted, entity-shifting untestable; magnitudes only in VX-1.02/1.03 | yes |
| Convergence / scoring | STATUS:73-94 | 12 vectors (1 to 11 plus 5b) × 5 = /60; total 29 computed from rows; two-sided shadow 32 shown, not counted | yes |
| Invalidation / exit | STATUS:102-116 | kill letter with legs F (6-month flow), L (level), S (fiscal), re-specified 10/29; six live tripwires | yes |
| Thresholds | CLAUDE:126-137 (static, no values); STATUS:26-71 and `VX.tsv` (live) | six charter thresholds; VX rows carry Green/Yellow/Orange/Red | yes |
| Predictions | `workbook/PREDICTIONS.tsv` (12 columns incl. Resolve_By, Anchor_Type, Invalidation); STATUS:133-146 mirror; letters in `reports/*PREREGISTRATION*` | 27 rows: 7 OPEN, 1 STUCK, 7 RESOLVED YES, 7 RESOLVED NO, 1 RESOLVED NEUTRAL, 1 RESOLVED, 1 CONFIRMED, 1 FALSIFIED, 1 VOID | yes |
| Cross-agent routing | CLAUDE:102-122 (send/receive tables), :214 and :242 (outbox, PROME routes) | intake logged in `board_log.tsv`; sends in `outbox/` | yes |

**Every OPEN row at the cutoff** (PREDICTIONS.tsv Status = OPEN): ZHA-01 USD/CNY breaks 7.30, 18%, resolve 2026-12-31 · ZHA-06 >250 small banks consolidated in 2026, 72%, 12-31 · ZHA-07 liquidity crunch forcing UST sales, 70%, 12-31 · ZHA-10 petro-yuan >$5B, 40%, 12-31 · ZHA-25 HKMA weak-side intervention, 18%, 2027-01-04 · ZHA-26 PBOC overnight rate cut from 1.25%, 12%, 2027-01-04 · ZHA-27 Vanke 22 MTN004 declared default, 12%, 2027-01-04. **STUCK:** ZHA-05 regional bank NPL >12%, 55%, 12-31 (anchor cannot discriminate; STATUS:142).

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § EXIT RULES (:102-116) | thesis kill (legs F, L, S all met); tripwires flip vectors (property V5, Korea leg, China TIC >$680B, Belgium reinstatement) | STATUS:3 `**Updated:** 2026-12-02 15:58 ET`; kill letter "RE-SPECIFIED 2026-10-29" at :106 | tripwire bullet rewritten with ✅ and dates, e.g. :114 "FIRED 8/12, graded 8/21"; a retired leg gets 🪦 RETIRED with date (:108) |
| `reports/2026-10-29_RESPEC_belgium-kill-leg_and_V6-V9-two-directional.md` | defines the kill letter and the two-way V6/V9 | title line :1 "(2026-10-29, Will-approved desk sweep step 4)" | a spec, not fired; replaced only by a new RESPEC |
| `CLAUDE.md` § BELGIUM PROXY METHODOLOGY (:141-187) | Belgium migration reading (reinstate only if rho < −0.5 rolling 24m, :155); Treasury→Agency rotation | :145 "TESTED 2026-08-21" | 🪦 RETIRED RULE block kept verbatim (:157); struck mechanism marked REFUTED with date (:177) |
| `workbook/PREDICTIONS.tsv` | each row's own claim, via the Invalidation column | Date_Made (col 2), Date_Resolved (col 9) | Status (col 8): OPEN → `RESOLVED YES/NO — branch …`, STUCK, VOID (…), FALSIFIED |
| `reports/*_PREREGISTRATION_*.md` (latest 2026-12-02) | branch letters: Vanke vote 12/08, VX-6.16 V4 rule, October TIC Vector 1 hold 5/4/3 | 2026-12-02 file :3 "Registered 2026-12-02 15:56 ET" | graded in a `*_RESULT.md` and in the PREDICTIONS Status cell |
| `workbook/VX.tsv` | per-indicator band; VX-1.09 holds the proxy rho | Last_Updated (col 9) | Status (col 4) colour token; FROZEN on a dead row (14 rows) |

## 4. Deviations from standard (+ why)

| # | Deviation | Where | Verdict |
|---|---|---|---|
| 1 | Cadence `WEEKLY` lives in ROSTER only; the charter names none | ROSTER:255 | equivalent (ROSTER owns it) |
| 2 | No rows in `PROME/registry/READS.tsv` for ZHAO | READS.tsv grep count 0 | debt (fleet registry, not desk-local) |
| 3 | STATUS 26,334 B = 80.9% of cap, above the 75% rotation tier DAEDALUS uses, after rotation 16 | STATUS:8 | debt; the FLEET_MAP L5 leg asks for under 70% |
| 4 | STATUS PREDICTIONS header says "status Nov 29 evening" but the table carries ZHA-27, registered 12/02 | STATUS:133, :145 | debt: stale label over a current body |
| 5 | `VX.tsv` is CRLF except two LF rows (VX-2.08, VX-2.09, lines 42-43) | VX.tsv | debt: mixed line endings |
| 6 | `boot.py` `_read_tsv` does not skip `#` lines, so its ledgers cannot carry the two-clock freshness header | boot.py:95-103 | debt (unchanged since the October profile) |
| 7 | Vectors 10 and 11 held at 2 on inputs from July 4, marked [STALE] | STATUS:89-90 | declared stale, honest; owed from BRENT/HAWK (STATUS:19) |
| 8 | Charter FILES row still states STATUS "≤250 lines"; the binding rule is bytes | CLAUDE:253 vs :49 | equivalent (:49 names the line cap a proxy) |
| 9 | Calendar is a registry plus a hot mirror, with one reader over three registries | docket/README:5; catalyst_countdown.py:3-14 | better than standard |

*Changed since the prior body:* the retired "UST exit (Belgium proxy)" framing is gone from CLAUDE:6 and NEXUS_BRIEF:4; the local git exception now matches root (CLAUDE:241); `VX_HISTORY` is archived as FROZEN.

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence |
|---|---|---|
| 1 | `boot.py` must run under `.venv/bin/python` (yfinance is venv-only) | CLAUDE:30; boot.py:22-23 |
| 2 | TIC watch parses the data month ("Mon YYYY") from `VX-ZHAO-1.02`'s Source cell (column 10); reformatting that cell breaks boot leg 3 | boot.py:349-351; VX.tsv:3 |
| 3 | KB enums are validated against `SCHEMA.tsv` and `AGENTS/VOCABULARIES.tsv` before any KB write | CLAUDE:32-33 |
| 4 | `TRADE.md` first line is the DAEDALUS D9 re-arm rule (TERRY card citing a ZHAO vector, or ZHAO proposes one); keep it as line 1 | TRADE:1 |
| 5 | The Belgium retired rule is kept verbatim on purpose as a dead record; do not delete it or restore the proxy as an adjustment | CLAUDE:157-165 |
| 6 | No live magnitude in the charter: China selling figures live in VX-1.02/1.03; the matrix total lives in STATUS, summed from rows | CLAUDE:182, :193; STATUS:94 |
| 7 | Confidence trails in the PREDICTIONS Confidence cell (`18% [2026-08-21] (was 25% …)`) are deliberate machine-readable history | PREDICTIONS.tsv:2 |
| 8 | `VX.tsv` is a CRLF file; a text-mode rewrite flips it (the 11/18 session did, and restored it next commit) | VX.tsv line endings; commit `99c3f66e5e` |
| 9 | `workbook/LEDGER_GLOB` declares the six ledgers incl. `docket/CATALYSTS.tsv` and `board_log.tsv`; renaming or moving them silently drops staleness coverage | LEDGER_GLOB:4-9 |
| 10 | One reader over three dated registries (CATALYSTS, PREDICTIONS Resolve_By, PROME DOCKET); never add a fourth | catalyst_countdown.py:3-14 |
| 11 | NEXUS_BRIEF is rewritten only when a figure, threshold or send/wait changed, and then as the last write before commit | CLAUDE:38, :54 |

**Old items verified dead:** "the charter is 11 B under its own cap" (the charter now sits under the 50,000 B desk-charter ceiling, CLAUDE:49) · "local git rules diverge from root" (CLAUDE:241 now follows root) · "TRADE freeze banner wording, unfreeze needs a ZHAO position" (superseded by the operational re-arm rule, TRADE:1). Old items 1 to 4 and 6 are carried above, re-verified.

## 6. Maturity snapshot (where a grader reads; the grade is in `FLEET_MAP.tsv`)

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` (14 sections, CLAUDE:10-249) |
| L1 dated judgment | STATUS:3, :6, :170 |
| L2 accruing ledgers | `workbook/KB.tsv`, `VX.tsv`, `FLOW.tsv`, `PREDICTIONS.tsv`; `LEDGER_GLOB` |
| L3 convergence matrix | STATUS:73-94 |
| L3 exit rules | STATUS:102-116; the 2026-10-29 RESPEC report |
| L3 predictions resolving | PREDICTIONS.tsv Status and Date_Resolved; `reports/*PREREGISTRATION*` and `*_RESULT.md` |
| L3 dated falsification | STATUS:37 (proxy rho row), :106-108; CLAUDE:145-155 |
| L4 trade leg | TRADE:1; CLAUDE:260 |
| L4 signals consumed | `outbox/` and `outbox/delivered/`; consumption is read at the recipients' artifacts, not here |
| L5 clean closeouts | `PROME/inbox/*_from-ZHAO_*.md` (CLAUDE:55); STATUS bytes against the cap |

## 7. Open questions / comprehension gaps

- **FLEET_MAP open list: fixed at install.** The row re-cut at `4a5dc73470` named only ZHA-25 to ZHA-27; the ledger has 7 OPEN rows (ZHA-01, 06, 07, 10 and ZHA-25 to 27). DAEDALUS corrected the cell on 12/02 before this profile was installed. ZHA-05 is STUCK. Four OPEN rows and the STUCK row come due 12/31, so one grading session is owed in early January (the drafter's observation, kept).
- The 21 top-level `outbox/` packets (oldest 2026-07-16): whether each was routed by PROME and simply not moved to `delivered/`, or is still unrouted, was not checked.
- `catalyst_countdown.py` body not read: the October profile's DOCKET-leg false-alert finding is neither confirmed nor cleared.
- Recipient consumption of the 2026-12-02 TERRY packets was not checked (reader D1 (f) flags the same).
- Korea figures against SAM's Asia lane: still not reconciled; not checked.
- Not read: KB.tsv body, FLOW.tsv rows, CATALYSTS.tsv rows beyond the header, `archive/`, `sources/`, inbox and outbox contents, `registry/corrections_receipts.tsv`.
