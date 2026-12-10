# AEOLUS WATER — RUN REPORT

run_date: 2026-12-10 (pulls 16:51-16:57 ET, stamped from `date`; rows stamped 16:54 ET)

observations_added:  318 rows to workbook/SERIES.tsv (lees_ferry_q 14, powell_inflow 35, vicksburg_stage 29, cairo_stage 28, stlouis_stage 36, maxau_q 30, worms_q 30, mainz_q 30, kaub_q 30, duisburg_ruhrort_q 30, emmerich_q 26); 1 row to workbook/LOG.tsv (water_worker_refresh). Files verified LF, no duplicate (date, instrument) keys. DOSSIER.md rewritten; prior version kept verbatim at water/archive/WATER_DOSSIER_ARCHIVE_2026-12-10_full-pre-rewrite.md (cksum 2893686982 20031).

threshold_state (levels and margins only, nothing graded):
- Kaub daily mean 76.29 cm [12/09, from AEOLUS 12/10 row; not re-pulled]: 36.3 cm above 40; Duisburg 235.34 [12/09]: 55.3 cm above 180. 40/180 NOT FIRED. WSV forecast Kaub 134 cm by 12/12 07:00.
- Mead 1,041.55 [12/09] +6.55 vs 1,035; Powell 3,541.77 [12/09] +31.77 vs 3,510 (AEOLUS rows, not re-pulled).
- Memphis +11.08 ft [17Z 12/10] rising, lowThreshold -8, autumn low -5.79 [11/27]. Vicksburg 17.85 ft (lowThreshold 0.8, window low 4.78 [12/01 15Z]). Cairo 30.59 ft (lowThreshold 10.3, window low 9.66 [11/25 11Z]). St. Louis 9.90 ft (08:00 obs), no reference plane.
- Panama, USDM, Danube, Contargo: AEOLUS/earlier-worker 12/10 rows carried as recorded, not re-pulled.

changes:
- Rhine discharge: Kaub 1,630 m3/s [11/24] -> 770 [12/09] (-53%); Duisburg 2,470 [11/23] -> 1,054. Peak followed the 11/13 exit.
- Powell inflow 7,624 cfs [12/09], Dec 1-9 mean 8,197 vs Nov mean 17,617; Lees Ferry flat 6,780-6,860 cfs.
- Lower Mississippi and Ohio all rising since 12/01-02: Vicksburg 4.78 -> 17.85, Cairo 12.9 (11/27 mean) -> 30.59, St. Louis 3.59 [12/05] -> 9.90.
- WSV forecast init 12/10 07:00 CET: Kaub 86 -> 134 by 12/12 07:00, estimate 284 at 12/14 07:00; Duisburg 239 -> 314, est 435; Emmerich 79 -> 106, est 217.

proposed_findings (proposal only; AEOLUS adjudicates):
1. Cairo CIRI2 hourly stage was below its NWPS lowThreshold 10.3 ft for 28 hourly reads on 11/24-25 (min 9.66 [11/25 11Z]); Vicksburg lowThreshold 0.8 was not reached (window min 4.78). Previously only Memphis was tracked against its reference. Source: NWPS /gauges/CIRI2 and /stageflow/observed, pulled 12/10 16:5x ET. Levels only under the 9/18 standing rule.
2. Rhine discharge peak 1,630 m3/s at Kaub on 11/24-25 then -53% in 15 days; 12/09 Kaub stage 76.29 is below GlW 77 again but WSV forecasts a rise to 134 cm by 12/12. Source: PEGELONLINE Q and WV, pulled 12/10.
3. Powell inflow is back to ~8,000 cfs baseline; Mead flat 1,041.3-1,041.6 since 11/21 with Lees Ferry release ~6,800 cfs. Source: USBR 919/29, USGS 09380000.

gaps:
- Yangtze: one try, `curl -sL -m 45 http://www.cjh.com.cn/sqindex.html` returned rc 28 (timeout), HTTP 000. Not refreshed; nothing substituted.
- Snowpack: SOURCES.md section 2 has page URLs but no pull command; not pulled (seasonal, Apr-1 instrument).
- Lees Ferry: USGS dv returned only 14 of 36 days 11/05-12/10 (22 absent, not zero).
- Emmerich Q starts 11/13 and 11/13 is n=48, skipped (incomplete). 12/10 discharge is a partial day (n=91), skipped.
- Not pulled (outside tasked subset): Powell storage 919/17, Maxau/Worms/Mainz/Emmerich stage, state-level USDM, Nevada v. Burgum docket, December 24-Month Study (AEOLUS found it unposted at 12:42 ET), CBS, heating oil.
- Paraná remains stopped (fich.unl.edu.ar bot page 11/23).
- The archive copy of the old dossier sits at water/archive/ (inside my folder) rather than AEOLUS/archive/, because I may not write outside water/. AEOLUS may move it.
