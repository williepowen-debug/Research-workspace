# Agent Profile — BOND

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `CLOSEOUT.md`, `TRADE.md`, `thesis/{THESIS.md,CHANGELOG.md,PREDICTIONS.tsv}`, `MEMORY.md`, `SCRATCH.md`, `NEXUS_BRIEF.md`, `PROTOCOL.md`, `board_log.tsv`, `docs/PROTOCOL_PROVENANCE.md`, `workbook/{KB,VX,FLOW}.tsv` (headers, VX and FLOW state columns), `docket/CATALYSTS.tsv`, `registry/{f2_reads,CLOSEOUT_LOG}.tsv`, `monitors/` (AUCTION_HEALTH section list, RETIRED_TOKENS, WATCH_DATES, docstrings of closeout_run, mirror_check, fr2004_join, test_monitor_repairs; grep of boot_recompute, grade_auction, kb_lint), BOND rows of `PROME/registry/READS.tsv` · listed only: `analysis/`, `inbox/`, `outbox/`, `archive/`, `domain/`, `data/`, `reports/`, `setups/`, `proposals/`, `research/`.
**Staleness:** refresh when ANY fires — (1) the `## ` section list of `AGENTS/BOND/CLAUDE.md` changes from the 14 headings recorded in §7; (2) the set of files named under `### BOOT` in `CLAUDE.md` changes; (3) `CLOSEOUT.md` or `monitors/closeout_run.py` disappears, or `workbook/LEDGER_GLOB` appears · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && git show HEAD:AGENTS/BOND/CLAUDE.md | grep '^## ' | tr '\n' '|'; echo; git show HEAD:AGENTS/BOND/CLAUDE.md | sed -n '/^### BOOT/,/^### EXECUTE/p' | grep -oP '\x60[^\x60 ]*\.(md|tsv|py)\x60' | sort -u | tr '\n' ' '; echo; for f in CLOSEOUT.md monitors/closeout_run.py workbook/LEDGER_GLOB; do git cat-file -e HEAD:AGENTS/BOND/$f 2>/dev/null && echo "$f present" || echo "$f absent"; done`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | US bond-market structure: auctions, dealer positioning, issuance, curve, credit spreads, credit-leads-equity, duration risk | `CLAUDE.md:3` |
| Class | Market (grade lives in `FLEET_MAP.tsv`) | FLEET_MAP row |
| Place in chain | Between LIQUID (plumbing/funding) and ZHAO (foreign demand) | `CLAUDE.md:4` |
| Scope extensions | MBS / housing finance, FHLB advances, Eurozone rates leg (Will 6/27, integrated 7/1); sovereign-credibility set: 30Y term-premium decomposition + DM sovereign-spread cross-section (Will 2026-08-10) | `CLAUDE.md:65-68` |
| Named declines | gold/real-yield → MIDAS; auction tails → nobody (retired); US sovereign CDS → unowned | `CLAUDE.md:68` |
| Current state | THESIS v1.2.13; position FLAT since 10/30; composite 18/35 | `THESIS.md:1`, `STATUS.md:27`, `STATUS.md:101` |

What it is for: is the bond market still clearing, or starting to break. Last BOND commit at cutoff: `2e58a9686e` (2026-12-02).

## 2. File anatomy

Tracked at cutoff: **1,283 files**.

| Top-level | Files | Bytes | Role |
|---|---:|---:|---|
| (root files) | 13 | 224,896 | charter, state, handoff, trade, closeout |
| analysis/ | 524 | 39,907,704 | dated event folders (newest `2026-12-01_close`); list only |
| inbox/ | 487 | 1,431,283 | `processed/` 254, `WALTER/` 233 |
| registry/ | 39 | 1,392,994 | CLOSEOUT_LOG, closeout_runs (24), auction_bars (11), f2_reads, cusip_vintage, corrections_receipts |
| domain/ | 72 | 1,092,168 | `sources/`: rotated history, raw sources |
| workbook/ | 4 | 988,447 | KB, VX, FLOW, SCHEMA |
| monitors/ | 30 | 520,597 | 18 `.py`, 6 `.md` (one a vintage note), 4 `.tsv`, 2 fixture JSON |
| archive/ | 21 | 366,708 | rotated snapshots; `outbox_unverified/` 8 |
| thesis/ | 8 | 354,838 | THESIS, CHANGELOG, PREDICTIONS + 4 resolved archives + 1 THESIS snapshot |
| outbox/ | 62 | 290,889 | `delivered/` 47 |
| data/ | 5 | 208,820 | auction-history CSVs (PROME-spawned) |
| docket/ | 4 | 49,366 | CATALYSTS + 3 monthly fired archives |
| proposals/ 2 · reports/ 6 · research/ 2 · setups/ 3 · docs/ 1 | 14 | 125,590 | history and provenance |

| File | Bytes | Holds |
|---|---:|---|
| `CLAUDE.md` | 34,905 | charter, 247 lines; 14 `## ` headings |
| `STATUS.md` | 24,403 (74.97% of 32,550) | Current judgment `:7`, bond-state token `:26`, dashboard `:29`, auction grades `:53`, gates `:73`, matrix `:89`, exit `:103`, catalysts `:107`, BOTTOM LINE `:127` |
| `MEMORY.md` | 24,348 (74.80%) | durable BOND learnings, boot read 3 (`CLAUDE.md:26`) |
| `SCRATCH.md` | 8,634 | handoff; STATE AT WRITING block (`CLOSEOUT.md:27`) |
| `CLOSEOUT.md` | 11,251 | tiered closeout C1–C12 + addendum floor; the only boot↔closeout pair list (`CLOSEOUT.md:65`) |
| `TRADE.md` | 16,209 | posture and add-gates only; token `:5`; gate table `:26` |
| `thesis/THESIS.md` | 73,681 | v1.2.13; EXIT `:94`, KEY THRESHOLDS `:143`, CROSS-AGENT LINKS `:193` |
| `thesis/CHANGELOG.md` | 84,795 | newest v1.2.13 at `:5` |
| `thesis/PREDICTIONS.tsv` | 17,549 | 8 rows BND-30–37; 11 columns ending `If_Falsified_Action` |
| `NEXUS_BRIEF.md` | 5,716 | owner pointers for NEXUS; rewritten, never appended (`CLOSEOUT.md:28`) |
| `workbook/KB.tsv` | 885,017 | 629 data rows, 13 columns |
| `workbook/VX.tsv` | 68,277 | 20 vectors VX-BND-01–20; -09 RETIRED |
| `workbook/FLOW.tsv` | 33,324 | 16 pathways FL-BND-01–16 |
| `docket/CATALYSTS.tsv` | 22,740 | 30 data rows, 8 columns incl. `date_class` |
| `board_log.tsv` | 34,454 | one row per WALTER signal (C8, `CLOSEOUT.md:44`) |
| `monitors/AUCTION_HEALTH.md` | 60,570 | grading basis `:176`, percentile rail `:153` |

**Tool layer (18 scripts).** Boot 5 `docket_check.py`; boot 6 `boot_recompute.py`, which also runs `watchers.py` (`boot_recompute.py:442`), `buyback_f2.py` (`:456`) and `rates_context.py` (`:467`); closeout C12 `closeout_run.py`, which runs `closeout_check.py` (numeric drift + `assertion_check.py`), `kb_lint.py`, `mirror_check.py`. Per-event: `grade_auction.py`, `fr2004_fetch.py`, `fr2004_join.py` (the WQ-157 pairing instrument), `cdx_proxy.py`, `dm_cross_section.py`, `matrix_v2_base_rate.py`. Tests: `test_monitor_repairs.py` (unittest).

Changed since the prior body: monitors 12 → 18 scripts; closeout moved to `CLOSEOUT.md` + runner.

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form |
|---|---|---|
| Thesis structure | `thesis/THESIS.md` CORE `:42`, TRANSMISSION CHANNELS `:61`, regime banner `:6` | "C-36 TWO-PART" regime ruled 9/1; INSTRUMENT CONTEXT block that cuts against the thesis `:21` |
| Convergence / scoring | `STATUS.md:89-101` | 7 rows, each naming its VX roll-ups; composite re-summed with arithmetic (`:101`); non-rolling vectors listed "Outside composite" |
| Invalidation / exit | `STATUS.md:103-105`, `THESIS.md:94` onward, `TRADE.md:26` | falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding (`STATUS.md:105`); WQ-291 paired kill in gates table (`STATUS.md:79`) |
| Thresholds | `CLAUDE.md:105-118`, `THESIS.md:143`, VX bands, `AUCTION_HEALTH.md:176` | rule-only in durable docs; live values on STATUS; retired tail struck through |
| Predictions | `thesis/PREDICTIONS.tsv` + 4 `thesis/archive/PREDICTIONS_resolved_*.tsv` | each row names its anchor type and an if-FALSE action; live file: 5 resolved (BND-30, 31, 33, 34 TRUE; 32 FALSE), 3 OPEN (BND-35–37) |
| Cross-agent routing | `CLAUDE.md:82-101`, `THESIS.md:193`, `NEXUS_BRIEF.md`, `outbox/` | outbox 🔴-acute; steady state to NEXUS_BRIEF; live outbox targets include PROME, SAM, LIQUID, RED, TERRY, HENRY |
| Trade surface | `TRADE.md` | posture + add-gates + breach protocol; no marks (`CLOSEOUT.md:26`); construction is TERRY's |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` §EXIT / FALSIFICATION (`:94`) | the duration-short thesis; four categories from "1. Thesis kill" (`:98`) | `:4` "**Last Updated:** 2026-12-02 13:5x ET" (plus Version `:3`) | prose verdict with dated ⚠️/🔴 rider naming the ruling |
| `STATUS.md` §Exit / falsification (`:103`) and §Gates (`:73`) | live mirror of the kill; WQ-291 5Y window; add gates | `:3` "**Last session update:** 2026-12-02 15:5x ET, ADDENDUM" | `MET` / `NOT MET` / `MET-REC <date>` / `UNGRADED` in gate cells |
| `TRADE.md` add-gate table (`:26`) | add authority on any new expression | `:3` "**Last Updated:** 2026-12-02 15:0x ET" | 🔴 MET / SPENT / ❌ RESOLVED, DID NOT FIRE |
| bond-state token (STATUS `:26`, TRADE `:5`, THESIS, NEXUS_BRIEF) | regime, gate_a, rearm, add, kill, posture | each field carries `@date` | `kill=MET-REC@2026-10-01`, `posture=FLAT@2026-10-30` |
| `thesis/PREDICTIONS.tsv` `Status` | each registered claim | `Date_Made` / `Timeframe` / `Date_Resolved` cells | OPEN·TRUE·FALSE·VOID (`kb_lint.py:316`) |
| `workbook/FLOW.tsv` `Status` | a transmission channel | `Last_Updated` cell | WATCH/LATENT/CONFIRMED/CONTRADICTED/CONDITIONAL/FIRED (FL-BND-09 `:10` CONTRADICTED; FL-BND-15 `:16` FIRED) |
| `workbook/VX.tsv` | per-vector score and band | `Last_Updated` cell; `[date]` prefix in Last_Signal | Score; `RETIRED` (VX-BND-09 `:10`) |
| `monitors/AUCTION_HEALTH.md` §GRADING BASIS (`:176`) + §3d rail (`:153`) | the `I'` bars | no file-level Last Updated; `:5` "Tool alignment repaired October20" and per-section declared dates | frozen per-tenor bars; JSON snapshots in `registry/auction_bars/` |
| `monitors/RETIRED_TOKENS.tsv` | retired thresholds that must never fire | `Retired_On` column | row presence + `Guard_Words` |

## 4. Deviations from standard (+ why)

**Better than blueprint (verified at cutoff):**
1. Boot↔closeout pairing declared as one table (`CLOSEOUT.md:65-74`), and closeout is a runner, not a self-assessed list: rc ≠ 0 ⇒ no commit (`CLOSEOUT.md:52`), `--verify` freeze digest.
2. Mirror sync is mechanical: one `bond-state` token on STATUS, THESIS and TRADE, compared field-by-field by `mirror_check.py` (`CLOSEOUT.md:25`).
3. Retired instruments keep tombstones: auction tail struck in `CLAUDE.md:116`, `VX-BND-09` RETIRED, `RETIRED_TOKENS.tsv`.
4. A declared read manifest exists: 19 BOND rows in `PROME/registry/READS.tsv` (`:373`–`:391`), with an ATTESTATION row.

**Debt:**
- No `workbook/LEDGER_GLOB` at the cutoff; KB, VX, FLOW and PREDICTIONS open on their column header (line 1) with no `Last real data refresh` two-clock line, so `ledger_staleness.py` keys on git time.
- `TRADE.md:8` reads "OPEN 4 … BND-34 to BND-37"; BND-34 resolved TRUE (`PREDICTIONS.tsv:6`) and STATUS says OPEN 3 (`STATUS.md:105`). Fresh header (`TRADE.md:3`, 12/2) over a stale line.
- STATUS (74.97%) and MEMORY (74.80%) sit within 10 B and 64 B of the 24,412 B rotation line.
- Charter §EXIT RULES (`CLAUDE.md:142-151`) is generic template text ("1-2 hard stops", `:148`); the real apparatus is on STATUS/THESIS.
- Charter §FILES (`CLAUDE.md:215-247`) omits `NEXUS_BRIEF.md`, `PROTOCOL.md`, `AUDIT.md`, `board_log.tsv`, `registry/`, `analysis/` and the scripts `watchers.py`, `buyback_f2.py`, `fr2004_join.py`, `dm_cross_section.py`, `matrix_v2_base_rate.py`, `test_monitor_repairs.py`.
- Charter CROSS-AGENT table (`CLAUDE.md:84-101`) lists four targets; live outbox has packets to PROME (17), SAM (8), RED (5), TERRY (4) among others.
- Charter `:68` still says sovereign CDS "reconsider 8/24"; STATUS `:111` records the 12/1 re-test and next re-test 3/1/2027.

**Old-profile debt items that are dead at cutoff:** `watchers.py` un-invoked (now `boot_recompute.py:442`); BOND has zero READS rows (19 now); MEMORY at 89% (74.80%); `CLAUDE.md:43` "once Packet 7 lands" (closeout moved to `CLOSEOUT.md`); TRADE marks at `:11` (no option marks found; TRADE `:30` declares "posture file, no marks"). Red `assertion_check` selftest: **not re-checked** (no scripts run).

## 5. Load-bearing context / DO NOT TOUCH

| Item | Why | Evidence |
|---|---|---|
| Composition-failure **outbound** trigger to LIQUID stays on the old conjunctive test | changing it changes what LIQUID is told; deliberately not extended by the 8/27 ruling | `CLAUDE.md:88` |
| Dealer take dropped as bearish criterion; >18% contrarian-bullish | Will-ruled 8/27 | `CLAUDE.md:115` |
| Auction tail retired, unscoreable; never key a gate on it | Treasury publishes no when-issued | `CLAUDE.md:116`, `RETIRED_TOKENS.tsv:2` |
| `grade_auction.py` refuses a gate below n=6; bars per tenor | thin base cannot support a gate | `grade_auction.py:63` |
| `docket_check` rc0 = nothing actionable, NOT window covered | read the VERIFIED ONLY THROUGH line; blind span is a human step | `CLAUDE.md:233`, `CLAUDE.md:28` |
| `outbox/delivered/` verified by content, not filename | filename scan misread 7 of 22 | `CLAUDE.md:167` |
| bond-state token identical on all surfaces; edit the prose and the token together | `mirror_check` fails closed | `CLOSEOUT.md:25`, `STATUS.md:26`, `TRADE.md:5` |
| Runner rc ≠ 0 ⇒ no commit; FREEZE MATCH before commit | closeout gate | `CLOSEOUT.md:52-53` |
| TRADE.md carries no marks | root rule #4 | `CLOSEOUT.md:26` |
| Composite re-sum covers only the 7 matrix rows; VX-BND-13, 15–20 listed outside | do not fold into /35 | `STATUS.md:101` |
| NEXUS_BRIEF re-pin is rewritten, never appended | fold rule | `CLOSEOUT.md:28` |
| `watchers.py`, `buyback_f2.py`, `rates_context.py` run only inside `boot_recompute.py` | renaming or moving them breaks boot 6 silently | `boot_recompute.py:442`, `:456`, `:467` |

Dead old items: the ADD re-arm "old stricter test" (gate (b) MET and SPENT, add DECLINED, position flat; not re-verified as live); the crc claim at `STATUS.md:6` (line no longer carries it).

## 6. Maturity snapshot

Grade, confidence and gaps live in `FLEET_MAP.tsv` (row `BOND`). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` (34,905 B; 50,000 B charter ceiling) |
| L1 live state | `STATUS.md:3`, `:7`, `:127` |
| L2 record | `workbook/KB.tsv` newest rows; `board_log.tsv` |
| L3 matrix | `STATUS.md:89-101` |
| L3 exit rules | `STATUS.md:103-105`, `THESIS.md:94` |
| L3 predictions | `thesis/PREDICTIONS.tsv` Status column vs `STATUS.md:105` and `TRADE.md:8` |
| L4 trade leg | `TRADE.md:5-8`, `STATUS.md:27` |
| L4 signals flowing | `outbox/`, `outbox/delivered/`, `NEXUS_BRIEF.md:2` |
| L5 ledger vintage | `workbook/LEDGER_GLOB` (absent), line 1 of KB/VX/FLOW/PREDICTIONS |
| L5 clean closeout | `registry/CLOSEOUT_LOG.tsv`, `registry/closeout_runs/` |

## 7. Open questions / comprehension gaps

1. **Selftests not run** (brief forbids scripts). Whether `assertion_check`/`closeout_check` selftests are green, and whether `closeout_run.py` v4 (STATUS `:116`, "independent reader … owed") holds, is NOT-ADJUDICATED.
2. **THESIS.md not read whole** (209 lines, 73,681 B): only head, section list, exit and threshold heads. Category 2–4 kill text not verified.
3. **AUCTION_HEALTH.md** has no file-level stamp; the scanner must use per-section dates. Whether that is sufficient is open.
4. **WQ-291 5Y dealer leg** resolves after cutoff (about 12/3, `STATUS.md:114`); a 3b state change is expected within days.
5. Not read: `PROTOCOL.md` body, `AUDIT.md`, `MEMORY.md` body, `analysis/`, `domain/`, `data/`, inboxes, closeout transcripts; FLOW/VX rows beyond the state columns; VX-BND-07 band text after WQ-814/818 only via STATUS.
6. Staleness record at cutoff (rerun the command with `46bee4f26c` in place of HEAD to reproduce): CLAUDE.md headings = IDENTITY · SPAWN PROTOCOL · OUTPUT RULES · DOMAIN SCOPE · CROSS-AGENT SIGNALS · KEY THRESHOLDS · CONVERGENCE MATRIX · EXIT RULES (Falsification) · MAIL SYSTEM · (code-block line `## YYYY-MM-DD — To:`) · WORKBOOK LOGGING RULES · TRADE.md (Required) · BOTTOM LINE (Required) · FILES. 15 boot-named files (STATUS, SCRATCH, MEMORY, PREDICTIONS, CATALYSTS, SCHEMA, KB, TRADE, NEXUS_BRIEF, monitors/*.md, cdx_proxy.py, corrections_receipts, VOCABULARIES, COMBINATION_WATCH, FORGE fetch.py). CLOSEOUT.md and closeout_run.py present; LEDGER_GLOB absent.
