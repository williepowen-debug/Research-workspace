# WATT — SCRATCH (next-session pickup)

> **⚠️ STANDING OPERATIONAL CONSTRAINTS — re-homed here 2026-09-02 because they lived only in rotated session notes and a hot/cold split nearly retired them. These are constraints, not history.**
> **PJM DM2 rate limit:** non-member tier = **6 calls/min**. `power_watch.py` spends **1 per run** (boot spends 2 — LMP + on-peak window). **Never loop the instrument.** *2026-09-06 spend: 10 over ~30 min — 3 boot runs × 2, plus 4 deliberate pulls (9/3–9/5 tape, clean + stress spark windows, the 8/10–8/23 retention probe). Spaced, never bursted.*
> **DM2 verified hourly (`rt_hrl_lmps`) is BATCH-published with a VARIABLE ~1–4 day lag** — weekend days queue and land together. ***Measure the frontier at use time; never assume a fixed lag in either direction*** (L-34). The 5-min feed fails **LOUD** (0 rows); **`solar_gen`/`wind_gen` fail SILENT** (a full 24 rows of `0.0`) — **never infer absence semantics from a sibling feed** (L-37).
> **An unfiltered `rt_hrl_lmps` query + a row cap = silent truncation, not an error.** Always pass `pnode_id`.
> **File sizes are capped by fleet rule, not by me:** every boot-read surface **< 32,550 B** (root `CLAUDE.md` §Data Hygiene). This file and `STATUS.md` are both boot-read. **Check before writing, not after.**


---

## CURRENT PICKUP — November 29, 2026; PROME Sunday-night drain (Will 22:37 ET; one bounded session, started 23:02 ET)

**State:** P1/P2/P3/P4 = 3/5/4/2, composite **14/20**, unchanged. **Done tonight:** inbox 1 WALTER card (SIG-W-20261129-017) drained, ERCOT December 10 title logged [KB233]; boot 23:03 ET read without the key [KB234]: board zero postings (no Cold Weather Advisory or Alert), EIA-930 demand 94.7% of the Sunday-evening peak, no Monday–Friday PJM load forecast reachable (EIA-930 day-ahead stops 05Z November 30). Delivery `PROME/inbox/2026-11-29_from-WATT_sunday-night.md`. Earlier today: catch-up (WATT-09 HIT, KB228) and fix-now (KB230–232) sessions; their pickup verbatim at `archive/SCRATCH_ARCHIVE_2026-11-29_before-sunday-night.md`.
**Blocker:** PJM Data Miner 2 refuses the key, HTTP 401, since 14:12 ET November 16 (still at 23:03 ET November 29; the key IS in the laptop's FORGE `.env`, so PJM refuses it, it is not missing). WILL_QUEUE 695, Will's hands. Tape November 14 11:00 to now UNKNOWN, not quiet.
**Remaining:** unchanged from the fix-now pickup (archive above): once DM2 answers, run `boot.py`, grade any run on the verified feed, move the cutoff, read the November 17–19 and 24–25 cold mornings, try verified hourly January–February 2025; read ER27-531/ER27-522 filed text, the Transmission Owners' cost recovery filing, ER26-3515 rehearing requests, Eaton 10-Q backlog, LBNL large-load report, the 202-26-25B order PDF.

**Next dated checks:** Themes review December 1 (no key needed; may ride the December 2 session). WATT-13 first boot on/after December 2: its last input (the November 30 same-day outage row) is readable Monday, but the written rule grades on or after December 2 and needs the key; without it the row stays OPEN with resolver UNKNOWN. ERCOT Batch Zero December 10, OPSB December 10, PUCT December 17. BRA window December 9–15, results December 22 (WATT-14/15 by December 31). EL26-67 answers December 16. PJM LAS December 18. WATT-16 on/after December 18. EO 14421 December 24. WATT-17 December 31. DOE Wagner 202-26-25B ends December 31. Section 301 comments January 5, hearing January 25. B1 T1 January 10/11 Beijing. GE Vernova Q4 late January, Eaton Q4 early February. DOE Eddystone 202-26-52 ends February 18, 2027. FERC order on ER27-531 asked within 120 days (about March 16, 2027; VULCAN holds a row). Hoover review April 30, 2027. Winter gate HELD (AEOLUS).

**Retained limits:** Dominion and Exelon Q3 figures are secondary reads; the cost sizing is rules of thumb. Demand limb on a winter morning is not a stress reading (KB222). November 1 and November 14 overnight spikes, cause unknown. Hedge shares, active queue total, Appalachian basis, EIA-930 interchange gap carry. The ICE-basis spark is a different product from the DM2 window proxy; never one series.

**Persistence / handoff:** No pull, no push (PROME pushes once after the wave). Exact-path commits only. No trade, card, threshold, spend.
