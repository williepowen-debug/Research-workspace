# Agent Profile — CRUISE

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md` (290 lines), `STATUS.md` (129 lines) · by head and structure: `TRADE.md`, `CADENCE.md`, `OPERATORS.md`, the three `WATCHLIST_*.md`, `workbook/{KB,VX,FLOW,PREDICTIONS,SCHEMA}.tsv` (headers, state counts, open rows), `inbox/PROTOCOL.md`, `inbox/RECEIPT.md`, `registry/corrections_receipts.tsv`, `domain/CRUISE_TERM_SET.md`, the `domain/` stub, `board_log.tsv` header, ROSTER row 109 and class row 264, DOCKET L982–984, L1074, L1315 · listed only: `inbox/processed/`, `inbox/WALTER/processed/`, `outbox/`, `research/`, `archive/`, `domain/sources/`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the spawn-protocol step set changes (today: inbox, STATUS, SCHEMA, VOCABULARIES, corrections check, ledger staleness check, WALTER intake with combination watch) · (T3) a top-level file appears or disappears, or the FROZEN set changes (today: `OPERATORS.md`, `WATCHLIST_CCL_PREANNOUNCE.md`, `workbook/FLOW.tsv`) · (T4) the ROSTER class token leaves EVENT-DRIVEN, STATUS loses `## Exit rules` or `## Convergence Matrix`, or the PREDICTIONS.tsv header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} D=AGENTS/CRUISE && echo "T1 $(git show $R:$D/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$D/CLAUDE.md | sed -n '/^## SPAWN PROTOCOL/,/^## OUTPUT RULES/p' | grep -oE '^[0-9]+[a-d]?\. \*\*[^*]{0,30}' | tr '\n' '|')" && echo "T3 top=$(git ls-tree --name-only $R $D/ | sed 's#.*/##' | tr '\n' ',') frozen=$(for f in $(git ls-tree --name-only $R $D/ $D/workbook/ | grep -E '\.(md|tsv)$'); do git show $R:$f | head -3 | grep -q FROZEN && printf '%s,' ${f#$D/}; done)" && echo "T4 class=$(git show $R:PROME/ROSTER.md | grep -oE '^\| CRUISE \| .[A-Z-]+.' | cut -c12-) kill=$(git show $R:$D/STATUS.md | grep -cE '^## (Exit rules|Convergence Matrix)') pred=$(git show $R:$D/workbook/PREDICTIONS.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = 14 headings (the `YYYY-MM-DD — To:` one is a packet template inside a code block, CLAUDE:189) · T2 = 1, 2, 3, 3b, 3c, 3d, 4 (combination watch), 4, 5, 6, 7 · T3 = 8 top-level files + 8 folders; frozen = OPERATORS.md, WATCHLIST_CCL_PREANNOUNCE.md, workbook/FLOW.tsv · T4 = `EVENT-DRIVEN`, 2, `ID,Date,Prediction,Confidence,Timeframe,Status,Date_Resolved,Outcome,Notes`.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Cruise operators (Carnival CCL, Royal Caribbean RCL, Norwegian NCLH), read for three live jobs: ① operator dispersion and Norwegian credit/demand · ② cruise as a consumer-demand read for CARL and MARCO · ③ Florida/Gulf port volumes | CLAUDE:3, :20 (WQ-435, Will 2026-10-15) |
| Not in scope any more | Fuel is a cost line only (BRENT owns the price); Gulf is one trigger (`VX-CRU-04`, FALCON owns the theater) | CLAUDE:21–22 |
| Class | Market; ROSTER class token `EVENT-DRIVEN`; wake carrier = PROME DOCKET rows naming CRUISE; `CADENCE.md` alone wakes nobody | ROSTER:264; CLAUDE:23 |
| Outputs to | CARL, LABOR, TERRY (trade ideas as packets; TERRY builds); decisions for Will via PROME | CLAUDE:4, :200 |
| Receives from | WALTER lane (`inbox/WALTER/`), BRENT, FALCON, CARL, LABOR | CLAUDE:121–129 |
| The live read | Fuel and operator-split theses are dead on their own exit rules; what survives is a Norwegian-only read on ticket price per day, deposit quality and leverage (`VX-CRU-05` ORANGE 3); desk total 9/20 | STATUS:83, :89 |
| Only trade row | NCLH puts, Bear, conviction 2, WATCH / NO CARD (WQ-628 A, 11/06). CCL WATCH row retired (WQ-427, 10/14). There is no CCL "vehicle" | TRADE:9, :52 |
| Next graded events | Carnival Q4 print (date not announced; DOCKET L1315 date check 12/10) grades CRU-12 and CRU-14; Norwegian Q4 print / 10-K by 2027-03-15 grades CRU-13 and the first `VX-CRU-05` reading (L1074) | STATUS:11, :94; DOCKET L982–984, L1074 |

Last desk session at cutoff: 2026-11-29 night (STATUS:3, `d7030d6d63`). One WALTER card (`SIG-W-20261201-037`) sits unprocessed in `inbox/WALTER/`.

## 2. File anatomy (tracked at `46bee4f26c`)

**271 files, 23,923,208 B.** Per top-level folder:

| Folder | Files | Bytes | Read how |
|---|---|---|---|
| (top level) | 9 | 143,482 | see table below |
| `workbook/` | 5 | 458,075 | by header and counts |
| `research/` | 86 | 22,538,839 | list only (dated session dirs: RESULT, calculations, source tarballs, small pull scripts) |
| `inbox/` | 92 | 235,199 | PROTOCOL + RECEIPT + 1 pending WALTER card; 57 `processed/`, 32 `WALTER/processed/` |
| `outbox/` | 54 | 194,122 | list only; newest file 2026-11-14 |
| `domain/` | 22 | 321,700 | `CRUISE_TERM_SET.md` (LANDED, historical), one move-stub, `sources/` (research notes + 10 STATUS rotation archives + TRADE/VX archives) |
| `archive/` | 2 | 31,060 | ladder disposition memo (9/02), FL-CRU-10 draft |
| `registry/` | 1 | 731 | `corrections_receipts.tsv` (3 NO-OP receipts) |

| Top-level file | Bytes | Holds | State |
|---|---|---|---|
| `CLAUDE.md` | 20,978 | charter; § Live scope (WQ-435) overrides March-era text | live |
| `STATUS.md` | 24,245 | session tables, Signal Dashboard, Convergence Matrix, Exit rules (the only live copy), Predictions, Fuel ladder (retired), Cadence pointer, Key gaps, BOTTOM LINE | live; 74.5% of the 32,550 B read cap |
| `TRADE.md` | 10,727 | row 1 NCLH puts; NCLH financing reconciliation table; Domain Catalysts; Cross-Agent Dependencies; Rejected/Exited | live |
| `CADENCE.md` | 7,718 | wake-trigger table #1–#10 | live ("LIVE surface for the wake set") |
| `OPERATORS.md` | 7,709 | per-operator profiles, 10/28 vintage | FROZEN 2026-11-29 |
| `WATCHLIST_CCL_PREANNOUNCE.md` | 24,078 | CCL Q3 pre-announce watch | FROZEN 2026-10-25 |
| `WATCHLIST_NCLH_Q3.md` | 16,629 | NCLH Q3 reading guide + grades 10/29 and 11/05 | completed |
| `WATCHLIST_RCL_Q3.md` | 6,415 | RCL Q3 grading card, frozen letter, graded 10/28 | completed |
| `board_log.tsv` | 24,983 | WALTER consumption log, 66 rows | live |

| Ledger | Rows | State at cutoff |
|---|---|---|
| `KB.tsv` (355,033 B) | 279 (KB-CRU-001..279) | 142 ACTIVE · 73 STALE · 25 CORRECTED · 22 CONFIRMED · 17 SUPERSEDED |
| `PREDICTIONS.tsv` | 14 (CRU-01..14) | 6 CONFIRMED · 5 FAILED · 3 OPEN (CRU-12..14) |
| `VX.tsv` | 6 | 01 YELLOW 2 · 02 OBSERVATION · 03 YELLOW 2 · 04 YELLOW 2 · 05 ORANGE 3 · 06 RETIRED 10/14 |
| `FLOW.tsv` | 10 (after 6 `#` lines and a header) | FROZEN 2026-10-25 |
| `SCHEMA.tsv` | 12 | KB data dictionary |

*Changed since the prior body (9/05):* KB 37 → 279 rows, PREDICTIONS 8 → 14, VX 6 → 6 with one retired; CADENCE, OPERATORS and two Q3 watchlists added; the CCL watchlist, OPERATORS and FLOW are frozen; the ladder memo moved to `archive/`.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | CLAUDE § Live scope (:14–23); STATUS § Exit rules preamble (:89); BOTTOM LINE (:127) | three jobs; surviving NCLH-only read stated as what remains after two kills | yes, narrow by ruling |
| Convergence / scoring | STATUS § Convergence Matrix (:73–83); `VX.tsv` | 5 rows, 4 scored, sum /20; each fall annotated "rule outcomes, not a calmer world" | yes |
| Invalidation / exit | STATUS § Exit rules (:87–94) | 4 numbered rules with FIRED/HELD verdicts and apply dates | yes |
| Thresholds | `VX.tsv` band columns GREEN..RED with basis; dashboard values on STATUS | charter carries no thresholds (CLAUDE:135); `VX-CRU-01` fixed raw reference $33.99 | yes |
| Predictions | `PREDICTIONS.tsv`; STATUS § Predictions (:100); DOCKET L982–984 | ID, confidence, timeframe with backstop dates, outcome | yes |
| Trade surface | `TRADE.md` Active Recommendations row 1 | domain conviction only; construction is TERRY's | yes |
| Cadence / wake | `CADENCE.md`; STATUS § Cadence (:110); DOCKET rows | numbered trigger table, owner who sees each first | yes |
| Cross-agent routing | CLAUDE § MAIL SYSTEM (:163–203); § CROSS-AGENT SIGNALS (:106–129) | two lanes: SIGNALS via WALTER, ANALYSIS/PACKETS direct + self-commit | yes |
| Signal intake | CLAUDE § WALTER signal intake (:49–58); `board_log.tsv`; `inbox/RECEIPT.md` | disposition per card, `git mv` to processed | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § Exit rules (:87–94) | rule 1 K-shape (`VX-CRU-03`), rule 2 fuel channel (`VX-CRU-02`), rule 3 sector-vs-name (`VX-CRU-06`), rule 4 time-based checks | heading :87 "`live copy, verdicts current to 2026-11-05 (rule 2 fired 9/29, rule 1 fired 10/29)`" | `⛔ **FIRED <date>**` + "**Applied <date>:**" score change; HELD as "**CONDITION HELD**" |
| `workbook/VX.tsv` | each vector's state and score | `Last_Changed` column per row (e.g. `VX-CRU-05` 2026-11-06) | `State`/`Score` cells; retired rows read `RETIRED <date>` |
| `workbook/PREDICTIONS.tsv` | CRU-12..14 open | `Date` + `Timeframe` (backstops 2027-01-31, 2027-03-15, 2027-02-15) | `Status` CONFIRMED / FAILED + `Date_Resolved` + `Outcome` |
| `TRADE.md` row 1 | NCLH puts WATCH row; "Existing falsifiers / next read" column | :3 "`Conviction on row 1 set to 2 on 2026-11-06 under WQ-628 A`" | conviction change by Will's ruling; retired rows move to Rejected/Exited |
| `STATUS.md` § Fuel ladder (:102–104) | the 7/2 arm-CCL ladder | "RETIRED (Will 2026-09-03, WQ-164)" | already fired: kill-on-sight |
| `CADENCE.md` #2 (:17) | `VX-CRU-01` → RED at a close ≤ $22.0935 | trigger text; no file-level date stamp | trigger row marked ✅ / strike when done |

Not scanner targets: the three `WATCHLIST_*.md` (completed or frozen grading cards), `OPERATORS.md` and `FLOW.tsv` (FROZEN).

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| Charter keeps March-era text (IDENTITY :10, DOMAIN SCOPE :84–91 still list fuel hedging and war-risk insurance) under a "Live scope governs" override clause | debt: two layers a reader must reconcile | CLAUDE:16 |
| Thresholds and exit rules removed from the charter; single live copies in `VX.tsv` and STATUS | better | CLAUDE:135, :159 |
| KB, VX and PREDICTIONS carry no `# Last real data refresh:` line, though the charter's own step 3d says a LIVE ledger has one | debt against its own rule; the fleet check falls back to git time | CLAUDE:47; `KB.tsv`:1, `VX.tsv`:1, `PREDICTIONS.tsv`:1 |
| `FLOW.tsv` is FROZEN, but the charter's logging table and `inbox/PROTOCOL.md` step 6 still instruct FLOW updates | debt: stale instruction | CLAUDE:217; PROTOCOL:14; FLOW:1 |
| Charter FILES table omits CADENCE, OPERATORS, the watchlists, `research/`, `registry/`, `archive/` | debt | CLAUDE:276–290 |
| Spawn-protocol numbering: the WALTER intake subsection (its own 1–4) sits between step 3d and step 4, so "4." appears twice | equivalent, but confuses step citations | CLAUDE:56, :60 |
| Charter says keep a copy of each packet in `outbox/`; packets to PROME 11/17–11/29 have no outbox copy (newest outbox file 11/14) | debt, minor | CLAUDE:196; `7259977733`, `764e0ff75c` |
| STATUS cap is the charter's 250 lines; the root byte cap (32,550 B) binds harder | equivalent; root wins | CLAUDE:75 |
| Closeout self-check for absence phrases is advisory, not blocking | debt, named by the desk | CLAUDE:29 |
| Wake set split into `CADENCE.md` while the actual carrier is DOCKET rows | better (ruled) | CLAUDE:23; CADENCE:3 |

## 5. Load-bearing context / DO NOT TOUCH

1. **§ Live scope governs over the March text.** Never treat IDENTITY/DOMAIN SCOPE fuel or Gulf lines as live mission (CLAUDE:16, :21–22).
2. **Exit rules live only in STATUS § Exit rules; thresholds only in `VX.tsv`.** Do not copy either back into the charter (CLAUDE:135, :159; working rule (b) keeps dollar lines out, CLAUDE:28).
3. **`VX-CRU-01` uses the fixed raw $33.99 reference (2026-02-06)**, not total return; changing basis moves the RED line (CLAUDE:28).
4. **The 7/2 fuel ladder is retired and kill-on-sight** (STATUS:104; TRADE:54). Old item 1 survives in this form.
5. **The two routing lanes**: signals via WALTER, packets direct and self-committed. Do not collapse them (CLAUDE:168–169).
6. **`WATCHLIST_RCL_Q3.md` is a frozen letter**: changes are dated additions at the bottom, never edits in place (RCL:5).
7. **The `domain/2026-09-19_DRAFT_FL-CRU-10_identifying_test.md` stub** keeps frozen references in PREDICTIONS and the CCL watchlist resolving; do not delete it (stub:3).
8. **Event-driven: quiet between events is correct.** Grade on whether it wakes for DOCKET-carried events, not session count (CLAUDE:23). Old item 4 survives.
9. **`VX-CRU-05` row rule** (score = mean of two legs, rounded up) is Will's WQ-640 A; do not re-cut cells (VX:6).

**Dead from the old profile:** "CCL is the vehicle" (TRADE:9, :52: only NCLH row live); "the 8-channel CCL watchlist is the distinctive instrument" (FROZEN, WATCHLIST_CCL:1); "FLOW names counterparty vintages — keep that" (FLOW FROZEN, FLOW:1); the §4 CCL-Q3 demote trigger and the L220 retraction (discharged history).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (row 46 at cutoff: L4 / M). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md`, `STATUS.md`, directory tree |
| L1 STATUS + current judgment | STATUS:127 BOTTOM LINE; STATUS:3 stamp |
| L2 structured record accruing | `KB.tsv` row count and latest IDs; `PREDICTIONS.tsv`; `VX.tsv`; `board_log.tsv` |
| L3 convergence matrix | STATUS:73–83 |
| L3 exit rules | STATUS:87–94 |
| L3 predictions resolving | `PREDICTIONS.tsv` Status column; STATUS:100 |
| L3 dated falsification surface | STATUS:87 heading stamp; VX `Last_Changed`; CADENCE table |
| L4 trade surface feeds proposals (reading A, WQ-803 A) | TRADE:9; TERRY setups/no-trade records naming CRUISE; per-leg table in `upgrades/PRODUCTION_REVIEW_2026-11-18.md` addendum (:50–58) |
| L4 signals flowing | recipients' `board_log.tsv` / `inbox/processed/`; outbound packet commits |
| L5 clean closeouts, current | STATUS stamps (:3 uses `23:0x ET`, minute not stamped); closeout commits; `inbox/RECEIPT.md` |
| L5 mechanical-QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- Did not run `ledger_staleness.py`: unknown whether KB, VX and PREDICTIONS (no two-clock header) read STALE or pass on git time.
- `research/` (86 files, 22.5 MB) not opened; the pull and model scripts there are session tools, not desk check scripts. The desk has no `scripts/` folder.
- `domain/sources/` research notes, `archive/`, `outbox/` and processed inboxes not read.
- The pending WALTER card `SIG-W-20261201-037` was not read.
- Did not read TERRY's or CARL's records; the L4 leg evidence (TERRY 9/19 and 11/16, CARL 10/29) is taken from the 11-18 review addendum and reader F, not re-verified here.
- `$7,409.0M` covenant add-back figure (reader F, G2) not checked.
- Charter lines 81–129 were read but not reconciled row by row against `AGENTS/_NETWORK.md`.
