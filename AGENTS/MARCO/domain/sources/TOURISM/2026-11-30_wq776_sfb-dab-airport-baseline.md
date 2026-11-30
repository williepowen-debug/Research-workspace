# WQ-776 B — Sanford (SFB) and Daytona Beach (DAB) passenger baseline, pre-flood (ONE read)

**Written:** 2026-11-30 12:1x–12:3x ET, MARCO session 45 (`marco-2026-11-30-51110cc6`). **Authority:** Will 2026-11-30 12:14 ET, WILL_QUEUE 776 RULED B (verbatim *"ok the three approved with your recs.  Lets start what we can"*; record `PROME/proposals/2026-11-30_wq776-777-778-RULED.md`). ONE read; no standing read, threshold, score rule or instrument.
**Source:** BTS T-100 via `tools/bts_airport_pull.py SFB DAB --out …` (TranStats Data_Elements, all carriers), pulled 2026-11-30 12:19 ET; saved `baselines/bts_sfb_dab_pax.tsv`. Control: MCO from the same pull vintage (scratch, not written to the MCO/FLL/MIA baseline). ⚠️ **ENPLANEMENTS (departing passengers), about half the airports' own enplaned+deplaned totals; compare within the series only.**

## 1. Tool defect found and repaired before the read

The first pull returned DAB ending **February 2020** (81 of 287 months) and SFB with holes, exit 0. Cause: BTS prints a **blank** international (or domestic) cell for a month with none, `int("")` raised, and the parser's `continue` dropped the whole month silently. DAB lost 206 months, SFB 59. MCO/FLL/MIA never carry a blank, so no graded MARCO airport figure was affected.
- **Repair (2026-11-30):** blank counts as 0 only when the sum identity holds (total equals the other leg); any other unparseable row and any sum-identity failure now raises instead of dropping.
- **Tested:** SFB 284 rows, DAB 287 rows, latest 2026-08 for both; SFB's 3 remaining gaps (2004-12, 2005-01, 2005-03) are absent at the source (raw HTML checked). Regression: MCO/FLL/MIA re-pull gives 287 rows each, identical to the 9/19 baseline except BTS's own revisions to 2026 months. **State: IMPLEMENTED · TESTED (author's tests only) · not independently verified.**
- ⚠️ Unrepaired hazard (named, not changed): an all-carrier pull of OTHER airports without `--out` overwrites the MCO/FLL/MIA baseline file. Every pull this session used `--out`.

## 2. Baseline — last 24 published months with the same months a year earlier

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

**Comparison base for the post-flood months:** Nov-2025 SFB 113,804 / DAB 29,891; Dec-2025 SFB 140,535 / DAB 35,067 (Nov-2024 102,236 / 27,466; Dec-2024 130,334 / 28,574).

**Structure that matters for reading it:**
- **SFB is a one-airline airport:** Allegiant (G4) carried 98.5–99.3% of SFB enplanements (Nov-25 99.2, Dec-25 98.9, Mar-26 99.3, Jun-26 98.8, Aug-26 98.5; `--carrier G4` pull, same session). SFB's count is Allegiant's schedule, set months ahead.
- **DAB is on a growth run** (+5% to +34% YoY every month Jul-25 to Aug-26; cause not identified here) — a flood read must be against its own trend, not zero.
- **Noise:** 2023-01..2026-08 (44 months), gap = airport YoY minus MCO YoY: SFB sd 9.57pp (p10 −13.1, min −18.8); DAB sd 12.07pp (median +8.7, p10 −7.9). Own-YoY sd SFB 10.2pp, DAB 14.6pp.
- **MCO as control is imperfect:** Spirit's liquidation depresses MCO's YoY through April 2027 (Spirit did not dominate SFB or DAB — NOT checked carrier by carrier this session), and Orange County is on DR-4957-FL for public assistance. The trailing baseline below is also post-Spirit, which keeps like with like.

## 3. Calibration: the hurricane analogs on the same measure

Deviation = month's gap vs MCO minus the airport's median gap over the six prior months (Mar–Aug).

| Event | SFB deviation | DAB deviation | Read |
|---|---|---|---|
| Ian, Sep 2022 (landfall 9/28; Central Florida river flooding) | +10.4pp | −2.5pp | no signal |
| Ian, Oct 2022 | −7.0pp | +7.7pp | no signal |
| Ian, Nov 2022 | −1.2pp | +10.7pp | no signal |
| Milton, Oct 2024 (statewide airport closures) | gap −4.0pp | gap −0.7pp | all three fell together; the gap removes it |

The raw gaps in 2022 (DAB −30.0 / −19.7 / −16.8pp) look like a disaster signal and are not one: DAB's pre-Ian gap was already −27.5pp (DAB lagged MCO's post-COVID rebound). ⚠️ That Ian brought major St. Johns flooding to Seminole/Volusia is general knowledge, NOT re-verified at NWPS this session.

## 4. Publication lag (from BTS's own record)

| Data month | Added to T-100 (TranStats release record) | Days after month-end |
|---|---|---|
| 2026-03 | 2026-06-11 | 72 |
| 2026-04 | 2026-07-10 | 70 |
| 2026-08 | 2026-11-12 (all T-100 tables; "10/2025 – 7/2026 updated") | 73 |

Source: `transtats.bts.gov/releaseinfo.asp`, read 2026-11-30 12:2x ET (August row VERIFIED at the page; March and April from the same page's July capture as returned by search, INFERRED). bts.gov newsroom pages returned 403 to this client — not retried (blocked-site rule); TranStats answered. Pattern: month M is added in the second week of month M+3. September 2026 is not posted yet (latest 2026-08 at 12:19 ET 11/30); expected ~12/10–12/14.

**Expected first reads:** November 2026 ≈ **2027-02-11**; December 2026 ≈ **2027-03-11**. Each release also revises the prior months (MARCO's FL-airport measurement: newest month revised up 0.8–2.3%); the gap vs MCO is taken within one vintage, so the revision bias largely cancels.

**Which month first:** **December 2026** is the first full post-flood month (record crests 11/28–12/01, recession into December). November is partial: storms from 11/16 (DR-4957 incident start) but record stage only the last three days, and November also carries the 11/13 FAA ground stop and Thanksgiving (11/26/2026 vs 11/27/2025; both in November). **Recommended read date: Fri 2027-03-12, November and December together in one read**; if December is not posted, re-check the following week.

## 5. Pre-read (written 2026-11-30 before either month exists; not a registered prediction — no MARCO rule calls for one)

- **Statistic:** for each airport, gap = airport YoY minus MCO YoY (BTS T-100, all carriers, one vintage). Baseline = the airport's median gap over **May–Oct 2026** (the six months before the 10/31 incident start). Deviation = month gap minus baseline.
- **Counts as a flood effect:** **December 2026 deviation ≤ −15pp at SFB or ≤ −18pp at DAB** (about 1.5 times each airport's gap sd), with November's deviation the same sign; and at SFB, not explained by an Allegiant capacity cut of similar size (check Allegiant's SFB seats on the existing T-100 segment route at read time).
- **Does not count:** a deviation inside those bands; a fall MCO shares (Spirit, airfares, the 11/13 ground stop, Canada, a statewide storm); a fall at SFB matched by an Allegiant schedule cut; any rise.
- **What a null means:** only that inbound air travel through these two airports did not move outside noise. It does not mean no local economic damage: the flood is an inland river flood that displaces residents, while these airports mostly carry inbound leisure visitors.
- **Unscored view:** ~85% that neither airport shows a deviation outside the band. Basis: Ian 2022, a larger event in the same counties, left no signal on this measure; SFB is one airline's schedule. Meaningful alternative: a DAB fall if coastal Volusia tourism took cancellations — the coast was not the flooded reach. Would change my mind: a report of airport closure, access-road flooding or terminal damage at SFB or DAB (UNCHECKED this session).

## 6. For Will's standing-read decision

1. **Slow:** the December answer exists about **3/11/2027**, three and a half months after the crest.
2. **Low power:** normal month-to-month noise is ±10–12pp and the best analog (Ian) produced nothing detectable.
3. **SFB measures Allegiant**, not the area's demand.
4. A faster count — the airports' own monthly traffic reports (the MIA basis, ~3 weeks) — would be a **new source**, existence UNCHECKED; it needs Will's word and would not fix points 2–3.
MARCO's view: one read at 3/12/2027 is cheap and worth having as a calibration point; a standing read is not worth it on this evidence.
