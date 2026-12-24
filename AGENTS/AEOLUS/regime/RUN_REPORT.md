run_date: 2026-12-24 10:43 ET

**Changed direction since the 12/08-12/10 reads**
- **Vortex:** strengthened to +51.4 m/s on 12/18, now +46.9 on 12/24. Both models forecast a weakening, then a rebound. **Neither forecasts a reversal.** ECMWF ends its run at +23.4 on 1/8 and still falling.
- **Heating demand:** the Middle Atlantic 30-day deficit widened to -22.8% on 12/16 and has narrowed every day since, to -18.9% on 12/22.
- **AO:** above zero every day 12/09-12/21, then -0.379 on 12/22.
- **ENSO:** weekly Nino-3.4 stopped rising (+3.6 two weeks running). CPC says upper-ocean heat has decreased since mid-October.

observations_added:  19 rows to SERIES.tsv (3 HDD; 6 weekly Nino regions for 09DEC and 16DEC; 10 daily 10 hPa winds 12/15-12/24), 5 rows to LOG.tsv. DOSSIER.md refreshed; the 12/10 version is verbatim in archive/REGIME_DOSSIER_ARCHIVE_2026-12-24_full-12-10-dossier-verbatim.md.

threshold_state:     (not graded)
- C3 winter band, Middle Atlantic 30-day HDD: -18.9% [to 12/22]; Yellow line 0%, 18.9 points below. Window closed until 12/30.
- C3 winter band, E N Central 30-day HDD: -14.9% [to 12/22]; 14.9 points below Yellow. Window closed until 12/30.
- WQ-736: CONUS 7-day HDD -8.0% [to 12/22] vs +10%; Henry Hub 2.70 [12/22] vs line 4.59, run 0. NOT MET per script.
- ONI SON +2.73: 0.73 above very strong 2.0. No new season.
- RONI SON +2.15: 0.35 below +2.5, NOT-FIRED. No new season.
- OISST monthly Nino-3.4 Nov +3.20; no line; no new month (file dated 2 Dec).
- Weekly Nino-3.4 +3.6 [16DEC]; no line; tied highest of 2,364 weeks in the file.
- CPC odds, 10 Dec issue: historic RONI >= +2.5 for NDJ "now 1 in 4"; no new issue until 14 Jan.
- 10 hPa 60N wind +46.9 m/s [12/24 06Z]; not a registered score instrument.

changes:
1. HDD vs 1991-2020

| | 12/08 | 12/12 | 12/16 | 12/19 | 12/22 |
|---|---|---|---|---|---|
| Middle Atlantic, 30-day | -18.2 | -17.4 | -22.8 | -20.8 | **-18.9** |
| E N Central, 30-day | -19.0 | -18.9 | -18.9 | -16.3 | **-14.9** |
| CONUS, 7-day | -30.2 | -21.7 | -13.2 | -8.0 | **-8.0** |

2. Window ending 12/30 (12/1-12/30): ESTIMATE

| | Middle Atlantic | E N Central |
|---|---|---|
| Observed 12/1-12/22 (HDD) | 532 | 605 |
| Normal 12/1-12/22 | 671.3 | 750.3 |
| Normal 12/23-12/30 | 260.8 | 294.3 |
| Normal, full window | 932.1 | 1,044.6 |
| Needed 12/23-12/30 for 0% | 400.1 | 439.6 |
| **How much colder than normal that is** | **+53.4%** (17.4 HDD a day extra) | **+49.4%** (18.2 a day extra) |
| Highest 12/23-12/30 in 1990-2020 | +42.6% (1993) | +48.8% (2000) |
| CPC forecast 12/23-12/30 | 199 (-23.7%) | 253 (-14.0%) |
| **Implied window figure** | **-21.6%** (731/932.1) | **-17.9%** (858/1,044.6) |
| Range if the 8-day total is off by 30 HDD | -24.8 to -18.4 | -20.7 to -15.0 |

   - Forecast part: 12/23 is from CPC's 12/23 7-day HDD issue, 12/24-30 from its 12/24 issue. The 12/10-12/16 issues ran low by 9.6 HDD on average in the Middle Atlantic (worst 19) and 6.0 in E N Central (worst 14). Those seven issues overlap.
   - If the remaining 8 days were exactly normal, the figures would be -14.9% and -13.9%.
   - CPC outlooks, chance of above-normal temperature (city points): 6-10 day (12/29-1/2, issued 12/23) Philadelphia, Pittsburgh, Columbus 33%, Detroit, Buffalo, Indianapolis 40%, Chicago, Milwaukee 50%; 8-14 day (12/31-1/6) 50-70%; weeks 3-4 (1/2-1/15, issued 12/18) 60-70%, with "the overall pattern is not favorable for any cold arctic intrusions". The next weeks 3-4 issue is due 12/25.
   - The file runs about two days behind, so the 12/30 window should be readable about 1/1.

3. Vortex, 10 hPa 60N zonal-mean wind (m/s)
   - GFS analyses 00Z: 12/10 +35.0, 12/15 +42.4, 12/18 +51.4 (peak), 12/20 +47.0, 12/22 +42.9, 12/23 +43.6, 12/24 +46.9. 30 hPa +26.9 [12/24]. ECMWF 12/24 00Z +47.5.

| Forecast from 12/24 00Z | 12/25 | 12/27 | 12/29 | 1/1 | 1/3 | 1/4 | 1/5 | 1/7 | 1/8 | 1/9 |
|---|---|---|---|---|---|---|---|---|---|---|
| GFS | 38.2 | 35.0 | 31.3 | 27.2 | 39.0 | 44.6 | 45.8 | 39.4 | 34.8 | 32.0 |
| ECMWF | 38.5 | 35.9 | 29.5 | 31.0 | 42.8 | 48.4 | 46.2 | 33.8 | 23.4 | n/a |

   - One deterministic run each, read every 24 hours. No reversal (below 0) at any step. The late-run drop is a reason to re-read before 1/8, not a finding.
   - AO daily 12/08-12/22: -0.01, 0.73, 0.76, 0.07, 0.05, 1.03, 1.62, 1.63, 1.31, 1.47, 1.92, 1.15, 0.96, 0.24, -0.38.
   - NAO daily 12/08-12/22: 0.39, 0.41, 0.31, 0.08, 0.06, 0.15, 0.26, 0.68, 1.23, 1.41, 1.29, 0.73, 0.56, 0.67, 0.59.

4. ENSO
   - Weekly regions, 09DEC to 16DEC: Nino-1+2 +6.4 to +6.0; Nino-3 +4.8 to +4.9; Nino-4 +1.4 to +1.4.
   - CPC deck, 21 Dec: upper-ocean heat anomalies decreasing since mid-October; warm water at depth weakened in the east-central Pacific, persists in the east; cold water at depth strengthened in the west and spread east; low-level westerly anomalies persist over the central and east-central Pacific. CPC's 90% range for NDJ RONI is "~2.0C and ~2.7C".
   - AEO-17 inputs: October and November are already inside the SON RONI value (+2.15); December is unknown. Required December value: gap, below.

proposed_findings:   (PROPOSALS, AEOLUS adjudicates)
1. The 12/30 window is very likely to open below the C3 Yellow line in both regions: 0% needs a colder 12/23-30 than any in 1990-2020, and CPC forecasts a warm one. Sources: CPC Population.Heating.txt daily_data and daily_forecasts_7day.
2. The vortex is forecast to weaken by roughly 40% from +47 by about 1/1 and rebound by 1/4-1/5, with no reversal in GFS (to 1/9) or ECMWF (to 1/8). Sources: NOMADS GFS, ECMWF open data, 12/24 00Z.
3. **AEO-02 has the date defect AEO-17 had.** It resolves 12/31 on an NDJ season that ends 1/31; ONI for NDJ should print in early February (SON printed 3 Dec). Nothing is in doubt about the level: ONI SON is +2.73 against 1.5.
4. Register CPC's 7-day HDD forecast in SOURCES.md: https://ftp.cpc.ncep.noaa.gov/htdocs/degree_days/weighted/daily_forecasts_7day/YYYY/MM/DD/Population.Heating.txt (same regions and weights as the band's file). Also the outlook files 610temp_latest.zip, 814temp_latest.zip and wk34temp_latest.zip in the registered GIS folder. I used all four without a SOURCES.md command, for the outlook step you asked for.
5. Method for AEO-17, not in any regime file: with a 3-month mean, OND minus SON = (December minus September)/3, so a 2.50 print needs December about 1.02 to 1.05 above September on RONI's own monthly basis, if earlier months are not revised.

gaps:
- AEO-17 December value: no registered monthly RONI input or method. The OISST monthly values (Oct +3.25, Nov +3.20) are a different basis and were not used.
- 10 hPa wind 12/11-12/14: NOMADS HTTP 404, "data file is not present; /common/data/model/com/gfs/prod/gfs.20261214/00/atmos/gfs.t00z.pgrb2.0p25.anl". Past retention; not worked around.
- u10_60n_gfs_anl_00z is used in SERIES.tsv but is not in AGENT.md's vocabulary; I followed the existing rows.
- No ensemble vortex forecast and no 10 hPa climatology: no command registered. The odds of a reversal, and strength against normal, are unanswered.
- New York City falls outside the outlook polygons at the point used; no value read.
- CPC Strength Outlook table is an image: no November or December p_roni_ge20_ond row.
- HDD for 12/23 has not posted; the forecast value stands in for it.
- Wind forecasts were read at 24-hour steps only.
- No CAPTCHA, block page or refusal. BoM not contacted.
