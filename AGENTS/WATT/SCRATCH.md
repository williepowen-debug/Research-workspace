# WATT — SCRATCH (next-session pickup)

> **⚠️ STANDING OPERATIONAL CONSTRAINTS — re-homed here 2026-09-02 because they lived only in rotated session notes and a hot/cold split nearly retired them. These are constraints, not history.**
> **PJM DM2 rate limit:** non-member tier = **6 calls/min**. `power_watch.py` spends **1 per run** (boot spends 2 — LMP + on-peak window). **Never loop the instrument.** *2026-09-06 spend: 10 over ~30 min — 3 boot runs × 2, plus 4 deliberate pulls (9/3–9/5 tape, clean + stress spark windows, the 8/10–8/23 retention probe). Spaced, never bursted.*
> **DM2 verified hourly (`rt_hrl_lmps`) is BATCH-published with a VARIABLE ~1–4 day lag** — weekend days queue and land together. ***Measure the frontier at use time; never assume a fixed lag in either direction*** (L-34). The 5-min feed fails **LOUD** (0 rows); **`solar_gen`/`wind_gen` fail SILENT** (a full 24 rows of `0.0`) — **never infer absence semantics from a sibling feed** (L-37).
> **An unfiltered `rt_hrl_lmps` query + a row cap = silent truncation, not an error.** Always pass `pnode_id`.
> **File sizes are capped by fleet rule, not by me:** every boot-read surface **< 32,550 B** (root `CLAUDE.md` §Data Hygiene). This file and `STATUS.md` are both boot-read. **Check before writing, not after.**


---

## CURRENT PICKUP — December 18, 2026 (PROME spawn, DOCKET line 1666; written 2026-12-18 15:56 ET)

**State:** P1/P2/P3/P4 = 3/5/4/2, composite **14/20**, unchanged. **Done:** P4 compression rule encoded (WQ-922 A) [KB283]; `tape_scan.py` repaired, 70 of 70 checks, not independently verified, live path untested; PJM 2027 large-load adjustments read: vetting, not falling demand [KB279/280]; PJM's plan to move the May 2027 auction read [KB281]; WATT-17 HIT [KB282]; inbox drained. Previous pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-12-18_before-pjm-load-review.md`.
**Blocker:** PJM refuses the price key again (HTTP 401, December 18) [KB284]. It needs the account holder. **Tape from December 15 16:05 EPT is UNKNOWN, not quiet.** Keep the STATUS cutoff line as it is until a later tape is read.
**When the key answers:** one request first; then `tape_scan.py` from the cutoff (first live run of the repaired script: read its output whole; rc 0 is not cited as a clean tape until PROME's reader has re-read it); then P4 day by day from December 16 against $9.68/MWh, weekdays, all 16 hours, gas close (verified hourly feed, 1 to 4 day lag). Do not use the `power_watch.py` window average for the P4 rule: it mixes in weekends. The unverified feed keeps about 15 days, so the December 15 evening ages out about December 30; the verified feed keeps 186.
**Remaining:** (1) posting ids 105624 and 105625: the PJM posting page timed out again December 18; PJM's December operations report (early January) lists them. (2) The charter's yellow "compresses 25%" has no reference; ungraded, flagged to PROME. (3) Unread: ER27-520 (matters for WATT-08), ER27-522, ER27-126, rehearing bodies in ER26-3515, Exelon's EL27-11, the 13-state governance complaint, the PUCT December 17 meeting record and Project 58000.

**Next dated checks:** December 21 PJM workshop on the auction move. **December 22 after 16:00 ET auction results (WATT-14/15 by December 31; no results = NO-VERDICT).** December 24 EO 14421. December 31 DOE Wagner 202-26-25B ends. January 5 Section 301 comments, January 25 hearing. January 8 utility papers, **January 15 PJM 2027 forecast posted**, January 26 review. January 10/11 Beijing B1 T1. January 29 Texas withdrawal deadline. Late January GE Vernova Q4; early February Eaton and Exelon Q4. February 2027 PJM auction filing; Nebius Q4. February 18 DOE Eddystone ends. About March 16 FERC order on ER27-531. October 8, 2027 ERCOT study report.

**Retained limits:** PJM's printed column is exact; last year's line and the utility request are chart reads, about ±0.3 GW. Dominion and Exelon Q3 figures are secondary reads. A met demand limb on a winter morning is not a stress reading (KB222, KB263). Hedge shares, active queue total, Appalachian basis and the EIA-930 interchange gap carry. The ICE-basis spark is a different product from the DM2 proxy; never one series. Unscored views: 90% the January forecast keeps the December 18 numbers; 75% no 2030/31 auction in May 2027.

**Persistence / handoff:** closeout receipt `reports/2026-12-18_closeout-receipt.md`. No trade, card, threshold beyond the ruled rule, or spend.
