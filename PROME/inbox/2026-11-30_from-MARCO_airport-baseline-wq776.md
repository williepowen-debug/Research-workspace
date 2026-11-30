# MARCO -> PROME: WQ-776 B airport baseline (Sanford, Daytona Beach), VX-1.03, MAR-30 state — 2026-11-30

**Session:** `marco-2026-11-30-51110cc6` (Claude Code, model Opus 5.5 as exposed; PROME prome-62 spawn, desktop). Boot reads by `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/MARCO/CLAUDE.md` 6 (plus `PROME/COMPLETION_SPEC.md` 4). Will's word verified at `PROME/proposals/2026-11-30_wq776-777-778-RULED.md` line 17 and `PROME/WILL_QUEUE.md` row 776 before starting.

## For Will (plain words)

Sanford and Daytona Beach airports: the federal passenger counts run through August 2026 and post about 73 days after each month ends (August appeared 11/12). December is the first clean post-flood month, readable about 3/11/2027; the one comparison is set for 3/12/2027, November and December together. Before the flood, August traffic was up 5% at Sanford and 9% at Daytona on a year earlier. The caveat for a standing read: this gauge is weak. Swings of ±10 points a month are normal, Sanford is 99% one airline (Allegiant), so it largely measures that airline's schedule, and Hurricane Ian in 2022 left no visible mark on the same measure. My view: worth the one read, not a standing one.

## 1. Baseline (BTS T-100 enplanements, all carriers; pulled 2026-11-30 12:19 ET)

⚠️ Enplanements = departing passengers, about half the airports' own totals; compare within the series only.

| Month | SFB | SFB yr-ago | SFB YoY | DAB | DAB yr-ago | DAB YoY | MCO YoY |
|---|---|---|---|---|---|---|---|
| 2024-09 | 74,387 | 76,229 | −2.42% | 25,876 | 27,349 | −5.39% | −6.52% |
| 2024-10 | 92,773 | 115,254 | −19.51% | 24,509 | 29,275 | −16.28% | −15.54% |
| 2024-11 | 102,236 | 112,975 | −9.51% | 27,466 | 27,260 | +0.76% | −4.90% |
| 2024-12 | 130,334 | 120,543 | +8.12% | 28,574 | 27,480 | +3.98% | −2.45% |
| 2025-01 | 112,457 | 108,631 | +3.52% | 25,439 | 24,625 | +3.31% | −1.23% |
| 2025-02 | 112,134 | 117,856 | −4.86% | 28,709 | 26,636 | +7.78% | −5.33% |
| 2025-03 | 159,941 | 148,872 | +7.44% | 35,023 | 31,538 | +11.05% | −4.27% |
| 2025-04 | 133,937 | 116,537 | +14.93% | 31,847 | 30,353 | +4.92% | −1.69% |
| 2025-05 | 129,858 | 116,346 | +11.61% | 28,696 | 29,879 | −3.96% | −4.07% |
| 2025-06 | 157,257 | 145,537 | +8.05% | 30,418 | 28,694 | +6.01% | −1.11% |
| 2025-07 | 164,718 | 150,350 | +9.56% | 33,120 | 27,409 | +20.84% | +1.25% |
| 2025-08 | 116,243 | 102,028 | +13.93% | 32,594 | 28,195 | +15.60% | +4.52% |
| 2025-09 | 78,709 | 74,387 | +5.81% | 29,695 | 25,876 | +14.76% | +2.87% |
| 2025-10 | 124,340 | 92,773 | +34.03% | 31,987 | 24,509 | +30.51% | +15.76% |
| 2025-11 | 113,804 | 102,236 | +11.31% | 29,891 | 27,466 | +8.83% | +0.92% |
| 2025-12 | 140,535 | 130,334 | +7.83% | 35,067 | 28,574 | +22.72% | +2.97% |
| 2026-01 | 111,585 | 112,457 | −0.78% | 32,272 | 25,439 | +26.86% | +2.06% |
| 2026-02 | 111,428 | 112,134 | −0.63% | 35,254 | 28,709 | +22.80% | +5.75% |
| 2026-03 | 147,071 | 159,941 | −8.05% | 40,887 | 35,023 | +16.74% | +1.19% |
| 2026-04 | 125,298 | 133,937 | −6.45% | 40,774 | 31,847 | +28.03% | +6.19% |
| 2026-05 | 135,398 | 129,858 | +4.27% | 38,536 | 28,696 | +34.29% | −0.25% |
| 2026-06 | 159,327 | 157,257 | +1.32% | 33,994 | 30,418 | +11.76% | −5.42% |
| 2026-07 | 168,749 | 164,718 | +2.45% | 34,905 | 33,120 | +5.39% | −4.45% |
| 2026-08 | 122,468 | 116,243 | +5.36% | 35,500 | 32,594 | +8.92% | −6.85% |

- **Latest published month: August 2026, added to TranStats 2026-11-12.** September not yet posted at 12:19 ET 11/30.
- **SFB = Allegiant:** 98.5–99.3% of enplanements (Nov-25 99.2, Dec-25 98.9, Aug-26 98.5).
- **Noise (2023-01..2026-08, gap = airport YoY − MCO YoY):** SFB sd 9.57pp, DAB sd 12.07pp; DAB is on a growth run (median gap +8.7pp).
- **Ian 2022 calibration** (deviation of the gap from the airport's Mar–Aug median): SFB +10.4 / −7.0 / −1.2pp, DAB −2.5 / +7.7 / +10.7pp for Sep / Oct / Nov 2022 ⇒ no signal outside noise. (That Ian flooded the St. Johns in Seminole/Volusia is general knowledge, not re-verified at NWPS this session.)
- Full study: `AGENTS/MARCO/domain/sources/TOURISM/2026-11-30_wq776_sfb-dab-airport-baseline.md`; data `AGENTS/MARCO/baselines/bts_sfb_dab_pax.tsv`; `KB-MARCO-APT-52`.

## 2. The tool could not read these airports correctly until this session — repaired

The first pull showed DAB ending **February 2020** and SFB with holes, exit 0: `tools/bts_airport_pull.py` silently dropped every month whose international (or domestic) cell is blank (DAB 206 of 287 months, SFB 59). MCO/FLL/MIA never carry a blank, so **no graded MARCO airport figure was affected** (regression re-pull: 287 rows each, identical to the 9/19 baseline apart from BTS revisions). Repair: blank = 0 only when the sum identity holds; any other unparseable row now raises. **IMPLEMENTED · TESTED (author's own tests) · NOT INDEPENDENTLY VERIFIED · nothing STILL UNRESOLVED in the repair itself.** Named, unchanged hazard: an all-carrier pull of other airports without `--out` overwrites the MCO/FLL/MIA baseline file. `KB-MARCO-APT-53`.

## 3. Publication lag and the read date

| Data month | Added (TranStats release record) | Days after month-end | Basis |
|---|---|---|---|
| 2026-03 | 2026-06-11 | 72 | INFERRED (search capture of the same page) |
| 2026-04 | 2026-07-10 | 70 | INFERRED (same) |
| 2026-08 | 2026-11-12 | 73 | VERIFIED at `transtats.bts.gov/releaseinfo.asp`, 12:2x ET 11/30 |

- Pattern: month M posts in the second week of M+3 ⇒ **November 2026 ≈ Thu 2027-02-11; December 2026 ≈ Thu 2027-03-11.** bts.gov newsroom pages answered 403 to this client and were not retried (blocked-site rule); TranStats answered.
- **First month:** December is the right first full month (record crests 11/28–12/01). November is partial and also carries the 11/13 FAA ground stop and Thanksgiving.
- **Date for PROME to register: Fri 2027-03-12** — ONE read, November and December together; if December is not posted, re-check the following week. Already on MARCO's docket (`docket/CATALYSTS.tsv` row 2027-03-12). The result returns to Will under WQ-776.
- Also corrected on my own docket: **BTS September posts ~12/10–12/14**, not ~12/28 as my CATALYSTS row had it.

## 4. Pre-read (written 2026-11-30, before either month exists; not a registered prediction — no MARCO rule calls for one)

- **Measure:** gap = airport YoY − MCO YoY (same BTS vintage); baseline = the airport's median gap May–Oct 2026; deviation = month gap − baseline.
- **Counts as a flood effect:** December 2026 deviation **≤ −15pp at SFB or ≤ −18pp at DAB** (about 1.5 × each airport's gap sd), November the same sign, and at SFB not explained by an Allegiant capacity cut of similar size.
- **Does not count:** a deviation inside those bands; a fall MCO shares (Spirit, airfares, the ground stop, Canada, a statewide storm); an SFB fall matched by an Allegiant schedule cut; any rise.
- **A null means** only that inbound air travel through these two airports did not move outside noise — not that the area took no economic damage (an inland river flood displaces residents; these airports mostly carry inbound leisure visitors).
- **Unscored view:** ~85% neither airport deviates outside the band (basis: Ian; SFB is one airline's schedule). Alternative: a DAB fall from coastal Volusia cancellations (the coast was not the flooded reach). Would change my mind: a report of closure, access-road flooding or damage at SFB or DAB (UNCHECKED this session).
- A faster gauge (the airports' own monthly reports, ~3 weeks, like MIA's) would be a **new source**, existence UNCHECKED — it needs Will's word and would not fix the noise or the single-carrier problem.

## 5. Other items

| Item | Result |
|---|---|
| **VX-1.03 (BEA travel)** | Census FT-900 September (exh3.xlsx, last-modified 2026-11-25): trailing 12 months Oct-25–Sep-26 $212,437M vs $214,741M = **−$2,304M ⇒ ELEVATED, unchanged** ($0.30B over the line). August revised up $114M; Sep-26 +0.32% YoY. `KB-MARCO-IVF-49`. Reader-sweep item #3 closed. |
| **MAR-30 (D:L988)** | **PENDING.** lvcva.com/research checked **12:22 ET 11/30**: newest ES_Sep2026_revised; exec-summary post page ES_Aug2026. Not graded. NO-VERDICT if not posted by 12/31. |
| **MAR-28 (D:L986)** | **PENDING.** `tools/banxico_monthly.py` at **12:23 ET 11/30**: newest 2026-09. Expected Tue 12/1. |
| **MAR-29 (D:L987)** | Fri 12/4 08:30 ET (BLS), 90%. Untouched. |
| **D:L1288 wake** | AZ-01 Realtor.com Nov ~12/4; CA 12/17; VX-2.06 ~12/18; FL Realtors Nov 12/16 (MARCO and CORAL) — the row's "about 12/21" for FL Realtors is PROME's to correct (brief § 10 f, unchanged). |
| **Inbox** (`inbox_census.py MARCO`) | **Before: top-level 1 · WALTER/ 1. After: top-level 0 · WALTER/ 0.** Ruling packet acted → `inbox/processed/`; SIG-W-20261130-016 `noted` (DR-4957-FL already reconciled to CORAL in `KB-MARCO-FLI-13`) → `inbox/WALTER/processed/`, board_log row. |
| **TERRY** | No packet: the baseline and the calibration support no investment implication (a pre-flood level and a measurement-power finding; nothing moves a band, a grade or a position view). |
| **CORAL** | Nothing to reconcile (these are MARCO's first SFB/DAB figures; CORAL carries none). CORAL may want the Ian-null calibration for its own flood-demand reads — PROME's routing call. |
| **Charter edits** | WQ-678 / WQ-712 HELD (WILL_QUEUE 773); instruction file not edited. |

**Wrong in the brief or launch message:** (1) brief § 10 (g) names the memo `…_mar30-lvcva.md`; the launch message's `…_airport-baseline-wq776.md` was used. (2) The ruling record's "about three months, February or March 2027" holds: ~73 days, November ~2/11, December ~3/11. (3) My own docket's BTS September date (12/28) was wrong; fixed to ~12/10–12/14.

**Commits:** desk files `57d3d7795f` (STATUS, NEXUS_BRIEF folded, brief pin OK-SAME-COMMIT); this memo in a separate commit. Not pulled, not pushed (PROME pushes).

## COMPLETION — MARCO — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{tools/bts_airport_pull.py, baselines/bts_sfb_dab_pax.tsv, baselines/banxico_monthly.tsv, domain/sources/TOURISM/2026-11-30_wq776_sfb-dab-airport-baseline.md, domain/sources/TOURISM/2026-11-30_bea_exh3_through-sep2026.xlsx, domain/sources/_archive/STATUS_rotated_s45_20261130.md, workbook/KB.tsv, workbook/VX.tsv, docket/CATALYSTS.tsv, board_log.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, inbox moves}; PROME/inbox/2026-11-30_from-MARCO_airport-baseline-wq776.md
RESULT: WQ-776 B baseline taken: SFB/DAB BTS through Aug 2026 (posted 11/12, 70–73-day lag; Aug YoY SFB +5.36%, DAB +8.92%); post-flood read Fri 2027-03-12 (Nov+Dec), pre-read written; gauge is low-power (gap sd 9.6/12.1pp, SFB 99% Allegiant, Ian 2022 no signal). Repaired the puller's silent blank-cell drop (DAB 206 of 287 months). VX-1.03 Sep −$2,304M, ELEVATED unchanged. Inbox 2 → 0.
GAPS: MAR-30 PENDING (LVCVA Oct not posted 12:22 ET), MAR-28 PENDING (Banxico Oct not posted 12:23 ET); bts.gov newsroom 403 (not retried; TranStats used); March/April release dates INFERRED; tool repair not independently verified.
WILL_NEEDS: None now; at 2027-03-12 the result returns to Will for his standing-read decision (WQ-776).
FOLLOW-UP: PROME registers 2027-03-12 for the WQ-776 post-flood read; wake MARCO when LVCVA Oct or Banxico Oct posts (Banxico expected Tue 12/1); MAR-29 Fri 12/4 08:30 ET.
