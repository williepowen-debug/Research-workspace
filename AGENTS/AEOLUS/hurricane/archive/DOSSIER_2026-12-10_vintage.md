# HURRICANE DOSSIER, 2026-12-10 vintage (with 12/15 edits), whole file moved verbatim 2026-12-24 10:42 ET by the hurricane worker

crc32 of the body (line 6 to end): 1778983353

---
# AEOLUS · HURRICANE — live dossier

**As-of: 2026-12-10 for §00000000 (season-close refresh, worker run 12/10 ~16:55 ET); 2026-11-05 for the 11/05 direct pass; 2026-10-29 for §0000000; 2026-10-21 for §000000; 2026-10-10 for §00000; 2026-10-09 for §0000; 2026-10-08 for §000; 2026-09-28 for §00; §0-§6 (9/18 vintage) ROTATED to archive 10/10.** **C1 score: 2 as set by AEOLUS 2026-10-08 (VX-AEO-39), HELD at the 10/9 landfall grade (VX-AEO-41); season-close kill/exit grading was AEOLUS's on 12/02 (KB-AEO-355). A worker does not score; nothing below re-grades it.**

> **Last real data refresh: 2026-12-10**  ·  **Dossier written: 2026-12-10**
> *Two-clock header (PAT-044) — `scripts/ledger_staleness.py` reads the first line. **The data date, not the edit date**: a hygiene edit must NOT bump it.*
> **Observations → `hurricane/workbook/SERIES.tsv`** · findings → central `workbook/KB.tsv` · synthesis → `STATUS.md`. **Flow is one-way.**
> **Feeds:** C1

**THE 2026 SEASON IS CLOSED (11/30) and the off-season has begun.** There is nothing to track in the basin until routine TWOs resume **2027-05-15**. The live items now are outlooks (CSU's special 2027 note, 12/10), NHC's TCR paperwork, and the loss leg.

---

## 00000000. 2026-12-10 — SEASON-CLOSE REFRESH (worker run) — state only, no grades

**Basin: nothing active, nothing forming.** CurrentStorms.json (12/10, HTTP 200) returned an empty `activeStorms`. The last scheduled TWO (7 PM EST 11/30, Adams): *"Tropical cyclone formation is not expected during the next 7 days. This is the last regularly scheduled Tropical Weather Outlook of the 2026 Atlantic Hurricane Season. Routine issuance … will resume on May 15, 2027."* The TWOAT archive index (HTTP 200) lists the 11/30 2309Z issuance last; no special TWO since. b-deck index: bal01-bal10 only, none changed after 10/22. **No Gulf/FL system after Isaias; no storm of any kind after Josephine (10/22).**

**ACE (computed 12/10 from the b-decks): 19.5325, reproducing AEOLUS's 12/02 re-read exactly.** Per storm: Arthur 0.4050 · Bertha 2.2425 · Cristobal 0.4425 · Dolly 0.4900 · Edouard 0.8150 · Fay 3.8200 · Gonzalo 1.2900 · Hanna 1.2900 · Isaias 7.2250 · Josephine 1.5125. = **15.93% of the 1991-2020 full-season normal 122.5842** (the season is closed, so the full-season normal is the right denominator and no to-date normal applies). Counts **10 NS / 1 H / 1 MH.** Hanna now reads 1.2900 final (the 9/28 dossier showed 0.3200 provisional while it was live). Other published tallies differ by rounding and basis and are NOT reconciled here: CSU 11/19 **ACE 20**; NHC summary table 12/10 **20.4** (sum of one-decimal operational per-storm values).

| Outlook / publisher | State read 12/10 |
|---|---|
| **CSU final verification** (11/19, `2026-11.pdf`) | ACE 20 = **16%** of 123; **2nd-lowest since 1966** (1983 = 17); **fewest hurricanes since 1925**; 10% of named storms became hurricanes (record low where ≥1 did); MDR ACE 1.7 (lowest since 1986). CSU on itself: April (ACE 90) and June (70) forecasts *"markedly over-forecast"*; July/Aug (50) right direction, still too high. Two-week: **all six called below-normal; 4 of 6 verified below**, 9/30-10/13 verified normal (Isaias), the last window barely normal (Josephine). Isaias ≈ 35% of basin ACE and spent its whole over-ocean life west of 60W. |
| **CSU special 2027 discussion** (12/10, `2026-12.pdf`, **qualitative, no numbers**) | *"we anticipate a high likelihood of an above-normal season next year."* Basis: the very strong El Niño expected to fade by Aug-Oct 2027 (neutral or La Niña, which one is unclear); **MDR record warm for early December**; *"we do not anticipate that the quiet season of 2026 is the beginning of a longer-term trend."* **First quantitative forecast: Thursday 2027-04-08.** CSU stopped December discussions in 2021 and calls this one special. Caveat that travels with it: it is ~8 months ahead of the peak, and CSU itself says SST anomalies change a lot over winter and spring. |
| **NOAA CPC** (`hurricane.shtml`) | Still the 8/6 update (75% below-normal; 7-13 / 2-6 / 0-2) and still says "2 named storms recorded thus far". No post-season text on that page. |
| **TSR** | **UNREAD**: `tropicalstormrisk.com/docs/` answered HTTP 403 (287 B) to the default client name on an off-list probe. Not retried (WQ-847 B allows ONE logged browser-style try; AEOLUS to decide). |

**NHC TCR paperwork (12/10 table, HTTP 200):** reports FINAL for Arthur, Bertha, Cristobal, Dolly, Josephine; **NOT yet posted for Edouard, Fay, Gonzalo, Hanna, Isaias.** NHC's own total of U.S. damage ($1,100M) is only Arthur $700M + Bertha $400M from the finished reports; it is not a season loss figure. **The Isaias TCR is the open item**: it may revise peak intensity or ACE (history, never a re-grade of the landfall letter, which held on operational intensity, 90 kt).

**Loss leg (PERIL ≠ LOSS), RELAYED from AEOLUS KB, nothing new pulled:** Isaias industry **$1-4.5bn** (KB-AEO-276, secondaries). Q3/9M tallies: Gallagher Re **~$92bn ≈ 71.9% of the $128bn 10-yr average** (secondary; primary page empty), Aon **$91bn** (no 10-yr share given), **Swiss Re 2026 preliminary not yet out** (last year's came mid-December), Swiss Re H1 $42bn (primary) (KB-AEO-385). **Cat-bond spread: artemis.bm is STOPPED (12/10, WQ-847 B, KB-AEO-374); last read 4.57% [2026-09-25], lowest since 2020; not ROL.** Net: peril was among the quietest on record while the loss tallies sit below average; the two legs agree this season, unlike the 8/13 divergence. One Gulf landfall, $1-4.5bn, did not move them.

**Forward items (state, not grades):** CSU/others' 2027 signals point the opposite way from 2026 (warm MDR, ENSO fade), with the El Niño shear that suppressed 2026 expected gone by peak. Dated clocks: CSU first numeric forecast **2027-04-08** · TWOs resume **2027-05-15** · NOAA's May outlook · Jan-1 renewals (Guy Carpenter ROL, AEO-03's resolving instrument, unaffected by the artemis stop).

### Threshold state (reported, not graded)
| Metric | Value | Margin |
|---|---|---|
| ACE vs Yellow ≥134.8 / Orange ≥159.4 / Red ≥183.9 | 19.5325 final | −115.27 / −139.87 / −164.37 (season closed; cannot be reached) |
| AEO-01 line ACE <110.3257 | 19.5325 | 90.79 below the line |
| Hurricanes vs AEO-01 leg 2 (≤7) | 1 | margin 6 |
| Major US landfall (C1 upgrade, ≥96 kt) | Isaias 90 kt | 6 kt short; season closed |

## OWED WORKER PROPOSALS — status 12/10 (listed, none implemented; `STATUS.md` row 13, due before 2027-05-15)
- **P2 (10/29 RUN_REPORT):** "ACE 19.5325 = 17.06% of the 10/29 to-date normal 114.4631, 3rd-lowest of 60; AEO-01 would need +90.79 units". **OVERTAKEN by the season close**: final ACE 19.5325 = 15.93% of the full-season normal, re-confirmed by this run's b-deck compute; AEOLUS graded AEO-01 on 12/02 (KB-AEO-355). Nothing left to adopt except the recorded final ratio (done in SERIES 12/10). Disposition is AEOLUS's.
- **IEM AFOS (9/28 and 10/21 dark-window scans):** third-party TWOAT archive (Iowa Environmental Mesonet), used twice, never made a `SOURCES.md` command. **STILL OPEN, and now less needed**: the issuer's own archive (P6) works and covers it.
- **All three closed 2026-12-15 (KB-AEO-416): P6 adopted, IEM AFOS kept as fallback, P2 overtaken.**
- **P6 (10/29 RUN_REPORT): NHC's own TWOAT archive** `https://www.nhc.noaa.gov/archive/text/TWOAT/2026/` (index) / `TWOAT.<YYYYMMDDHHMM>.txt`. **RE-VERIFIED this run: index HTTP 200, 183,811 B, 1,642 matched issuance links through 202611302309.** Still **not adopted** into `SOURCES.md`. It also lists the final issuance, which makes it the better record for next season's dark-window scans. AEOLUS's call; `SOURCES.md` not edited by this worker.
- **Also still open from this folder:** the new off-list sources used this run (CSU `2026-11.pdf`/`2026-12.pdf` post-season PDFs, NHC TCR index `data/tcr/index.php?season=2026&basin=atl`) are not `SOURCES.md` commands; the cat-bond line in `SOURCES.md` is already marked STOPPED.

---

## 11/05 AEOLUS DIRECT PASS (no worker) — superseded by §00000000 where it conflicts
NHC TWO 7 AM EST 11/05: non-tropical low south of Bermuda, 30% 48h / 50% 7d, moving east; no active storms; newest b-deck bal10 (10/22). ACE stays 19.5325 [10/29 00Z basis]; to-date normal not recomputed. C1 re-arm not met.

*Prior header (2026-11-05 vintage), kept for provenance:* As-of 2026-10-29 for §0000000 … §0–§6 rotated 10/10; two-clock header read "Last real data refresh: 2026-11-05 · Dossier written: 2026-11-05".

---

## 0000000 → 00 (2026-09-28 → 2026-10-29 dated sections) — ROTATED 2026-12-10
Verbatim → `../archive/HURRICANE_DOSSIER_ARCHIVE_2026-12-10_sections-0929-to-1029.md` (crc in its banner): §0000000 10/29 catch-up · §000000 10/21 catch-up · §00000 10/10 day after landfall · §0000 10/09 Isaias landfall · §000 10/08 Isaias dispatch · §00 9/28 update · the 8/27-gap note. Read only for history; §00000000 (12/10) is current.

---

## §0–§6 (2026-09-18 worker vintage) — ROTATED 2026-10-10
Verbatim → `../archive/HURRICANE_DOSSIER_ARCHIVE_2026-10-10_sec0-6.md` (crc in its banner): §0 blank-basin headline · §1 basin state 9/18 · §1b ACE recompute + method validation · §2 season outlooks · §3 peril vs loss · §4 ENSO mechanism · §5 peak-season tell · §6 predictions. Every figure there is 9/18-or-older and superseded by §00–§0000 above.

## OPEN QUESTIONS / GAPS

1. ✅ **ACE instrument — CLOSED 8/13, RE-VALIDATED 8/21, 8/27 and 9/18.** Runs clean end-to-end; all five storm legs reproduce. **New sub-hazard surfaced this run:** an ACE leg logged for an **ongoing** storm is provisional and nothing marks it so (Dolly 0.3675 → 0.4900). **Propose: any ACE row for a live storm carries `ONGOING - provisional` in `notes`.** AEOLUS's call.
2. 🔴 **NEW — adopt or reject the cat-bond risk-spread instrument (§3).** A verified, machine-readable, monthly-refreshed weekly series back to 2010 that gives C1 a **between-renewals price surface**, which this folder has never had. **Needs: an instrument name, a band, an un-base-rated flag, and an explicit "not ROL" caveat.** Worker cannot create it.
3. 🔴 **NEW — `SOURCES.md` has no loss-leg COMMANDS, only publisher names.** Every loss-leg figure this run came through search or a third-party report page, and the **Swiss Re primary 403'd**. The peril leg has copy-paste commands and the loss leg does not — **the asymmetry is why the loss leg keeps going stale between vintages.** Propose adding the Artemis command above plus a verified Gallagher Re report URL.
4. 🔴 **NEW — `AGENT.md`'s "WHAT TO REPORT" table is 8/13-vintage** and still shows "CSU 9/4/1 HELD 8/5 · ACE 3.09 · AL92 deep-Atlantic" as the reference state. It is a **spawn brief a worker reads before the dossier** — the same class of staleness as open question #1's 8/13-8/21 episode, where the brief instructed against the instrument it was spawning for. Not edited by me (worker limits). AEOLUS's call.
5. ✅ **CSU two-week cadence — held.** Both 9/02 and 9/16 issues found on schedule and read. **The 8/28-9/17 dark window cost nothing on this instrument** because both PDFs remain live at their permanent URLs. Next: **9/30**, then **10/14**.
6. **Denominator reconciliation (NOAA median vs AEOLUS mean)** — still open, unchanged, now with a sharper consequence: NOAA's page *also* carries stale "thus far" observation figures (§2).
7. 🔴 **STORMS.tsv 2026-09-01 row needs a unit correction or caveat.** Its secondary gives *"8 AM CDT advisory 29.3N 93.0W 40 mph"*; the b-deck at that exact position and hour reads **40 KNOTS (~46 mph)**. Position matches to the tenth of a degree, the unit does not. **Not edited by me — a worker does not rewrite an adjudicated row.**
8. **AL99 resolution (next few days).** Does it become TD Six / TS Fiona SW of the Azores and then die in the unfavorable conditions NHC already forecasts for early next week? Either way it is not a Gulf/FL system. Check `bal062026` and the TWO at next spawn.
