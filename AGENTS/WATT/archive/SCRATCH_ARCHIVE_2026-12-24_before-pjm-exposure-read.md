# WATT — SCRATCH (next-session pickup)

> **⚠️ STANDING OPERATIONAL CONSTRAINTS — re-homed here 2026-09-02 because they lived only in rotated session notes and a hot/cold split nearly retired them. These are constraints, not history.**
> **PJM DM2 rate limit:** non-member tier = **6 calls/min**. `power_watch.py` spends **1 per run** (boot spends 2 — LMP + on-peak window). **Never loop the instrument.** *2026-09-06 spend: 10 over ~30 min — 3 boot runs × 2, plus 4 deliberate pulls (9/3–9/5 tape, clean + stress spark windows, the 8/10–8/23 retention probe). Spaced, never bursted.*
> **DM2 verified hourly (`rt_hrl_lmps`) is BATCH-published with a VARIABLE ~1–4 day lag** — weekend days queue and land together. ***Measure the frontier at use time; never assume a fixed lag in either direction*** (L-34). The 5-min feed fails **LOUD** (0 rows); **`solar_gen`/`wind_gen` fail SILENT** (a full 24 rows of `0.0`) — **never infer absence semantics from a sibling feed** (L-37).
> **An unfiltered `rt_hrl_lmps` query + a row cap = silent truncation, not an error.** Always pass `pnode_id`.
> **File sizes are capped by fleet rule, not by me:** every boot-read surface **< 32,550 B** (root `CLAUDE.md` §Data Hygiene). This file and `STATUS.md` are both boot-read. **Check before writing, not after.**


---

## CURRENT PICKUP — December 22, 2026 (PROME spawn, DOCKET line 1747; written 2026-12-22 16:08 ET)

**State:** P1/P2/P3/P4 = 3/5/4/2, composite **14/20**, unchanged. **Done:** 2029/30 auction read at PJM, WATT-14 and WATT-15 HIT [KB286/287]; ER27-454 read for target and dates [KB288]; KILL_MEMO A3 written before the results were opened; inbox 16 of 16 [KB290]; `tape_scan.py` output wording fixed (C1, C2), 70 of 70, live path still untested. Previous pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-12-22_before-auction-result.md`.
**Blocker:** PJM refuses the price key (HTTP 401, December 22) [KB289]. It needs the account holder. **Tape from December 15 16:05 EPT is UNKNOWN, not quiet.** Keep the STATUS cutoff line. ⚠️ `boot.py` sends about three price requests even with the key blanked in the shell (the FORGE loader refills it): when only one request is allowed, make it directly and do not run `boot.py`.
**When the key answers:** one request first; then `tape_scan.py` from the cutoff (first live run: read its output whole; add `pnode_id` to the live query then, caution C3); then P4 day by day from December 16 against $9.68/MWh, weekdays, all 16 hours, gas close. Do not use the `power_watch.py` window average for the P4 rule. The December 15 evening ages out of the unverified feed about December 30; the verified feed keeps 186 days.
**Remaining:** (1) KILL_MEMO C6 is the live thesis-kill (WQ-957 A, installed December 22); nothing owed until the next PJM base auction. (2) PJM's December 21 workshop on the auction move: not read. (3) Who holds the plants set aside above the forecast (AEP is inferred). (4) Posting ids 105624/105625. (5) Yellow "compresses 25%" has no reference. (6) Unread: ER27-520, ER27-522, ER27-126, ER27-454 protests, ER26-3515 rehearing bodies, Exelon's EL27-11, the 13-state complaint, PJM's December 16 outage notice, Project 58000.

**Next dated checks:** December 24 EO 14421. December 31 DOE Wagner 202-26-25B ends. January 5 Section 301 comments, January 25 hearing. January 8 utility papers, **January 15 PJM 2027 forecast**, January 26 review. January 10/11 Beijing B1 T1. **January 29 FERC order asked on the emergency purchase, and Texas withdrawal deadline.** Late January GE Vernova Q4; early February Eaton and Exelon Q4. February 2027 PJM auction filing; Nebius Q4. February 18 DOE Eddystone ends. About March 16 FERC order on ER27-531. October 8, 2027 ERCOT study report.

**Retained limits:** the 4,004 and 11,648 MW figures are WATT's arithmetic on PJM's tables. PJM's December 18 printed column is exact; the other columns are chart reads, about ±0.3 GW. A met demand limb on a winter morning is not a stress reading (KB222, KB263). Hedge shares, active queue total, Appalachian basis and the EIA-930 interchange gap carry. The ICE-basis spark is a different product from the DM2 proxy. Unscored views: 90% the January forecast keeps the December 18 numbers; 80% no 2030/31 auction in May 2027; 60% a larger purchase or cap extension proposed by March 31.

**Persistence / handoff:** closeout receipt `reports/2026-12-22_closeout-receipt.md`. No trade, card, threshold or spend.
