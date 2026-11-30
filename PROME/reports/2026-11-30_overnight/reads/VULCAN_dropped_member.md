**ACCEPT WITH RESIDUE** — claimed repair works; gap-member neighbour open.

# Independent read: VULCAN dropped-member repairs (semi_watch.py, mag7.py)

Reader: independent reader spawned by PROME (context cf672e9c), 2026-11-30 00:53 EST (`date`). Repair commit `2faa6dc8ac` (2026-11-29 22:47 ET). Author memo `PROME/inbox/processed/2026-11-29_from-VULCAN_sunday-night.md`; acceptance conditions `AGENTS/VULCAN/reports/2026-11-29_sunday-night/INSTRUMENT_REPAIRS.md` (R1 A1-A6, R2 B1-B6). No live fetch was made: every test ran against scratch copies of the tools with `yfinance` replaced by an in-process stub (`sys.modules["yfinance"]`). Scratch harness: `/tmp/claude-1000/-home-willi-Research-workspace-PROME/cf672e9c-6d29-4d00-8b50-2e3c2994b8f0/scratchpad/vulcan_read/` (`ce_semi.py`, `ce_mag7.py`, pre-repair copies under `pre/`). Nothing in the repository was written except this file.

## The defect, in my words

- **semi_watch.py:** `dropna(axis=1, how="any")` removes any ticker with even one missing vendor day. `_mean()` then averaged whoever was left and wrote that under the full basket label (`memory_core_1mo_pct` = "MU+SNDK" was MU alone on 11/27), with rc 0 and "OK". The basket figure changed with no tell.
- **mag7.py (layer leg):** a tier member that IS in the SPY holdings file but has no clean vendor close at the holdings date was left out of the tier sum. The tier's share was still printed as gradeable, and the `validation` cell called it `<G>-missing:`, the same word SCHEMA uses for a member that has really left the index (QRVO). A vendor failure and an index event read the same.

PROME's understanding ("a basket member whose price fetch failed was silently dropped, changing the basket figure without a tell") is **correct for semi_watch**. For mag7 it needs one refinement: the drop was not wholly silent (a `-missing:` word was written), but it was **mislabelled** as an index event, and the tier SHARE printed as gradeable. The tier **pp** cells are still partial sums after the repair (declared residue B5).

## Claims

| # | Claim | Artifact | Command | Observed | Proposed change | Token |
|---|---|---|---|---|---|---|
| 1 | Original semi_watch defect: pre-repair `_mean` returns MU alone for MU+SNDK | `2faa6dc8ac^:AGENTS/VULCAN/tools/semi_watch.py` `_mean` | pre-repair copy, `_mean({"MU":-34.2}, MEMORY_CORE)` | `-34.2` | none | VERIFIED |
| 2 | Original mag7 defect: AVGO unpriced gave a numeric T1 share and `T1-missing:AVGO` | `2faa6dc8ac^:.../mag7.py` `layer_contributions` | pre-repair copy, stubbed frame with AVGO NaN on the as-of date | note `T1-missing:AVGO;T2-missing:AVGO;T3-missing:AVGO`; t1% `-2.1/-4.9/-10.8/1.2` all "gradeable" | none | VERIFIED |
| 3 | A1: every dropped ticker named in notes as `dropped=` (sorted), including a column wholly absent | `semi_watch.py` `_cross_section_from_frame`, `build_row` | `ce_semi.py` cases 1, 2, 6, 8 + author test | `dropped=SNDK`; `dropped=AVGO,LRCX,SNDK,SOXX,STX,TSM`; absent AVGO named | none | VERIFIED |
| 4 | A2: any group with a dropped member is `ERR:dropped-<T>`; QQQ/SOXX keep `ERR:missing` | `semi_watch.py` `_mean`, `build_row` | `ce_semi.py` + author test | memory core and legacy memory `ERR:dropped-SNDK`; hdd numeric; `ERR:dropped-SNDK+STX` on two drops | none | VERIFIED |
| 5 | A3: spreads on an ERR input are `ERR:uncomputable` | `build_row` spreads | author test | both spreads `ERR:uncomputable` | none | VERIFIED |
| 6 | A4: any dropped ticker makes rc 1 and the verdict PARTIAL | `build_row` rc, `main` verdict map | `ce_semi.py` | rc 1 on every dropped case; rc 1 maps to "PARTIAL" | none | VERIFIED |
| 7 | A5: all present = identical to pre-repair | author test with `SEMI_WATCH_PRE` set | `SEMI_WATCH_PRE=<pre copy> python test_semi_watch.py` | 24 of 24 PASS (23 without the env var) | none | VERIFIED |
| 8 | A6: method unchanged (window, drop rule, auto_adjust) | diff of `fetch_cross_section` | `git show 2faa6dc8ac` | same `period="1mo"`, `auto_adjust=True`, same `dropna` calls moved into the helper | none | VERIFIED |
| 9 | B1: a held but unpriced tier member makes that tier's share `UNGRADEABLE` on every window, including nested tiers | `mag7.py` `_layer_membership`, `_layer_share`, wiring in `layer_contributions` | `ce_mag7.py` cases B, C, D (end-to-end, not just the helpers) | AVGO NaN on as-of date, AVGO all-NaN column, AVGO column absent: T1/T2/T3 `UNGRADEABLE` on 1/5/21/63d; platform numeric | none | VERIFIED |
| 10 | B2: `validation` separates `-unpriced:` from `-missing:` | same | `ce_mag7.py` B and E | `T1-unpriced:AVGO;...` vs `LEGACY-missing:QRVO` | SCHEMA row for `LAYER_SERIES.tsv validation` (line 131) still describes only absent members and `all-declared-members-priced`; it does not name the new `-unpriced:` token (doc drift, owner's call) | VERIFIED |
| 11 | B3: a member absent from holdings does not make a share UNGRADEABLE | same | `ce_mag7.py` E | QRVO absent: all shares numeric | none | VERIFIED |
| 12 | B4: all priced = pre-repair shares and note | same | `ce_mag7.py` A vs pre-repair; platform share identical pre/post in case B | identical | none | VERIFIED |
| 13 | B5: pp cells unchanged and still partial sums when a member is unpriced | same | pre vs post on case B | t1_pp `0.0636/0.1456/0.3226/-0.0356` identical pre and post | residue already declared by author; nothing new | VERIFIED |
| 14 | Author test counts 24 and 15 | `tools/test_semi_watch.py`, `tools/test_mag7_layer.py` | run in scratch | 24 and 15 only when the pre-repair env vars are set; 23 and 14 otherwise. The 15th mag7 check is a source-text grep (`"unpriced" not in src`), not a behaviour test | none (counts are reproducible as stated) | VERIFIED |
| 15 | Author's mag7 tests exercise only the extracted helpers, never `layer_contributions` itself | `test_mag7_layer.py` | read | no call to `layer_contributions`; wiring untested by author. My end-to-end runs (row 9) cover it | none | VERIFIED |
| 16 | Live `--dry-run` receipts (22:44 `ERR:dropped-SNDK`; 22:46 `T2-unpriced:SNDK;T3-unpriced:SNDK`) | memo; `INSTRUMENT_REPAIRS.md` Results | not reproduced (no live fetch, per brief) | — | none | UNKNOWN |
| 17 | An unpriced member still leaves mag7 rc 0 and LAYER rows are written | `mag7.py` `main` write path | read | no rc or write gate keyed on `unpriced_tiers`; rows written with partial pp cells. Consistent with B5's declared residue; the cell-level UNGRADEABLE and the `validation` word are the only tells | none beyond B5 | VERIFIED (by reading) |
| 18 | Console line prints `UNGRADEABLE%` when the window is gradeable but T1 is unpriced | `mag7.py` `main`, T1 share print: `f"{r['t1_share_pct']}%" if r['share_state']=='gradeable'` | read | cosmetic only; the TSV cell is correct | one-line cosmetic, owner's call | VERIFIED (by reading) |

## Counterexamples (my own; none are in the author's tests)

| # | Input | Expected | Observed |
|---|---|---|---|
| CE1 (missing information / stale member, **the one that matters**) | mag7 end-to-end: SNDK's true path jumps +50% at row -7, then flat. Vendor has NO SNDK closes for rows -7..-2 but has closes at both ends (row -8 and the as-of date). This is the shape of SNDK's known vendor gap (no closes 11/20-11/27) if closes resume without a backfill before the 12/04 slot. | Either flagged (`-unpriced` or similar) or a correct figure | Note `all-declared-members-priced`, no flag. `layer_contributions` forward-fills the gap (`pxm.ffill()`), so the whole pre-window jump lands in the window. T2 share: **1d -50.7 vs truth -3.3; 5d -47.4 vs truth 0.0**; 21d/63d within 0.4 of truth. Wrong-but-plausible, no tell. The code comment says "PRICED only if it has a clean close at both ends of the window", but the code only checks the as-of date and a total count of 64 closes, never each window's start. This is pre-existing code the diff did not touch, but it is the same defect class (a member's missing vendor days change a tier figure without a tell). Magnitude in the synthetic test is inflated (SNDK weight about 2.9% there; real SPY weight is far smaller, INFERRED), so the real error is likely a few points of T2/T3 share on the 1d/5d windows, not 50. |
| CE2 (stale member, semi_watch) | SNDK closes present every day, but the vendor repeats one frozen close for the last 8 sessions | Ideally a tell | rc 0, `memory_core_1mo_pct=1.12`, notes `window=...` only. Not detectable by any rule in the repair; not claimed by the author. |
| CE3 (stale frame, semi_watch) | Whole vendor frame ends 10 sessions early, no member missing | A tell that the window is stale | rc 0, numeric, the only tell is `window=2026-10-30->2026-11-16` in notes while `trade_date` is today. Pre-existing, outside the repair. |
| CE4 (partial failure, semi_watch) | A final partial bar where only half the tickers have a print | Every affected group ERR, PARTIAL | 6 tickers named in `dropped=`, 9 field errors, rc 1. PASS. |
| CE5 (all-fail) | semi_watch: all NaN, and download raises. mag7: every holding NaN, and download raises | Loud failure | semi_watch: `ERR:thin-history rows=0` / `ERR:RuntimeError boom` on all 11 equity fields, rc 1 (spot leg stubbed OK, so not rc 2; pre-existing rc rule). mag7: `ERR:zero-priced-holdings`; `ERR:download-RuntimeError`. PASS. |
| CE6 (all tier members unpriced, mag7) | Every T1-T3/PLATFORM/LEGACY member NaN on the as-of date, three other names priced | All shares UNGRADEABLE | All four shares UNGRADEABLE on all windows; pp cells read 0.0000 (B5 residue at its extreme: a tier pp of 0.0000 with every member unpriced is a plausible-looking number). |
| CE7 (wrong owner / key form, mag7) | A tier member (META) held under a different key in the holdings file | — | Read as `PLATFORM-missing:META` (index-event word) and platform share stays numeric as a partial sum (22.5 vs 26.3 at 21d). By design under B3; the `-missing:` word is the tell. Low. |

## Five neighbour categories

- **Ordinary:** all present / all priced reproduce pre-repair output (claims 7, 12). Done.
- **Overlap:** SNDK in two semi_watch baskets and AVGO across nested T1/T2/T3 both ERR/UNGRADEABLE together (claims 4, 9). Done.
- **Wrong owner:** CE7 (a member under a different key reads as an index exit). Low; by design.
- **Missing information:** absent column, all-NaN column, last-day NaN all caught (claims 3, 9); the mid-window gap with closes at both ends is NOT caught in mag7 (CE1).
- **Concurrent activity:** N/A for the logic: both tools are single-process appenders and the repair adds no shared state; a vendor flake differing between a dry run and the written run is caught by whichever run hits it.

## Four completion states

- **IMPLEMENTED:** yes, both, commit `2faa6dc8ac`.
- **TESTED:** yes by the author (24/24 and 15/15 with the pre-repair env vars set; 23/14 without), helper-level only for mag7.
- **INDEPENDENTLY VERIFIED:** yes for the claimed acceptance conditions A1-A6 and B1-B4, including the end-to-end mag7 wiring the author did not test (this read). The live dry-run receipts are not reproduced (UNKNOWN).
- **STILL UNRESOLVED:** (1) CE1: mag7 forward-fills a member with a mid-window vendor gap and reports it as priced, so 1d/5d tier shares can be wrong with no tell. This is live for 12/04 if SNDK's closes resume without a backfill. The cheapest guard is for VULCAN to check SNDK's vendor history in the window before citing 1d/5d T2/T3 shares. The method fix belongs to the owner; I propose no checker. (2) B5, declared by the author: pp cells stay partial sums when a member is unpriced (CE6 shows 0.0000). (3) semi_watch stale-frozen member and stale-frame cases (CE2, CE3) are undetected; neither was claimed. (4) SCHEMA line 131 does not document `-unpriced:`. (5) Cosmetic `UNGRADEABLE%` console print.

## What turned out wrong in the brief or launch message

- PROME's one-line understanding fits semi_watch exactly. For mag7 it was not a silent drop: it was a mislabel (`-missing:`) plus a share that printed as gradeable, and the pp cells remain partial after the repair.
- Author's test counts "24 of 24" and "15 of 15" hold only with the `SEMI_WATCH_PRE` / `MAG7_PRE` environment variables pointing at the pre-repair code; a plain run gives 23 and 14. This is not wrong, but the memo does not say it.
- Nothing else found wrong.
