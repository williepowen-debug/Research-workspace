# AEOLUS · REGIME — verified primary sources

**Every command below was RUN on 2026-08-13 and returned the stated value.** **ISSUING-AUTHORITY primaries only — never a secondary, a screenshot or a search summary** (L-09 was learned twice).
> 🔴 **RULE GENERALISED 2026-09-18 (KB-AEO-132).** This line used to read *"CPC primaries only"* and that was written too narrowly: the principle is **the authority that ISSUES the index**, and CPC merely happens to be the issuer for ENSO products. **A BoM figure for the IOD is a PRIMARY and is admissible; a BoM figure for ENSO is a SECONDARY and is not.** The rule keys on who issues the index, never on which agency's name appears.

---

## THE FOUR INDICES — pull all four, or name which one you pulled

### ① ONI — official level & classification ✅
```bash
curl -s "https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt" | tail -6
```
`SEAS YR TOTAL ANOM`, 3-month overlapping seasons, **ERSSTv6** (🔴 **BASIS CHANGED 2026-08-10 — was ERSSTv5**; CPC footnote, verbatim: *"8/10/26: NCEI is discontinuing ERSSTv5, so RONI values have switched to ERSSTv6. The weekly OISSTv2.1 data remains unaffected."* Verified independently: `oni.ascii.txt` matches the v6 HTML table exactly across all twelve 2025 seasons. **AEO-02 resolves on this series, so its basis changed mid-prediction — ruling and materiality at KB-AEO-125: resolve on v6, shift ~0.1 °C is an order below the +0.30 margin.**), 30-yr centred baseline.
**Verified: `MJJ 2026 29.02 1.39`** (prior `AMJ 2026 28.74 0.95`).
CPC's footnote names RONI only. ONI's v6 basis rests on the independent table match, not on the footnote.
**This is the instrument my predictions resolve on** (AEO-02 = ONI ≥1.5 in an NDJ season).
⚠️ **ERSST revises — v6 no less than v5.** AMJ read **+0.98** on 8/3 and **+0.95** on 8/12; RONI MJJ read **+0.98** on 8/21 and **+0.97** on 9/18 — *revisions of the same series, not an error at any date.* **Use today's file and note the vintage.** CPC's own notice: *"values may change up to two months after the initial 'real time' value is posted. Therefore, the most recent RONI values should be considered an estimate."*

### ② RONI — relative ONI, the dynamical/teleconnection instrument ✅
```bash
curl -s "https://www.cpc.ncep.noaa.gov/data/indices/RONI.ascii.txt" | tail -6
```
`SEAS YR ANOM` — Niño-3.4 anomaly **minus the tropical-mean (30°S–30°N) SST anomaly**, back to 1950.
**Verified: `MJJ 2026 0.98`.**
🔑 **BASIS: ERSSTv6 since 2026-08-10** (was ERSSTv5 — verified against the v5/v6 tables at three discriminating seasons: JFM 2025 −0.8 v6 / −0.9 v5 · JJA 2025 −0.4 / −0.5 · OND 2025 −1.0 / −0.9). **Product home, linked from `ensodisc.shtml` — use it as the navigation path so a future 404 never becomes a search:** `https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso/roni/` (full HTML table, v5 archive, revision notice).
> 🔴 **A 404 recorded here on 2026-09-11 DID NOT REPRODUCE on 2026-09-18** — the command above returned HTTP 200, 920 rows, verified twice. It was transient or client-side. **That single failure was logged as an instrument loss, carried in STATUS for a week and consumed a task slot. RETRY BEFORE DECLARING AN INSTRUMENT LOST.**

🔑 **This is the index CPC now frames its headline probabilities in** — and it is the answer to the L-09 baseline problem, because it nets out the warming background. **See `DOSSIER.md` § "the offset is not a constant" before converting between ONI and RONI.**

### ③ Monthly OISST — trend ✅
```bash
curl -s "https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices" | tail -4
```
**Column order: `NINO1+2 · NINO3 · NINO4 · NINO3.4`** (each with its own ANOM). 1991-2020 fixed baseline.
**Verified Jul 2026: Niño-3.4 `29.33 / +2.03`; Niño-1+2 `25.40 / +3.56`.**

### ④ Weekly — fastest trend, noisiest ✅
```bash
curl -s "https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for" | tail -5
```
**Column order: `NINO1+2 · NINO3 · NINO3.4 · NINO4`** — ⚠️ **NOT the same order as `sstoi`.**
**Verified 05AUG2026: Niño-3.4 `29.5 / +2.6`** (trend 15Jul +2.1 → 22Jul +2.2 → 29Jul +2.3 → 05Aug **+2.6**).
⚠️ **Weekly is noisy** — a +0.7→+1.7 one-week jump is a *candidate*, not a regime change (L-08). **Verify against the next monthly print before banking it.**

### ⑤ ENSO Diagnostic Discussion — the prose & forward odds ✅
`https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/enso_advisory/ensodisc.shtml`
**Monthly, ~2nd Thursday.** **Verified 8/13:** *">90% chance of a very strong event"* NH fall/winter 2026-27; *"69% chance of a historic event… (+2.5 °C or more for a 3-month RONI value)"* OND.
⚠️ **Quote the synopsis verbatim and record the issue date.** The URL is stable; **the content is replaced monthly and is not versioned.**
🔴 **The Niño figures in the discussion PROSE are RELATIVE MONTHLY indices** — OISSTv2.1 minus the 20°N–20°S tropical mean, re-scaled, 1991-2020 (Fig. 2 caption; verified 10/9, KB-AEO-181). 10/8 issue: **+2.1 relative** vs **+2.84 traditional** (`sstoi.indices`) for the same September. **Never relay them as "weekly" and never set them beside ④** (WALTER `-027` did, 10/8). Headline odds can change DEFINITION between issues (9/10 ">90% very strong" → 10/8 ">83% strong-to-very-strong") — read the strength table, not the headline.

---

### ⑥ WEEKLY BRIEFING DECK — the only CPC primary that updates BETWEEN monthly discussions ✅ *(added 2026-08-27; proposed by the regime worker, ratified by AEOLUS)*

```bash
curl -sL "https://www.cpc.ncep.noaa.gov/products/analysis_monitoring/lanina/enso_evolution-status-fcsts-web.pdf" -o enso_deck.pdf
```
**33 slides; carries a `prepared` date** (24Aug2026 at registration). Alert status, subsurface heat content, SOI, forecast plumes. **Fills the ~4-week gap between Diagnostic Discussions** — ⑤ sat unchanged from 13Aug while this updated twice.

🔴 **DO NOT CITE ITS "latest weekly SST departures" BULLET SLIDE FOR ANYTHING SCORED.** That slide is the source of the mismatched **0.0 / 1.8 / 2.5 / 3.2** quad (Niño-4/3.4/3/1+2). **`wksst9120.for` (④) for the same week reads 2.6 / 3.3 / 4.0 (19AUG).** **No 2026 week matches the deck's quad at any date.**
**Three CPC products, three different numbers for "the ENSO state"** — ④ traditional weekly · this slide · ⑤'s prose.
**BASIS: RESOLVED 2026-10-09 (regime worker, KB-AEO-181):** the slide's chart beside the bullets is titled **"Relative SST Anomalies"** — the bullet quad is the **RELATIVE weekly** index (tropical mean removed), same OISSTv2.1 as ④, which is why no week of ④ ever matched it. The earlier "ERSSTv5" label on ⑤'s July triple matches the relative chart and was most likely wrong too (inferred from values; old captions not re-readable). *(The 8/27–10/9 "unresolved" analysis lives in `regime/workbook/LOG.tsv` and KB-181.)*
⛔ **Do NOT derive a conversion offset.** A ~0.8 uniform gap inferred from a 3-point coincidence is the free-parameter crosscheck that validates nothing.
✅ **RULING: `wksst9120.for` (④) is the sole authoritative weekly figure.** The deck's RONI restatement (1.0 °C) **is** consistent with `RONI.ascii.txt` (0.98) — the defect is confined to that one bullet slide.

## SEASONAL OUTLOOKS — beat composites, and are the highest-value routed product

`https://www.cpc.ncep.noaa.gov/products/predictions/long_range/`
Monthly + seasonal (temp / precip) probabilistic outlooks, issued **~the third Thursday**.

🔴 **CPC DJF 2026-27 outlook (~8/20) is the single highest-value dated item I hold.** It is **season-specific for this winter** and therefore **supersedes any composite** — with a 69% historic-event probability there is no analogue set left to average (L-14/L-17). **Owed to WATT and MARCO.**
✅ **Status: FETCHED 2026-09-18 as GIS shapefiles** (`ftp.cpc.ncep.noaa.gov/GIS/us_tempprcpfcst/seastemp_<YYYYMM>.zip` / `seasprcp_<YYYYMM>.zip`; layer `lead<N>_DJF_temp` / `_prcp`; `Fcst_Date` and `Valid_Seas` are in the .dbf) — DOSSIER §6. *(Superseded 2026-10-21, DAEDALUS refresh item 5: "PUBLIC-AND-UNFETCHED — my 8/12 extraction failed". The lesson stands: unfetched is not unavailable.)*

---

## RELIABILITY / CAVEAT SOURCES (for the n-of-analogues discipline)

- **NOAA Climate.gov ENSO Blog** — the best public source on composite *limits* and the vortex/SSW link, including NOAA's own caveat that **1997-98 produced no major SSW.**
- **IRI/CPC plume** — model spread. **Report the spread, not the mean alone.**
- Verified precedent from my own work: **UW notes WA snowpack "fared pretty well" in all three very-strong events (1984/1998/2016)**, against the composite's dry signal.

---

## KNOWN TRAPS — every one of these has actually bitten me

| Trap | Guard |
|---|---|
| Mixing baselines in one sentence | **Four live numbers are all correct: see DOSSIER §1 for the current four.** Name the instrument. |
| "+3 °C!" | Almost always **Niño-1+2** (today +3.56), not 3.4. **Check region first.** |
| `wksst` vs `sstoi` column order | 3.4 is **3rd** in wksst, **4th** in sstoi. Read the header. |
| Assuming a search summary's ENSO figure | **Cost me a wrong number twice.** Pull the CPC file. |
| Treating an ERSST revision as someone's error | It is a revision. Note the vintage; don't hunt a culprit. |
| Quoting "strongest El Niño on record" without naming the basis | **TRUE on the ABSOLUTE instruments (ONI +1.80, weekly +2.9), NOT YET TRUE on the RELATIVE one — RONI JJA +1.36 is 0.04 BELOW 2023-24's peak of +1.40.** NIFC's 9/01 fire outlook makes exactly this unlabelled claim. KB-AEO-124. |
| Reading CPC's 75% "historic event" odds as a description of the present | It is a FORECAST of a large further rise. **RONI is 1.14 BELOW the +2.5 bar today**; CPC's own median reaches it only at OND. |
| Converting RONI↔ONI with a fixed offset | **The offset is NOT constant — it has grown every decade.** See `DOSSIER.md`. |
| Quoting a composite into a record event | State the **n of same-amplitude analogues**; if n<5 say so. |

---

## ⛔ UNREGISTERED INSTRUMENTS — named so the hole is visible (added 2026-09-18, KB-AEO-132)

| Index | Issuer | State |
|---|---|---|
| **IOD** (Indian Ocean Dipole) | **NOAA PSL** (DMI, HadISST1.1) | 🟡 **REGISTERED 2026-12-15, lags months:** `curl -s https://psl.noaa.gov/data/timeseries/month/data/dmi.had.long.data` (year + 12 monthly values, deg C, -9999 = missing). Context for C2's Australian wheat and palm legs, never graded. ⛔ **BoM's website is CLOSED to automation:** its 403 page (12/15) tells automated users to stop. Never retry it. BoM names an anonymous FTP channel as its own alternative; not tested. |
| **MJO** | CPC | no command registered; the deck discusses it qualitatively and publishes no index value |
| **PDO** | NOAA/NCEI | no command registered; no CPC product |
| **SOI** | CPC / BoM | 🟡 **qualitative only** at a registered primary — 9/10 verbatim: *"The traditional and equatorial Southern Oscillation indices remained negative."* No numeric value in any registered primary. |

> **Why this table exists:** on 2026-09-18 a worker followed the scope rule correctly, refused to substitute a BoM figure, and reported the gap — **and the gap had been invisible until someone was asked to look.** A correctly-followed rule was doing its job and hiding a hole at the same time. **Nothing was mis-measured; something went unmeasured, and only this file knew.**

## 🟠 VORTEX · 10 hPa 60°N ZONAL-MEAN ZONAL WIND — verified 2026-11-05, owner read for GATE-TERRY-UNG-01
**Not a registered score instrument.** Log in `workbook/LOG.tsv`. No grade from a forecast.
```bash
# GFS 0.25, scout basis = .anl (KB-AEO-246, WQ-606 A); swap for .f000 to read the second file. Posts ~3.3 h after the cycle.
# NOAA inventories label both files anl; .f000 is excluded by the card method, not as invalid.
curl -s -o g.grib2 "https://nomads.ncep.noaa.gov/cgi-bin/filter_gfs_0p25.pl?dir=%2Fgfs.YYYYMMDD%2FHH%2Fatmos&file=gfs.tHHz.pgrb2.0p25.anl&var_UGRD=on&lev_10_mb=on&subregion=&leftlon=0&rightlon=359.75&toplat=60&bottomlat=60"
python3 ../sources/2026-11-05_vortex-owner-read/read_u10.py g.grib2
```
ECMWF open data: `https://data.ecmwf.int/forecasts/<YYYYMMDD>/<00|12>z/ifs/0p25/oper/<YYYYMMDD><HH>0000-0h-oper-fc.index`, select `param u, levelist 10, levtype pl`, range-GET the `.grib2`, take the 60.0N row. CCSDS-packed, so it needs eccodes (`pip install --target <scratch> eccodes`; not in `.venv`). Retention ~4 days. Posts at 07:34:00Z / 19:34:00Z (Last-Modified on 11/3, 11/4, 11/5 cycles); read that header before setting a wait. GFS 18Z `.anl` was there at 21:35Z on 11/5. GEOS-FP: `curl -gsS "https://opendap.nccs.nasa.gov/dods/GEOS-5/fp/0.25_deg/assim/inst3_3d_asm_Np.ascii?u[T0:T1][30][600][0:1151]"`, T = 8 × days since 2017-12-01 + hour/3, ≤16 times per request. AO/NAO: `https://ftp.cpc.ncep.noaa.gov/cwlinks/norm.daily.ao.cdas.z1000.19500101_current.csv`, `norm.daily.nao.cdas.z500.19500101_current.csv`.

## HEATING DEGREE DAYS (C3 winter) — home set 2026-11-23 (KB-AEO-314)
```bash
python3 ../scripts/c3_winter_grade.py <cache dir> --series   # run from regime/; first run pulls 31 archive files; default client name
```
Pulls CPC `Population.Heating.txt` and FRED `DHHNGSP` fresh; prints the 30-day band read, the WQ-736 read and SERIES rows. ⚠️ Checked against 10/08 only; the WQ-736 price run has not yet fired in live use.
