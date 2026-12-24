# AEOLUS · REGIME — live dossier

**As-of: 2026-12-10**, ENSO figures at CPC primaries; vortex figures at NOAA GFS (NOMADS); AO/NAO at CPC cdas csv. Consolidated from KB-AEO-016/021/038/045/046/053/054/111 + VX-19/20, refreshed against KB-AEO-370/372/386.

> **Last real data refresh: 2026-12-10**  ·  **Dossier written: 2026-12-10**

> *(Data date = the newest observation pulled: ONI/RONI SON (file 3 Dec), OISST Nov (file 2 Dec), weekly Niño-3.4 week centred 02DEC, AO/NAO 12/08, HDD 12/08, Henry Hub 12/08, 10 hPa wind 12/10 00Z. Two-clock header (PAT-044): `scripts/ledger_staleness.py` reads the first line; a hygiene edit must NOT bump the data date.)*
>
> **History:** the full 2026-11-05 dossier (state tables, the 10/08 forward curve, 15 Oct DJF diff, 10/29 vortex forecast tables, prior open questions) is preserved verbatim in `archive/REGIME_DOSSIER_ARCHIVE_2026-12-10_full-11-05-dossier-verbatim.md`. Older passes: `../archive/REGIME_DOSSIER_ARCHIVE_2026-10-21_*` and `..._2026-10-29_*` (grep, never boot-read).
> ⚠️ **Known-bad: `wksst8110.for`** (dead file ending 27JAN2021). The right file is `wksst9120.for`.
> **Observations → `regime/workbook/SERIES.tsv`** · findings → central `workbook/KB.tsv` · synthesis → `STATUS.md`. **Flow is one-way.** **Feeds:** C1 · C2 · C3 · C5 · C6 (root: owns the ENSO indices).

---

## 1. STATE — four registered instruments, all correct, none interchangeable

**Pulled 2026-12-10: ONI/RONI to SON (file Last-Modified 3 Dec), OISST to Nov (2 Dec), weekly to 02DEC.** Never mix these in one sentence; name the instrument beside every number.

| Instrument | Value | As-of | Basis | Reads |
|---|---|---|---|---|
| **ONI** (official level) | **+2.73** | **SON 2026** | ERSSTv6, 30-yr centred | JJA +1.80 → JAS +2.16 → ASO **+2.51** (revised from +2.46) → **SON +2.73**. Above very strong 2.0 by **+0.73**. **Highest SON in the file** (2015 +2.28, 1997 +2.24); 0 of 922 seasons higher |
| **RONI** (dynamical) | **+2.15** | **SON 2026** | ERSSTv6, 1991-2020 | JJA +1.36 → JAS +1.69 → ASO **+2.01** (revised from +1.97) → **SON +2.15**. **0.35 below** the +2.5 historic bar. **2nd-highest SON: 1997 +2.22 is higher.** Highest RONI in file for any season is DJF 1983 +2.40 |
| **OISST monthly** (trend, traditional) | **+3.20** | **Nov 2026** | OISST, 1991-2020 fixed | Aug +2.52 → Sep +2.84 → Oct +3.25 → **Nov +3.20, the first monthly dip of the event (−0.05)** |
| **Weekly** (fast trend, traditional) | **+3.5** | **week ctr 02DEC 2026** | OISSTv2.1, 1991-2020 | 11NOV +3.2 → 18NOV +3.3 → 25NOV +3.4 → **02DEC +3.5**. 09DEC not yet posted. Rank within the file's record not recomputed this pass |
| Niño-1+2 | **+5.68** monthly (Nov) / **+6.4** weekly (02DEC) | Nov / 02DEC | | *the number that gets misquoted as "3.4"*. Weekly 18NOV +5.7 → 25NOV +5.9 → 02DEC +6.4 |
| Niño-3 / Niño-4 | **+4.41 / +1.36** monthly (Nov) · **+4.9 / +1.4** weekly (02DEC) | Nov / 02DEC | | Niño-4 still the weakest region |
| *Relative monthly Niño-3.4* — **NOT a registered instrument** | *+2.3* | *Nov 2026* | *OISSTv2.1 minus tropical mean, re-scaled, 1991-2020* | *CPC 12/10 Discussion prose (Niño-3 +3.6, Niño-1+2 +5.0). Compare traditional Nov +3.20: ~0.9 lower by construction. Never set beside the weekly* |

⚠️ **Four simultaneously-true registered numbers for "the ENSO state" as of 2026-12-10: +2.73 (ONI, SON) · +2.15 (RONI, SON) · +3.20 (OISST monthly, Nov) · +3.5 (weekly, 02DEC).** CPC's prose quotes a fifth (+2.3, relative monthly, Nov).
**ONI − RONI = +0.58 (SON, recomputed, same 3 Dec vintage); ASO +0.50.** Not a conversion factor (§2).
⚠️ **ERSST revises:** ASO moved +0.05 (ONI) and +0.04 (RONI) between the 5 Nov and 3 Dec files. A revision, not an error; use today's file and note the vintage.

**CPC 10 Dec 2026 Discussion (AEOLUS-adjudicated, KB-AEO-372; quoted from the LOG row, not re-fetched this pass):** **El Niño Advisory**; strong-to-very-strong **>81% through JFM 2027**, peak in 1-2 months; **historic (RONI ≥ +2.5) NDJ odds cut to 1 in 4 (from ~60%)**. Next Discussion **14 Jan 2027**.
🔴 **Do not read the historic-odds cut as a fall in the present state.** Observed RONI SON +2.15 is still rising; the cut is a forecast change. The 8 Oct issue said historic 83% for OND and 70% for NDJ (the November-January window); compare across issues only by naming the season, because the headline season differs between issues. The Strength Outlook table is an image and was not re-read; the 8 Oct forward curve is in the archive and is **superseded, not current**.
**Resolved by AEOLUS:** AEO-14 graded **MISS** (AO window 11/07–12/04, longest run ≤ −1.0 = 4 days, KB-AEO-370).

---

## 2. 🔑 THE ONI↔RONI RECONCILIATION

Live carry: the ONI−RONI offset is NOT a constant (grew every decade; 2020s mean +0.44; **SON 2026 +0.58, ASO +0.50, JAS +0.47** — widening, three consecutive reads). RONI record = DJF 1983 +2.40; ONI peaks 2015-16 +2.59 / 1997-98 +2.37. ONI and RONI answer different questions: never present one as a correction of the other, never convert at a fixed offset. Teleconnections key to RONI (CPC framing). Decadal and peak-event tables: `../archive/REGIME_DOSSIER_ARCHIVE_2026-10-21_prior-passes-and-sec2.md` §2.

---

## 3. PER-CHANNEL SIGN TABLE — what the regime sets

| Channel | Sign | Confidence | Basis |
|---|---|---|---|
| **C1** hurricane | **SUPPRESS** ↓ | **HIGH** | shear |
| **C2** crops | ambiguous | **LOW** | drought geography is southern Plains, not the corn belt |
| **C3** winter demand | **MEAN down** ↓ · **PEAK: no sign** | mean HIGH · **peak REFUSED** | n=2 very-strong analogues, **split 1-1**. Live read (report only, band window closed until 12/30): 30-d HDD **Middle Atlantic −18.2%, E N Central −19.0%** vs 1991-2020 [12/08]; 7-day CONUS −30.2% |
| **C4** fire | southern-Plains fire risk should **abate** by late autumn | MED | the wet-south signal — AEO-09 tests it |
| **C5** Panama | drought risk ↑ | MED | El Niño → Panama hydrology |
| **C5** Rhine | **NO SIGN — separate basin** | — | ⚠️ **European basin. Never weld to the ENSO root.** |
| **C6** Colorado | **NOT relief** | MED | see §4 |

**Independence accounting:** C1 + C2 + C3 + C5-Panama + C6 share **ONE** root. **Count it once.** C5-Rhine is independent.
**Henry Hub spot (FRED DHHNGSP): $3.09 on 12/08** (script line 4.52, run 0; WQ-736 leg NOT MET per `c3_winter_grade.py`; report only, graded by AEOLUS).

---

## 4. ⚠️ TWO GUARDS AGAINST INTUITIVE-BUT-WRONG READS

**① A record El Niño does NOT refill the Colorado.** The reliable wet signal is the Southwest / Lower Basin; Powell's inflow is UPPER Basin, near the ENSO precipitation dipole pivot where the signal is weak and sign-ambiguous. CPC's 15 Oct DJF outlook moved the weak wet tilt north to Grand Lake, Aspen and Page AZ (EC → Above 33%); the 9/17 issue had Equal Chances at 10 of 12 headwater points. **The 11/19 issuance was not diffed this pass** (gap, see RUN_REPORT). Full treatment → `../water/DOSSIER.md`; 15 Oct point table → the archived dossier §6.

**② The northern tier goes MILDER, not colder.** CPC: storm track shifts SOUTH in a strong El Niño; the North goes milder and less stormy. I got this backwards once (L-13) and MARCO logged it. **Rule: when a packet's conclusion turns on a directional climate premise, pull the primary for THAT premise in the same session.** A well-argued packet deserves MORE premise-scrutiny, not less.

---

## 5. THE RELIABILITY PROBLEM — governing (L-14 → L-17)

Composites are built mostly from weak and moderate events. Three degradations found 8/12: **PJM winter peak** (n=2 very-strong analogues, split 1-1; both of PJM's highest winter peaks came in non-strong-El-Niño winters), **PNW snowpack** (UW: WA snowpack "fared pretty well" in 1984/1998/2016), **polar vortex** (NOAA: 1997-98 produced no major SSW). With CPC's historic-event odds now **1 in 4 for NDJ** (down from ~60%), the analogue set is still thin but is no longer trending to n=0 on CPC's own forecast; an observed RONI of +2.15 is already beyond every composite built from pre-1997 weak events. **The composite gives the mean sign; it does not give the tail.**
The CPC DJF outlook is season-specific but not composite-independent: CPC states it *"strongly utilized"* ENSO composites (logged 8/21). L-14 constrains it rather than being retired by it.

---

## 6. CPC DJF 2026-27 OUTLOOK — state of the diff series

Fetched as GIS polygons (`seastemp_<YYYYMM>.zip` / `seasprcp_<YYYYMM>.zip`, `ftp.cpc.ncep.noaa.gov/GIS/us_tempprcpfcst/`). Last diffed: **15 Oct vs 17 Sep** (PJM/NW warmth strengthened at 3 of 8 points; weak wet tilt reached the Upper Basin). **Not diffed since** (no row for the 11/19 issuance; the 12/17 issuance is not out yet; outside this pass's pull scope). Full 15 Oct table: archived dossier §6. AEO-07 / AEO-08 (PJM DJF) are measurement-only here; AEOLUS grades.

---

## 7. TELECONNECTIONS — STRATOSPHERIC POLAR VORTEX · AO · NAO

⛔ **No registered score instrument.** Values live in `workbook/LOG.tsv` / SERIES; no SSW classification here (definitions are AEOLUS's call). Commands: `SOURCES.md` § VORTEX.

**10 hPa 60°N zonal-mean zonal wind (GFS 0.25 `.anl`, 00Z):** 10/29 +14.1 (IFS) → fell to **0 on 11/5** (ECMWF 12Z −0.28 the first analysis below 0 on a grade basis; GFS 11/6 00Z −0.36) → **trough −2.71 [11/11 06Z]**, 30 hPa never below 0 → rebuilt: 11/19 +13.74 → 11/23 +23.22 → **12/10 +34.98 m/s** (KB-AEO-386). Not graded here; 30 hPa not pulled 12/10; climatology for 12/10 not computed this pass, so "how strong" is unanswered.
**AO / NAO (CPC cdas csv, Last-Modified 10 Dec 13:55 GMT):** latest 12/08 **AO −0.005, NAO +0.388.** AO path 12/04 +0.788 → 12/05 −0.247 → **12/06 −1.308** → 12/07 −0.693 → 12/08 −0.005; NAO 12/04 +1.235 → 12/08 +0.388. **AEO-14 MISS (KB-AEO-370):** longest run ≤ −1.0 = 4 days (11/10–13). ⚠️ Daily values swing sign within days; one negative day says nothing about a regime.
⚠️ The legacy `norm.daily.ao.index.b500101.current.ascii` stopped 9/30; use the `cdas` csv.

---

## OPEN QUESTIONS

1. **Should channel signs be re-derived against RONI rather than ONI?** (§2). Real work, still not done.
2. **Track the ONI−RONI offset** — now **+0.58** (SON), widening three reads running. Recompute each pass; not a conversion factor.
3. **Is the analogue set shrinking?** CPC historic-event odds fell to 1 in 4 (NDJ) on 10 Dec; observed RONI SON +2.15 is 0.35 below the bar and the historic-event record RONI is +2.40. Report only.
4. **IOD: REGISTERED 2026-12-15 on NOAA PSL (KB-AEO-416, SOURCES.md); July 2026 +0.539.** Earlier note: no command registered. BoM is admissible as issuer (SOURCES.md § UNREGISTERED), but no command exists, so no IOD value was pulled 12/10. It modulates C2's Australian-wheat and SE-Asian-palm legs. **Registering the command is owed (AEOLUS's call).** MJO / PDO / SOI: same, no numeric source.
5. **`verystrong_prob_ond` closed since 11/05** (KB-229); the Strength Outlook is an image. `p_roni_ge20_ond` carries OND P(RONI ≥ 2.0): Sep 98, Oct 100 — **no Nov/Dec issue rows**. Gap, not zero.
6. **AEO-02** resolves on ONI in NDJ: ONI SON +2.73 already exceeds the +1.5 line; NDJ not yet printed. AEOLUS resolves.
7. **AEO-09** (`../wildfire/`) remains the cheapest live test of composite reliability: does the wet-south signal verify where it is strongest? If not, L-14 governs and the C1 suppression leg downgrades with it.
8. **ERSSTv5 → v6 basis change (8/10):** both files are v6; residual v5 wording sits at `README.md` line 22 and in SOURCES.md known-traps values (SOURCES.md is outside this pass's edit scope as a file to rewrite; flagged only).
