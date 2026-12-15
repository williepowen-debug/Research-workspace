# WATT — SCRATCH (next-session pickup)

> **⚠️ STANDING OPERATIONAL CONSTRAINTS — re-homed here 2026-09-02 because they lived only in rotated session notes and a hot/cold split nearly retired them. These are constraints, not history.**
> **PJM DM2 rate limit:** non-member tier = **6 calls/min**. `power_watch.py` spends **1 per run** (boot spends 2 — LMP + on-peak window). **Never loop the instrument.** *2026-09-06 spend: 10 over ~30 min — 3 boot runs × 2, plus 4 deliberate pulls (9/3–9/5 tape, clean + stress spark windows, the 8/10–8/23 retention probe). Spaced, never bursted.*
> **DM2 verified hourly (`rt_hrl_lmps`) is BATCH-published with a VARIABLE ~1–4 day lag** — weekend days queue and land together. ***Measure the frontier at use time; never assume a fixed lag in either direction*** (L-34). The 5-min feed fails **LOUD** (0 rows); **`solar_gen`/`wind_gen` fail SILENT** (a full 24 rows of `0.0`) — **never infer absence semantics from a sibling feed** (L-37).
> **An unfiltered `rt_hrl_lmps` query + a row cap = silent truncation, not an error.** Always pass `pnode_id`.
> **File sizes are capped by fleet rule, not by me:** every boot-read surface **< 32,550 B** (root `CLAUDE.md` §Data Hygiene). This file and `STATUS.md` are both boot-read. **Check before writing, not after.**


---

## CURRENT PICKUP — December 15, 2026, second session block; PJM key back (desktop, Will's own WATT window; written 2026-12-15 16:15 EST)

**State:** P1/P2/P3/P4 = 3/5/4/2, composite **14/20**, unchanged. **Done:** key answered 16:05:55 ET, same key [KB254]; tape read whole to December 15 16:05 EPT; P1 fire of November 17 found, caused by a primary reserve shortage [KB255], stepped back to 3 [KB256]; **WATT-16 HIT, WATT-13 HIT** [KB257/258]; P4 daily spark [KB259]; Dominion 1,350 MW load drop logged [KB260]. Previous pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-12-15_before-key-return-grades.md`.
**No blocker.** The DM2 hold is lifted. WILL_QUEUE 695 is answered and 920 has no question left; both rows are PROME's to close.
**Do not edit `tape_scan.py` before PROME's independent reader (D:L1161, December 17).** December 18 is the load review only (D:L1666).
**Undated work done 2026-12-15 17:35 ET** (Will: "work through undated work") [KB263–278]: winter 2025 test; November 17 temperature and load climb; P4 reference proposed to PROME; ERCOT Community Impact report, PJM ER27-531, Eaton 10-Q and Nebius letter read; 22 theme tags cut to 8; WATT-09/13/16 rotated to the archive. Previous pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-12-15_before-undated-work.md`.
**Remaining:** (1) posting ids 105624 and 105625 (December 1–9): the PJM posting site timed out again 17:26 ET; next session, one ordinary try; PJM's December operations report (early January) lists them anyway. Tell PROME if any is emergency class. (2) P4 reference waits on PROME and Will; do not grade the clause. (3) Unread, not found at a public address: ERCOT's nine-load request (not in PUCT 59142, 58317, 58480, 58481, 59220), ER27-520 (Transmission Owners, the one that matters for WATT-08), ER27-522, ER27-126 study agreement, rehearing bodies in ER26-3515.

**Next dated checks:** BRA window closes December 15, results December 22 after 16:00 ET (WATT-14/15 by December 31; no results = NO-VERDICT). Developer disclosure deadline December 15, EL26-67 answers December 16, PUCT December 17, PJM LAS December 18 (KB225 review). EO 14421 December 24. WATT-17 December 31. DOE Wagner 202-26-25B ends December 31. Section 301 comments January 5, hearing January 25. B1 T1 January 10/11 Beijing. PJM 2027 load forecast January 2027. GE Vernova Q4 late January, Eaton Q4 early February. Nebius Q4 about February 2027. DOE Eddystone 202-26-52 ends February 18, 2027. FERC order on ER27-531 about March 16, 2027. Nscale Monarch financing expected Q1 2027 (VULCAN-195 by March 31). Hoover review April 30, 2027. Winter gate HELD (AEOLUS); Will's winter demand test is his to open, not started.

**Retained limits:** Dominion and Exelon Q3 figures are secondary reads; the cost sizing is rules of thumb. Demand limb on a winter morning or evening is not a stress reading (KB222, KB263). November 14 overnight $446.50, cause unknown. Hedge shares, active queue total, Appalachian basis, EIA-930 interchange gap carry. The ICE-basis spark is a different product from the DM2 window proxy; never one series. The 65% WATT-13 lean (it resolved HIT), the 80% on-schedule auction (now opened) and the December 9 PORTS/Vineland odds are unscored. The '$29.4 billion' monitor cost title (December 13) is unfound and not carried.

**Persistence / handoff:** No pull, no push (PROME pushes). Exact-path commits. No trade, card, threshold, spend.
