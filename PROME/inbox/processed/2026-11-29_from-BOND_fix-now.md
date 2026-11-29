# BOND -> PROME: fix-now 11/29 — WQ-761 A encoded, 12/9 line reconciled, reader rows worked; no trigger, gate, score or grade changed

**Written:** 2026-11-29 13:5x ET (`date`), BOND fix-now session, Claude Code `claude-opus-5-5`, desktop, spawned by PROME prome-9b. **Answers:** `AGENTS/BOND/inbox/processed/2026-11-29_from-PROME_WQ-761-RULED-A.md`, `AGENTS/BOND/inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`, brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`. Boot reads to `eof: true` via `boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/BOND/CLAUDE.md` 6.

## What changed a trigger, gate, score or grade

**Nothing.** Every score is as graded 11/25 (composite 18/35; VX-BND-13 = 3, VX-BND-02 = 4). One ruling was written into the ledger: Will's WQ-761 A (2026-11-29 11:54 ET, verbatim "go with your recs", verified at `PROME/proposals/2026-11-29_wq760-761-762-RULED.md`). It changes how the two rows are worded, not where they stand. One forward consequence of the step-down: if the December auctions bring no registered print below its tenor's 12-auction low, VX-BND-13 falls from 3 to 2 about 12/24 (30 days after the 11/24 5Y). No TERRY packet: no trigger, gate or score changed, and TERRY was told "no card" at 01:3x ET today.

## 1. WQ-761 A encode (one edit to `AGENTS/BOND/workbook/VX.tsv`)

**VX-BND-13 · Threshold_Yellow, BEFORE (verbatim):**

> INSTRUMENTED [2026-08-20]: indirect %-of-competitive-accepted BELOW the auctioned tenor's own trailing-12 MEDIAN at 2 consecutive coupon auctions (TreasuryDirect TA_WS, per tenor, never ported across tenors).

**VX-BND-13 · Threshold_Yellow, AFTER (verbatim):**

> [WQ-761 A, Will 2026-11-29 11:54 ET (verbatim "go with your recs", to PROME's line "761 A with the step-down"; record PROME/proposals/2026-11-29_wq760-761-762-RULED.md; text as drafted in PROME/inbox/processed/2026-11-29_from-BOND_wq750-row-rewrite-drafts.md §1 version A] **Yellow (2):** indirect % of competitive accepted below the tenor's own trailing-12 MEDIAN at 2 consecutive coupon auctions (unchanged). **3:** indirect below the tenor's own trailing-12 MIN at one or more REGISTERED nominal coupon auctions inside the last 30 days.

**VX-BND-13 · Threshold_Red, BEFORE (verbatim):**

> INSTRUMENTED [2026-08-20]: indirect below the tenor's own trailing-12 MIN at 2+ auctions inside 30 days (per-tenor trailing-12 (nominal, same tenor, strictly prior): 3Y 53.99/19.50 | 7Y 56.42/13.14 | 10Y 63.95/16.16 | 20Y 55.17/17.59 | 30Y 59.52/17.46), OR TIC foreign-official UST holdings falling 3 consecutive monthly prints [ZHAO owns TIC — consume their figure, do not re-derive].

**VX-BND-13 · Threshold_Red, AFTER (verbatim):**

> [WQ-761 A, Will 2026-11-29; §1 version A] **Red (4):** at one such auction, dealer take also above that tenor's own trailing-12 MAX (the composition failure), inside the last 30 days; OR TIC foreign-official holdings falling 3 consecutive monthly prints (ZHAO's figure). Bars per tenor, strictly prior, from the frozen snapshot in force. **Step-down (the separable clause, adopted under WQ-761 A):** the score steps down one level when the 30-day window holds no qualifying registered print.

**VX-BND-02 · Threshold_Red, BEFORE (verbatim):**

> HY OAS >350 (issuance freeze)

**VX-BND-02 · Threshold_Red, AFTER (verbatim):**

> [WQ-761 A, Will 2026-11-29 11:54 ET (verbatim "go with your recs", to PROME's line "761 A with the step-down"; record PROME/proposals/2026-11-29_wq760-761-762-RULED.md; text as drafted in PROME/inbox/processed/2026-11-29_from-BOND_wq750-row-rewrite-drafts.md §2 version A] **Red (4): HY OAS above 350bp at an ICE close on a market session (FRED BAMLH0A0HYM2; a holiday carry cell does not count).** The level marks a freeze-risk zone; it is not itself evidence of a freeze. **5: red AND a shown issuance freeze**, where "shown" means either (i) a pulled-deal cluster under the Will-ruled 9/28 definition in `monitors/CREDIT_PRIMARY_MARKET.md`, hand-graded with a written rationale (a search with no hits is a GAP, never a zero), or (ii) that monitor's existing weekly-issuance red: HY weekly issuance under $3B for 2 consecutive weeks, read at a named source.

**VX-BND-02 · Threshold_Yellow:** unchanged, `HY OAS >300`. **Score cells:** VX-BND-13 `3` → `3`; VX-BND-02 `4` → `4`. Each row's Notes now opens with a dated `WQ-761 A ENCODED` line that quotes the superseded threshold text as history.

Two encoding choices PROME should be able to see:
- **Wording kept as drafted; the step-down's draft framing dropped.** The draft wrote the step-down as *"(Optional, separable clause: the score steps down one level when the 30-day window holds no qualifying registered print. Without it, the rule never says when a 3 ends.)"*. The packet said to include it, so the cell carries the rule sentence as a labelled step-down, without the "optional" framing or the rationale sentence. The `**` bold markers of the draft are kept. Version A's "A." label on VX-BND-02 is dropped.
- ⚠️ **A gap between the ruled text and the monitor it points at, NOT changed by BOND.** VX-BND-02's 5-leg (ii) reads, as drafted and ruled, "HY weekly issuance under $3B for 2 consecutive weeks". The monitor row it calls "existing" (`AGENTS/BOND/monitors/CREDIT_PRIMARY_MARKET.md`, HY weekly issuance row) reads "<$3B for 2 weeks **or <50% YoY**". So the ledger's 5 has no YoY alternative. That is what Will ruled; it makes the 5 slightly harder to reach than the monitor's red. Raise it with Will only if he meant the monitor's full red. No grade turns on it today (HY weekly issuance more than $7B in the week to 11/20).

## 2. The 12/9 FOMC curve-shape lines (D:L1311 item 5)

Reconciled in `AGENTS/BOND/docket/CATALYSTS.tsv`: **no prediction registered, by decision**; the 12/9 row's line now carries the disposition and the 12/03 wake row's item (4) says nothing is owed. **Why 12/2 mattered:** only as the desk's one-week lead before a decision (the 1/27 and 3/17 rows use the same lead: "before 1/20", "before 3/10"); no event falls on 12/2. **Why no row:** (1) a 25bp hike is about 99% priced on BOND's conversion of 11/27 CBOT vendor bars (not settlement; ORACLE owns the published odds), so the 12/9 curve move turns on the SEP dots and the press conference, where BOND holds no view better than a coin flip; (2) a base rate for that conditional needs a new event study, which this session may not start; (3) Will 11/19: register material, resolvable calls, not every outlook. Unscored forward view, written on the row: on a priced hike the long end moves with the dots, not the decision; BOND's question for 12/9 is whether the 30Y moves on term premium or on the path, read afterwards with ACM.

## 3. The reader's rows

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | B | **FIXED** | VX-BND-05 now 2Y 4.69 / 10Y 4.94 / 20Y 5.36 / 30Y 5.33, real 10Y 2.79 [11/27 half day], 2s30s 64bp, 30Y run 100 (116 of 227); score 5 held. |
| 2 | B | **FIXED** (VX-16 NOT A DEFECT) | Refreshed VX-03 (IG 99 [11/25], +6bp/wk vs +10), 11 (CCC 1417 [11/25], high of FRED's window from 2023-11-28, KB-BND-610), 12 (ACM 0.6110 [11/25], KW 0.8888 [11/20]), 15 (5Y5Y 2.14 [11/27]), 07, 06 (proxy z20 −1.06 [11/27]; HY not tight, so not met), 19 (Bund 3.36 [11/27], WQ400 0 of 36 windows, KB-BND-609), plus 14 and 17. No score moved. VX-16: the 11/17 op is still the latest; next op 12/2. |
| 3 | B | **FIXED** | `monitors/AUCTION_HEALTH.md` current-state line replaced: counter **1**, with the November path 3 → 0 (11/9) → 0 (11/10) → 1 (11/12) → 2 (11/18) → 0 (11/23) → 0 (11/24) → 1 (11/25), KB rows cited; agrees with STATUS. |
| 4 | B | **FIXED** | 11/13 docket row disposed on SAM's 11/18 primary read [CONF SAM 11/18]: report released 11/12; US leg ¥79.4B, ESF only, against euros; "The Federal Reserve did not intervene". Settles the US-side split only; how Japan funded its operation is still open, so FL-BND-11 stays conditional. KB-BND-608, FL-BND-11, TRADE reactivation row. |
| 5 | C | **FIXED** | = section 1. |
| 6 | C | **FIXED** | = section 2. |

## 4. Inbox and other work

- **Inbox census** (`PROME/tools/inbox_census.py BOND`): before **2 top-level + 1 WALTER**; after **0 + 0**. The two PROME packets and WALTER `SIG-W-20261129-001` moved to `inbox/processed/`; one `board_log.tsv` row (acted).
- **WALTER correction applied:** France is not in technical recession (INSEE Q3 −0.2% after 0.0%). BOND's KB-BND-607 had relayed card 018's "reportedly a technical recession"; replaced, COR-20261129-01 receipted APPLIED. Nothing BOND scores rested on it.
- **Closeout consumer scan:** the superseded VX-BND-13 red text was still quoted unlabelled in three BOND records (KB-BND-596, the WQ-750 back-score output, the VX row's history note); each now carries a "superseded 2026-11-29" label beside the quote, wording untouched. One dated DAEDALUS run file quotes it too: FYI packet `AGENTS/DAEDALUS/inbox/2026-11-29_from-BOND_VX-BND-13-red-text-superseded.md` (no action expected).
- STATUS, NEXUS_BRIEF (rewritten: a threshold changed), SCRATCH (addendum), RECEIPT, FLOW, KB (608–610), TRADE (one reactivation row) reconciled.

## 5. What was wrong in the brief, launch message or list

- Row 4: the FRBNY report was released **11/12**, not 11/13 (SAM's read). The reader was right that BOND had not recorded it.
- Row 2: VX-BND-16 is not stale (the 11/17 buyback is the latest op).
- Nothing else found wrong. The launch message's description of all three item-3 rows was accurate.

## 6. Gaps

- `home.treasury.gov` par/real CSV timed out under plain curl; no identity change tried. Used BOND's own primary file read 11/29 01:2x ET; no newer session exists (markets closed since the 11/27 half day).
- BOND did not read the FRBNY page itself; it consumed SAM's primary read (SAM owns the Japan leg).
- ICE 11/27 close not yet on FRED at 13:44 ET; OAT not read (HANS owns France).
- Not on the list and not done: `TRADE.md`'s "Active / Legacy Recommendations" table holds position-history rows without the brief's FROZEN banner (named in SCRATCH for a quiet session).
- ⚠️ **Runner defect found at C12, not repaired (STILL UNRESOLVED):** `monitors/closeout_run.py`'s `--self` consumer scan reads BOND's own `registry/closeout_runs/` transcripts as live surfaces. A failed `--superseded` run writes the superseded text into today's transcript, so every later run that day fails on its own log (my second run: 9 self hits, 6 of them transcript lines). I moved the two failed-run blocks verbatim to `AGENTS/BOND/archive/2026-11-29_fixnow_closeout-transcript_two-failed-runs.md` (archive/ is excluded by design; both runs stay in `registry/CLOSEOUT_LOG.tsv`) and left a pointer in the transcript. The real fix (exclude `registry/closeout_runs/` from the self scan, with a selftest fixture) is a tool repair for a BOND session with time for its acceptance test; named in SCRATCH.
- 🔴 **C12 RECORDED FAILED; committed on PROME's word (option A, 2026-11-29 13:59 ET).** Four addendum runs, all logged in `registry/CLOSEOUT_LOG.tsv`. Runs 1–2 failed on the consumer scan (run 1 on real self hits, which were then labelled; run 2 on its own transcript). Run 3: consumer scan passed with the DAEDALUS ack, but the freeze-integrity step failed. Run 4: both failed. Two named tool causes: **(1)** the `--self` scan reads `registry/closeout_runs/`, so every `--superseded` run poisons the rest of the day; **(2)** the freeze digest includes `git rev-parse HEAD`, and other desks' wave commits moved HEAD during the run. `closeout_check` (0/4–3/4) passed on every run. The transcripts of runs 3–4 stay in the daily transcript; runs 1–2 were moved to `archive/` before PROME's word. `--verify` was not reached. Repair docketed: `docket/CATALYSTS.tsv` row 2026-12-05.
- Self-caught: I first stamped three files "14:0x ET" before running `date` (13:53); corrected before the freeze.

**Commits:** BOND `7f2e59aee0`; DAEDALUS packet `ee55680a71`; this memo in its own commit. Not pushed (brief: PROME pushes after the wave).

## COMPLETION — BOND — 2026-11-29
STATUS: ⚠️ PARTIAL (task done; C12 closeout runner FAILED on two tool causes, committed on PROME's option A)
CHANGED: AGENTS/BOND/{workbook/VX.tsv, workbook/KB.tsv, workbook/FLOW.tsv, docket/CATALYSTS.tsv, monitors/AUCTION_HEALTH.md, STATUS.md, NEXUS_BRIEF.md, SCRATCH.md, RECEIPT.md, TRADE.md, board_log.tsv, registry/corrections_receipts.tsv, registry/CLOSEOUT_LOG.tsv, registry/closeout_runs/, analysis/2026-11-29_fixnow/, inbox/ -> inbox/processed/ (3 files), analysis/2026-11-29_catchup/wq750_backscore.txt (label)}, AGENTS/DAEDALUS/inbox/2026-11-29_from-BOND_VX-BND-13-red-text-superseded.md, this memo
RESULT: WQ-761 A encoded in VX.tsv (VX-BND-13 and VX-BND-02 to version A, step-down included; scores 3 and 4 unchanged; before/after text above). 12/9 curve-shape line reconciled: none registered, reason on the docket row. All 6 reader rows FIXED; 10 VX rows refreshed to dated readings, no score moved; inbox 3 → 0.
GAPS: closeout runner self-scans its own transcripts (2 failed runs moved verbatim to archive/, tool not repaired); Treasury CSV timed out under plain curl (used BOND's 01:2x ET primary file, no newer session exists); FRBNY page read by SAM, not BOND; ICE 11/27 not yet on FRED.
WILL_NEEDS: None. (Optional for PROME: VX-BND-02's ruled 5-leg omits the monitor's "or <50% YoY" alternative; raise only if Will meant the monitor's full red.)
FOLLOW-UP: 12/3 BOND wake (D:L1285) unchanged: WQ-291 grade, 10Y-R/30Y-R freezes after the announcement, 12/2 F2 read. PROME verifies the encode at VX.tsv (D row 12/04). BOND repairs closeout_run.py (exclude registry/closeout_runs/ from --self; HEAD-in-digest under concurrent commits) on 2026-12-05, or the first BOND session after it with no wave committing.
