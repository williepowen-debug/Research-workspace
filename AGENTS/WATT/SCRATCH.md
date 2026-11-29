# WATT — SCRATCH (next-session pickup)

> **⚠️ STANDING OPERATIONAL CONSTRAINTS — re-homed here 2026-09-02 because they lived only in rotated session notes and a hot/cold split nearly retired them. These are constraints, not history.**
> **PJM DM2 rate limit:** non-member tier = **6 calls/min**. `power_watch.py` spends **1 per run** (boot spends 2 — LMP + on-peak window). **Never loop the instrument.** *2026-09-06 spend: 10 over ~30 min — 3 boot runs × 2, plus 4 deliberate pulls (9/3–9/5 tape, clean + stress spark windows, the 8/10–8/23 retention probe). Spaced, never bursted.*
> **DM2 verified hourly (`rt_hrl_lmps`) is BATCH-published with a VARIABLE ~1–4 day lag** — weekend days queue and land together. ***Measure the frontier at use time; never assume a fixed lag in either direction*** (L-34). The 5-min feed fails **LOUD** (0 rows); **`solar_gen`/`wind_gen` fail SILENT** (a full 24 rows of `0.0`) — **never infer absence semantics from a sibling feed** (L-37).
> **An unfiltered `rt_hrl_lmps` query + a row cap = silent truncation, not an error.** Always pass `pnode_id`.
> **File sizes are capped by fleet rule, not by me:** every boot-read surface **< 32,550 B** (root `CLAUDE.md` §Data Hygiene). This file and `STATUS.md` are both boot-read. **Check before writing, not after.**


---

## CURRENT PICKUP — November 29, 2026; PROME catch-up wave 01:07 ET (prome-e3; session watt-2026-11-29-892a1de5)

**State:** P1/P2/P3/P4 = 3/5/4/2, composite **14/20**, unchanged. **Done:** WATT-09 graded **HIT** [KB228] (PJM's November 16 filings ER27-522 and ER27-531 are concrete tariff revisions; its November 18 notice says they answer PP 35, 41–101 = all four directed areas; filed text unread). Inbox drained 2 top-level + 7 WALTER [KB229], board_log rows, COR-20261127-01 APPLIED and -03 NO-OP. WQ-735: `power_watch.py` now sends `research-bot/1.0` to emergencyprocedures.pjm.com and the EIA wholesale xlsx; both answered and parsed 01:18 ET. Packets: VULCAN, HENRY, CARL (WATT-09 outcome, per the row), TERRY (tradeability: no investment implication now); PROME delivery `PROME/inbox/2026-11-29_from-WATT_catch-up.md`.
**Blocker:** PJM Data Miner 2 refuses the key, HTTP 401, since 14:12 ET November 16 (still at boot 01:14 ET November 29; not retried). WILL_QUEUE 695, Will's hands. Tape November 14 11:00 to now UNKNOWN. WATT-13 (December 2) cannot be graded without it. FERC eLibrary file download also refused (HTTP 401) November 29; its search API works; pjm.com copies work.
**Remaining:** once DM2 answers: run `boot.py`, grade any run on the verified feed, move the cutoff, read the November 17–19 and 24–25 cold mornings, try verified hourly January–February 2025. Read the ER27-531 and ER27-522 filed text and the Transmission Owners' cost recovery filing (ER27-520 per a secondary), the ER26-3515 rehearing requests, DOE Wagner and 202-26-40 renewals, Eaton 10-Q segment backlog, LBNL large-load forecasting report (November 11, unread). PECO December 1 rate: confirm at the PA PUC if CARL asks.

**Next dated checks:** Themes review December 1. WATT-13 first boot on/after December 2 (key-dependent; OPEN with resolver UNKNOWN if the key is still refused). ERCOT Batch Zero December 10, OPSB December 10, PUCT December 17. BRA window December 9–15, results December 22 (WATT-14/15 by December 31). EL26-67 answers December 16. PJM LAS December 18. WATT-16 on/after December 18. EO 14421 December 24. WATT-17 December 31. Section 301 comments January 5, hearing January 25. B1 T1 January 10/11 Beijing. GE Vernova Q4 late January, Eaton Q4 early February. Hoover review April 30, 2027. Winter gate HELD (AEOLUS).

**Retained limits:** Dominion and Exelon Q3 figures are secondary reads; the cost sizing is rules of thumb. Demand limb on a winter morning is not a stress reading (KB222). November 1 and November 14 overnight spikes, cause unknown. Hedge shares, active queue total, Appalachian basis, EIA-930 interchange gap carry. Ledger staleness flags FLOW/VX/TRADE behind STATUS: content unchanged (no score, mechanism or trigger moved).

**Persistence / handoff:** Prior pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-11-29_before-catch-up.md`. No pull, no push (PROME pushes once after the wave). Exact-path commits only. No trade, card, threshold, spend.
