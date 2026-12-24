# AEOLUS · REGIME — live dossier

**As-of: 2026-12-24.** ENSO figures at CPC primaries; vortex at NOAA GFS and ECMWF; AO/NAO and heating degree days (HDD) at CPC.

> **Last real data refresh: 2026-12-24**  ·  **Dossier written: 2026-12-24**

> *(Data dates: 10 hPa wind 12/24 06Z · AO/NAO 12/22 · HDD 12/22 · Henry Hub 12/22 · weekly Niño week centred 16DEC · OISST monthly Nov · ONI/RONI SON. Two-clock header (PAT-044): `scripts/ledger_staleness.py` reads the first line; a hygiene edit must NOT bump the data date.)*
>
> **History:** the 12/10 dossier is verbatim in `archive/REGIME_DOSSIER_ARCHIVE_2026-12-24_full-12-10-dossier-verbatim.md`; the 11/05 one in `archive/REGIME_DOSSIER_ARCHIVE_2026-12-10_full-11-05-dossier-verbatim.md`; older passes in `../archive/REGIME_DOSSIER_ARCHIVE_2026-10-21_*` and `..._2026-10-29_*`.
> ⚠️ **Known-bad: `wksst8110.for`** (dead file ending 27JAN2021). The right file is `wksst9120.for`.
> **Observations → `workbook/SERIES.tsv`, `LOG.tsv`** · findings → central `workbook/KB.tsv` · synthesis → `STATUS.md`. **Flow is one-way.** **Feeds:** C1 · C2 · C3 · C5 · C6.

---

## 1. STATE — four registered instruments, all correct, none interchangeable

Name the instrument beside every number. ONI, RONI and OISST monthly have not posted since 12/02-03.

| Instrument | Value | As-of | Basis | Reads |
|---|---|---|---|---|
| **ONI** (official level) | **+2.73** | SON 2026 | ERSSTv6, 30-yr centred | JAS +2.16 → ASO +2.51 → SON +2.73. Above very strong 2.0 by 0.73. Highest SON in the file |
| **RONI** (dynamical) | **+2.15** | SON 2026 | ERSSTv6, relative to the tropical mean | JAS +1.69 → ASO +2.01 → SON +2.15. **0.35 below** the +2.5 historic bar. 2nd-highest SON (1997 +2.22) |
| **OISST monthly** Niño-3.4 (traditional) | **+3.20** | Nov 2026 | 1991-2020 fixed | Oct +3.25 → Nov +3.20, first monthly dip of the event. Niño-1+2 +5.68, Niño-3 +4.41, Niño-4 +1.36 |
| **Weekly** Niño-3.4 (traditional) | **+3.6** | week ctr 16DEC | OISSTv2.1, 1991-2020 | 25NOV +3.4 → 02DEC +3.5 → 09DEC +3.6 → 16DEC +3.6. Tied highest of 2,364 weeks in the file |
| Weekly, other regions | 1+2 **+6.0** · 3 **+4.9** · 4 **+1.4** | week ctr 16DEC | same | 09DEC: +6.4 / +4.8 / +1.4. Niño-1+2 is the number misquoted as "3.4" |

**ONI − RONI = +0.58** (SON, 3 Dec vintage); not a conversion factor (§2).
**Below the surface (CPC deck, 21 Dec):** upper-ocean heat anomalies have decreased since mid-October. Warm water at depth has weakened in the east-central Pacific and persists in the east; cold water at depth has strengthened in the west and spread east. Low-level westerly wind anomalies continue over the central and east-central Pacific.
**CPC outlook (issued 10 Dec; restated in the 21 Dec deck):** El Niño Advisory; strong-to-very-strong above 81% through JFM 2027; historic (RONI ≥ +2.5) **1 in 4 for NDJ**, with a 90% range of about 2.0 to 2.7. Compare odds across issues only by naming the season. Next Discussion **14 Jan 2027**.
**Open forecasts (AEOLUS grades):** **AEO-17** reads the first OND print of RONI (about 1/5): SON +2.15, so the season has to rise 0.35. **AEO-02** reads ONI for NDJ, a season that ends 1/31, so no NDJ value can exist on its 12/31 date; expected early February.

---

## 2. 🔑 THE ONI↔RONI RECONCILIATION

Live carry: the ONI−RONI offset is NOT a constant (grew every decade; 2020s mean +0.44; **SON 2026 +0.58, ASO +0.50, JAS +0.47** — widening, three consecutive reads). RONI record = DJF 1983 +2.40; ONI peaks 2015-16 +2.59 / 1997-98 +2.37. ONI and RONI answer different questions: never present one as a correction of the other, never convert at a fixed offset. Teleconnections key to RONI (CPC framing). Decadal and peak-event tables: `../archive/REGIME_DOSSIER_ARCHIVE_2026-10-21_prior-passes-and-sec2.md` §2.

---

## 3. PER-CHANNEL SIGN TABLE — what the regime sets

| Channel | Sign | Confidence | Basis |
|---|---|---|---|
| **C1** hurricane | **SUPPRESS** ↓ | **HIGH** | shear |
| **C2** crops | ambiguous | **LOW** | drought geography is southern Plains, not the corn belt |
| **C3** winter demand | **MEAN down** ↓ · **PEAK: no sign** | mean HIGH · **peak REFUSED** | n=2 very-strong analogues, **split 1-1**. Live read: §3a |
| **C4** fire | southern-Plains fire risk should **abate** by late autumn | MED | the wet-south signal — AEO-09 tests it |
| **C5** Panama | drought risk ↑ | MED | El Niño → Panama hydrology |
| **C5** Rhine | **NO SIGN — separate basin** | — | ⚠️ **European basin. Never weld to the ENSO root.** |
| **C6** Colorado | **NOT relief** | MED | see §4 |

**Independence accounting:** C1 + C2 + C3 + C5-Panama + C6 share **ONE** root. **Count it once.** C5-Rhine is independent.

### 3a. C3 heating demand (report only; band window opens with the window ending 12/30)

| HDD vs 1991-2020 | to 12/08 | to 12/16 | **to 12/22** |
|---|---|---|---|
| Middle Atlantic, 30-day | −18.2% | −22.8% | **−18.9%** (706 vs 870.2) |
| E N Central, 30-day | −19.0% | −18.9% | **−14.9%** (830 vs 975.8) |
| CONUS, 7-day | −30.2% | −13.2% | **−8.0%** (166 vs 180.4) |

**ESTIMATE for the window ending 12/30: Middle Atlantic about −22%, E N Central about −18%.** Observed 12/1-22 plus CPC's 7-day HDD forecasts of 12/23 and 12/24. To reach 0%, 12/23-30 would have to run **+53% / +49%** colder than normal; the coldest such stretch in 1990-2020 was +42.6% (1993) / +48.8% (2000). CPC outlooks lean warm: 6-10 day (12/29-1/2) 33-50% above normal, 8-14 day (12/31-1/6) 50-70%, weeks 3-4 (1/2-15, issued 12/18) 60-70%. Arithmetic: `RUN_REPORT.md`.
**Henry Hub spot (FRED DHHNGSP): $2.70 on 12/22** (from $3.09 on 12/08; script line 4.59, run 0, WQ-736 leg NOT MET).

---

## 4. ⚠️ TWO GUARDS AGAINST INTUITIVE-BUT-WRONG READS

**① A record El Niño does NOT refill the Colorado.** The reliable wet signal is the Southwest / Lower Basin; Powell's inflow is UPPER Basin, near the ENSO precipitation dipole pivot where the signal is weak and sign-ambiguous. CPC's 15 Oct DJF outlook moved the weak wet tilt north to Grand Lake, Aspen and Page AZ (EC → Above 33%); the 9/17 issue had Equal Chances at 10 of 12 headwater points. CPC's 12/17 issue put January-March above-normal rain at 40% for Grand Junction and Denver, from 33% (KB-AEO-423). Full treatment → `../water/DOSSIER.md`; 15 Oct point table → the archived dossier §6.

**② The northern tier goes MILDER, not colder.** CPC: storm track shifts SOUTH in a strong El Niño; the North goes milder and less stormy. I got this backwards once (L-13) and MARCO logged it. **Rule: when a packet's conclusion turns on a directional climate premise, pull the primary for THAT premise in the same session.** A well-argued packet deserves MORE premise-scrutiny, not less.

---

## 5. THE RELIABILITY PROBLEM — governing (L-14 → L-17)

Composites are built mostly from weak and moderate events. Three degradations found 8/12: **PJM winter peak** (n=2 very-strong analogues, split 1-1; both of PJM's highest winter peaks came in non-strong-El-Niño winters), **PNW snowpack** (UW: WA snowpack "fared pretty well" in 1984/1998/2016), **polar vortex** (NOAA: 1997-98 produced no major SSW). With CPC's historic-event odds now **1 in 4 for NDJ** (down from ~60%), the analogue set is still thin but is no longer trending to n=0 on CPC's own forecast. **The composite gives the mean sign; it does not give the tail.**
The CPC DJF outlook is season-specific but not composite-independent: CPC states it *"strongly utilized"* ENSO composites (logged 8/21). L-14 constrains it rather than being retired by it.

---

## 6. CPC SEASONAL OUTLOOK — state of the diff series

Fetched as GIS polygons (`seastemp_<YYYYMM>.zip` / `seasprcp_<YYYYMM>.zip`, `ftp.cpc.ncep.noaa.gov/GIS/us_tempprcpfcst/`). AEOLUS's reads, not re-pulled here: the 11/19 temperature outlook was unchanged from 10/15 at 14 cities (KB-AEO-301); the **12/17** issue raised January-March warm odds in the Great Lakes and Northeast (Philadelphia, Chicago, Columbus, Indianapolis 40 to 50%) and Florida rain odds to 80% (KB-AEO-423). Next issue 1/21/2027. The 15 Oct table is in the 11/05 archive §6. AEO-07 / AEO-08 are AEOLUS's to grade.

---

## 7. TELECONNECTIONS — STRATOSPHERIC POLAR VORTEX · AO · NAO

⛔ **No registered score instrument.** Values live in `workbook/LOG.tsv` / SERIES; no SSW classification here (definitions are AEOLUS's call). Commands: `SOURCES.md` § VORTEX.

**10 hPa 60°N zonal-mean wind (GFS 0.25 `.anl`, 00Z):** November low −2.71 [11/11 06Z] → 12/10 +34.98 → 12/15 +42.37 → **peak +51.37 [12/18]** → 12/22 +42.90 → **12/24 +46.93** (06Z +46.90; 30 hPa +26.91). ECMWF 12/24 00Z agrees at +47.50. 12/11-14 were not pulled and are gone from NOMADS. No climatology is registered, so strength against normal is unanswered.
**Forecast (12/24 00Z, one deterministic run each): a weakening, no reversal.**

| Model | First low | Rebound | End of run |
|---|---|---|---|
| GFS | +27.2 [1/1] | +45.8 [1/5] | +32.0 [1/9] |
| ECMWF | +29.5 [12/29] | +48.4 [1/4] | **+23.4 [1/8], down 10.4 m/s in the last day** |

Both runs end while falling, and the last days of a single run carry little skill: re-read before 1/8. No ensemble was read.
**AO / NAO (CPC cdas csv):** latest 12/22 **AO −0.379, NAO +0.590.** AO was above 0 every day 12/09-12/21, peak +1.918 [12/18]; NAO above 0 every day 12/04-12/22. AEO-14 already graded MISS (KB-AEO-370).
⚠️ The legacy `norm.daily.ao.index.b500101.current.ascii` stopped 9/30; use the `cdas` csv.

---

## OPEN QUESTIONS

1. **Should channel signs be re-derived against RONI rather than ONI?** (§2). Not done.
2. **ONI−RONI offset:** +0.58 (SON), widening three reads running. Recompute at the OND print.
3. **AEO-02 date:** the row resolves 12/31, before its NDJ season ends (§1). AEOLUS's call.
4. **AEO-17:** no registered monthly RONI input, so no December value is stated (gap, `RUN_REPORT.md`).
5. **Strength Outlook table is an image:** `p_roni_ge20_ond` has no November or December issue rows. Gap, not zero.
6. **IOD** is registered on NOAA PSL and lags months: July 2026 +0.539 (KB-AEO-416). MJO / PDO / SOI: no numeric source.
7. **AEO-09** (`../wildfire/`) remains the cheapest live test of whether the wet-south signal verifies; if not, L-14 governs.
8. **Residual ERSSTv5 wording** in SOURCES.md known-traps values; flagged only.
