# Agent Profile — VULCAN

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `workbook/EXIT_PROTOCOL.md` (head, headings, §1, §2, §4c, §7, newest entries), `TRADE.md`, `workbook/PREDICTIONS.tsv` (header, all 6 rows by state), `THESIS.md`, `NEXUS_BRIEF.md`, `SCRATCH.md` (top block), `LESSONS.md`, `CHANNEL_DETAIL.md`, `SCHEDULED_RUNS.md`, `docket/CATALYSTS.tsv` (header), `workbook/LEDGER_GLOB`, `workbook/GPU_INSTRUMENT_SPEC.md`, `workbook/MU_FQ4_RESOLVER.md`, `workbook/S2_SERIES.tsv` (tail), `MEMORY_CYCLE/README.md`, `MEMORY_CYCLE/S2_PREDICTIONS.tsv`, `CRWV/README.md`, docstrings of `boot.py`, `tools/closeout_check.py`, `scripts/validate_workbook.py` · listed only: `archive/`, `inbox/` (incl. processed), `reports/`, `CRWV/archive/`, `outbox/`, other tools and tests
**Staleness:** refresh when ANY fires — (1) the BOOT SEQUENCE whole-read set changes (at cutoff: `SCRATCH.md`, `STATUS.md`); (2) the charter's `## ` section list changes (fingerprint at cutoff `9add9af8`); (3) `workbook/EXIT_PROTOCOL.md` gains a §4d flip heading, i.e. the §7 dated rewrite executes (count 0 at cutoff); (4) `TRADE.md` names a different TERRY card (at cutoff `CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md`) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)/AGENTS/VULCAN" && echo "boot-whole-reads: $(grep -oE 'Read .[A-Z_]+\.md. whole' CLAUDE.md | tr '\n' ' ')"; echo "charter-sections: $(grep '^## ' CLAUDE.md | md5sum | cut -c1-8)"; echo "exit-4d: $(grep -c '^### .*4d\.' workbook/EXIT_PROTOCOL.md)"; echo "trade-card: $(grep -oE 'setups/[A-Za-z0-9_.-]+\.md' TRADE.md | head -1)"`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Class | Market — AI-capex / semiconductor / memory cycle as systemic-risk transmission, "not a semiconductor-earnings desk" | `CLAUDE.md:4-5`; ROSTER row `PROME/ROSTER.md:92` |
| Channels | Five core, composite /25: S1 concentration · S2 memory · S3 power · S4 supply (Taiwan/export controls) · S5 financing (core since 2026-08-03) | `CLAUDE.md:77-85` |
| Shared root | S1, S3 and S5 share one AI-demand root, counted once; S4 is the only cleanly independent root; S5 independence unsupported this quarter (WQ-689 B) | `CLAUDE.md:19`; `STATUS.md:31` |
| State at cutoff | 15/25 (S1 3 · S2 2 · S3 3 · S4 3 · S5 4); fired channels 1 of 5 (S5, two events). **Since cutoff: 16/25 from 2026-12-04** (S2 2 → 3 on VULCAN's rule pre-stated 10/15, TrendForce 11/19 NAND contract forecast cut, KB-VULCAN-536; the S2 band is NOT FIRED; fired channels still 1 of 5; S2 shares the AI-demand root, counted once) | `STATUS.md:25`, `:65` at cutoff; `STATUS.md:27` on 12/05 |
| Routing | Out to VIOLET, HENRY, WATT, CARL, ZHAO/HAWK, BROCK, LIQUID; in from ZHAO, HAWK | `CLAUDE.md:6`, `:152-159` |
| Reports to / built | PROME; built by DAEDALUS 2026-07-10 | `CLAUDE.md:7` |

What it is for: keep each `event → mechanism → repricing` channel live with one dated read, and say plainly when a channel or the thesis is dead.

## 2. File anatomy

Tracked at cutoff: 1,029 files. Sizes measured with `git ls-tree -l 46bee4f26c`.

| Top level | Files | Bytes | Holds |
|---|---:|---:|---|
| root files | 12 | 449,184 | charter, state, thesis, trade, brief, lessons, `board_log.tsv` (136,008), `boot.py` (26,225) |
| `workbook/` | 17 | 2,725,914 | ledgers, kill rail, GPU spec, `LEDGER_GLOB` |
| `CRWV/` | 107 | 883,199 | CoreWeave company KB and frozen source library |
| `MEMORY_CYCLE/` | 6 | 204,884 | S2 working model; `S2_PREDICTIONS.tsv` is generated |
| `tools/` · `scripts/` | 10 · 6 | 188,931 · 71,686 | instruments, closeout checker, validator, KB catalog, tests |
| `docket/` · `registry/` | 2 · 1 | 56,294 · 8,839 | `CATALYSTS.tsv` forward obligations; correction receipts |
| `reports/` · `archive/` | 148 · 72 | 65,182,016 · 1,521,052 | dated research; frozen history (listed only) |
| `inbox/` · `outbox/` · `sources/` | 641 · 6 · 1 | 1,758,166 · 53,513 · 0 | packets (listed only) |

Key files (bytes at cutoff):

| File | Bytes | Role |
|---|---:|---|
| `CLAUDE.md` | 34,931 | charter; FILES table `:202-226` is the navigation map |
| `STATUS.md` | 31,620 | canonical scores, bands, fired-count, live reads, owed items (97.1% of the 32,550 B read cap) |
| `SCRATCH.md` | 23,965 | resume; one `READ THIS BLOCK FIRST` block plus `RECONCILE` lines |
| `NEXUS_BRIEF.md` | 31,250 | curated sync for NEXUS (96.0% of the cap) |
| `THESIS.md` | 28,890 | per-channel causal stage tables; header dated 2026-10-20 |
| `CHANNEL_DETAIL.md` | 49,612 | cold evidence, on demand, not a boot read |
| `TRADE.md` | 8,287 | dated mechanism review, CoreWeave falsifiers F1–F5 |
| `workbook/EXIT_PROTOCOL.md` | 36,074 | kill rail |
| `workbook/PREDICTIONS.tsv` | 11,509 | 6 OPEN rows only; resolved rows archived |
| `LESSONS.md` | 60,755 | L-31 to L-135 live; L-01–L-30 archived |

Changed since the prior body: `CLAUDE.md` was repaired on 2026-10-20 (pre-repair copy archived) and the company work moved into `CRWV/`.

## 3. Per-dimension local representation

| Dimension | Where | Local form |
|---|---|---|
| Thesis | `THESIS.md` `## S1`…`## S5` stage tables; `EXIT_PROTOCOL.md:15` one-sentence thesis | Stage · Mechanism · State as of date; STATUS owns scores |
| Convergence | `STATUS.md:15-27` | 7-column matrix incl. Local state and Independence; machine-read per-channel arithmetic line `:25`, validated against `workbook/VX.tsv` |
| Invalidation | `workbook/EXIT_PROTOCOL.md` §1 four-leg thesis kill, §2 channel kills with migration path, §4c live flip; triad in `STATUS.md:44-61` | Standing rule · state @ level · FIRED / NOT FIRED |
| Thresholds | `CLAUDE.md:112-128` banded table (Yellow/Orange/Red/Routes to) | S5 PULLED definition Will-ruled 10/09 `:125`; live values in STATUS |
| Predictions | `workbook/PREDICTIONS.tsv` (id, made, channel, prediction, resolve_date, anchor_type, status, conf_tier, if_falsified, criteria, resolution) | 24 registered · 17 resolved · 1 VOID · 6 OPEN (`STATUS.md:63`); new calls carry `P(TRUE)` |
| Trade | `TRADE.md` | no position table; names TERRY's live CRWV card; five falsifiers graded 0 of 5 |
| Routing | `CLAUDE.md:150-164`; NEXUS via `NEXUS_BRIEF.md` | packets to owner inboxes; outbox crisis-only |
| Calendar | `docket/CATALYSTS.tsv` (date, event, what_to_check, threshold_signal, priority, who_cares, notes, date_class) | read by `scripts/catalyst_countdown.py`, boot leg 6 |
| Boot / closeout | `boot.py` ten legs; `tools/closeout_check.py` merged root+desk list | rc 0 / 1 / 2 |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` §1 | the thesis (four legs: capex re-accelerates, concentration unwinds cleanly, memory stays healthy, financing de-risks) | `:3` "**Newest entry: 2026-11-30 23:26 ET**" | `Met?` column ❌ / ⚠️ per leg; dated `### THESIS-KILL RE-EVALUATION` and `### LEG 4 STATE CORRECTION` entries |
| `workbook/EXIT_PROTOCOL.md` §2 | each channel S1–S5, with where its evidence migrates | same `:3` stamp | `Status` cell **ALIVE** / dead with migration |
| `workbook/EXIT_PROTOCOL.md` §4c, §7 | live bidirectional flip on the Q4 2026 hyperscaler cluster; dated rewrite trigger | `:123` trigger "FIRST of {§4c … ~2027-02-05 … · 2027-02-15}" | heading suffix `LIVE` / `RESOLVED … SPENT` |
| `STATUS.md` EXIT triad | per-channel firing state, S1 sub-reads, leading indicators | `:3` "**Last Updated:** 2026-12-01T14:20 ET" | `**NOT FIRED**` / `🔴 **FIRED 2026-10-09 (n=1)**` / `RETIRED` |
| `TRADE.md` falsifiers | CoreWeave mechanism verdict ("any one met ⇒ VULCAN withdraws the thesis") | `:3` "Mechanism review as of 2026-11-29T13:47:39-05:00. Last real data refresh: 2026-11-27." | `NOT MET · OPEN` / `RESOLVED NOT MET`; tally line `:32` |
| `workbook/PREDICTIONS.tsv` | registered forecasts, each with `if_falsified` | per row `made`, `resolve_date` (no file stamp) | `status` OPEN → HIT / MISS / FALSIFIED / VOID, row then archived |

Not scanner surfaces: `workbook/MU_FQ4_RESOLVER.md` (FROZEN 2026-10-01, spent), `MEMORY_CYCLE/S2_PREDICTIONS.tsv` (generated view), `THESIS.md` "Falsification and next resolvers" (`:105`, a pointer to EXIT_PROTOCOL).

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| Two editable KB authorities (`CRWV/KB.tsv` company, `workbook/KB_GENERAL.tsv` broader) with `workbook/KB.tsv` generated by `scripts/kb_catalog.py --write` (`CLAUDE.md:198`, `:212`) | equivalent; more structure than standard |
| Closeout uses a content-bound reconciliation key and three `RECONCILE <key> STATUS/THESIS/EXIT` lines in SCRATCH (`CLAUDE.md:48`; `SCRATCH.md:8`) | better |
| Charter warns at 85% of the read cap (`CLAUDE.md:42`) while STATUS sits at 97.1% and NEXUS_BRIEF at 96.0%; no `PROME/registry/READS.tsv` row for VULCAN at cutoff | debt |
| Four-leg thesis kill cannot complete in its registered window: leg 4(c) failed on the Firmus withdrawal (`EXIT_PROTOCOL.md:166-167`); the live falsification path until about 2027-02-05 is §4c and the channel letters | debt, owner-acknowledged; fixed only at the §7 rewrite |
| `THESIS.md` header still "Updated 2026-10-20" while individual cells carry 11/29 updates | minor debt: the header understates freshness |
| `GPU_INSTRUMENT_SPEC.md:4` header says cadence "10/09 → 11/27" while the charter has slots through December 24 (`CLAUDE.md:196`) | minor debt: stale header |
| Kill rail lives in `workbook/`, not at desk root | equivalent |

## 5. Load-bearing context / DO NOT TOUCH

| Item | Why | Evidence |
|---|---|---|
| STATUS per-channel arithmetic line | machine-read by `validate_workbook.py` (boot leg 7) against VX and the matrix | `STATUS.md:25-27` |
| STATUS S1 useful-life sub-read row | live home of VULCAN-07's gate; "Never reduce it to a pointer" | `STATUS.md:59`; `CLAUDE.md:199` |
| EXIT_PROTOCOL references predictions by ID, never restates them | a condition in two places drifts | `EXIT_PROTOCOL.md:6` |
| `workbook/KB.tsv` and `MEMORY_CYCLE/S2_PREDICTIONS.tsv` are generated | edit the authorities, then regenerate | `CLAUDE.md:198`; `MEMORY_CYCLE/README.md:46` |
| CRWV source copies frozen; never regenerate hashes | evidence integrity | `CLAUDE.md:198` |
| Two processed inbox directories (`inbox/processed/`, `inbox/WALTER/processed/`) never merged | different sources | `CLAUDE.md:31` |
| NEXUS_BRIEF rewritten only when a figure, threshold or send/wait changed; last write before commit | WQ-719 A / WQ-721 A | `CLAUDE.md:50` |
| Mag7 / semi_watch / GPU registered Friday slots: a missed slot stays MISSED, never rescued off-cadence | sampling not conditioned on the tape | `CLAUDE.md:191-192`, `:196` |
| GPU panel frozen 2026-09-13; no GPU threshold before ≥4 gradeable values and a base rate | instrument rule | `GPU_INSTRUMENT_SPEC.md:4`; `CLAUDE.md:196` |
| `MU_FQ4_RESOLVER.md` frozen above its grades | one-use resolver | `MU_FQ4_RESOLVER.md:3` |
| Position truth is Will/broker; any position needs a TERRY card and Will's [Approve] | root rule #5 | `TRADE.md:3` |
| CRLF preserved when round-tripping EDGAR ledger | `CLAUDE.md:198` | `CLAUDE.md:198` |

Old-profile items: the Friday cadence, GPU freeze, MU resolver freeze and Will-approval language are still true (cited above). Dead: "no `LEDGER_GLOB` anywhere" (it exists: `workbook/*.tsv` plus `CRWV/KB.tsv`), TRADE "No book … unchanged since 8/27", composite 14/25, predictions 17/12/5, `CLAUDE.md` 82 KB, `THESIS.md` 62.6 KB.

## 6. Maturity snapshot (where a grader reads; the grade lives in `FLEET_MAP.tsv`)

| Leg | Read |
|---|---|
| L0 charter | `CLAUDE.md` whole (identity `:15-19`, boot `:21-34`, closeout `:36-54`) |
| L1 dated current judgment | `STATUS.md:3` header; BOTTOM LINE `:86-88` |
| L2 records | `workbook/PREDICTIONS.tsv`; `CRWV/KB.tsv` + `workbook/KB_GENERAL.tsv`; `board_log.tsv` |
| L3 convergence | `STATUS.md:15-27` |
| L3 exit rules | `workbook/EXIT_PROTOCOL.md` §1, §2, §4c; triad `STATUS.md:44-61` |
| L3 predictions resolving | `STATUS.md:63` calibration line |
| L3 dated falsification surface | `EXIT_PROTOCOL.md:3` stamp and `:127` dated rewrite trigger |
| L4 trade leg | `TRADE.md:19-21` (live TERRY card); TERRY card cites VULCAN (`AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md:109`) |
| L4 signals flowing | packets in neighbours' inboxes; `NEXUS_BRIEF.md:5` pin; neighbour citations e.g. `AGENTS/VIOLET/STATUS.md:94`, `AGENTS/HENRY/STATUS.md:101` |
| L5 clean closeouts | top `SCRATCH.md` block (`:1`, `RECONCILE` lines `:8`) plus `tools/closeout_check.py` output; confirm-read of two current closeouts is owed |

## 7. Open questions / comprehension gaps

- Not read: `CLOSEOUT_RATIONALE.md`, `docket/README.md`, `workbook/SCHEMA.tsv`, `VX.tsv`, `FLOW.tsv`, the series ledgers beyond `S2_SERIES.tsv`'s tail, `board_log.tsv`, `registry/corrections_receipts.tsv`, all `CRWV/` files except `README.md`, the docstrings of `semi_watch.py`, `mag7.py`, `tsmc_watch.py`, `edgar_watch.py`, `gpu_panel.py`, `catalyst_countdown.py`, `kb_catalog.py`, `crwv_library.py`, and every test file. Section 5's tool rules are cited from the charter, not from code.
- Whether NEXUS reads `NEXUS_BRIEF.md` whole is not established; no READS row declares it. The working tree (after cutoff) has an untracked `AGENTS/VULCAN/registry/READS_DECLARATION.tsv`; not read, not at cutoff.
- Consumer side checked only by grep at cutoff (VIOLET, HENRY, WATT STATUS each cite VULCAN once; NEXUS six times; TERRY's card once). Whether those reads are current was not verified.
- The L5 confirm-read of two current closeouts was not done here.
- `CLAUDE.md:6` names VIOLET, HENRY and WATT as the fed desks, while the live trade card's thesis owner is LIQUID; whether the role line should name LIQUID/TERRY is the owner's call.
