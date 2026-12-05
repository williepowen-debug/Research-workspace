# Evidence notes for the 12/07 refusal list (WQ-735, D:L1237)

**Written:** 2026-12-04, from 20:00 ET (`date`), by a read-only staff researcher for PROME (Claude Code, Opus 5.5), laptop. Companion to `REPORT.md` in this folder. "p/" = `PROME/inbox/processed/`. "D:L<n>" = `PROME/DOCKET.tsv` line n.

## 1. Replacement tests run tonight

Script `probe_replacements.py`, raw log `probe_replacements.tsv`, both in this folder. Same call shape as `PROME/reports/2026-11-23_honest-name-test/probe.py`: curl, client string `research-bot/1.0`, redirects followed, 30 s limit, one request per replacement, no retry, no second identity, no key, no account. CME, Quartr and every host on the refusing list were left alone, with the one exception disclosed below.

| Stamp ET | Replacement tested | For | HTTP | Bytes | Reading |
|---|---|---|---|---|---|
| 20:03:34 | Yahoo chart call for `^MOVE` | investing.com (MOVE) | 200 | 1,717 | JSON with symbol ^MOVE: the chart call answers the honest name |
| 20:03:35 | NGA maritime safety API, anti-shipping messages (`msi.nga.mil/api/publications/asam`) | ukmto.org | 503 | 24,406 | An HTML page, not JSON. A 503 means "service unavailable"; whether it is an outage or a refusal is UNKNOWN. Not retried, by rule |
| 20:03:37 | Weather Service gauge feed (`api.water.noaa.gov/nwps/v1/gauges/FTPC1/stageflow`) | NOAA CO-OPS tides | 200 | 1,161,323 | JSON observations issued 2026-12-05 00:30 UTC |
| 20:03:37 | EIA monthly drilling activity page (`eia.gov/dnav/ng/ng_enr_drill_s1_m.htm`) | Baker Hughes rig count | 200 | 12,334 | Page titled "Crude Oil and Natural Gas Drilling Activity"; monthly, so slower than the weekly count |
| 20:03:38 | State Department travel-advisory RSS (`travel.state.gov/_res/rss/TAsTWs.xml`) | iq.usembassy.gov | 200 | 554,673 | Valid RSS |
| 20:05:29 | CFTC public reporting API, legacy futures dataset `6dca-aqww`, yen code 097741 | www.cftc.gov flat file | 200 | 4,701 | JSON; the newest row id `261201097741F` (as-of 2026-12-01), market "JAPANESE YEN - CHICAGO MERCANTILE EXCHANGE" |
| 20:05:29 | ISM Report on Business page (`ismworld.org/.../ism-report-on-business/`) | pmi.spglobal.com (WQ-825 successor) | 200 | 98,431 | HTML page; whether it carries the full composition wording ISHM needs was not read (INFERRED from ISHM's own 12/01 ISM read) |

⚠️ **Disclosure: one request went to a host a desk had already recorded as refusing.** travel.state.gov was not on the list in the brief or in the 11/30 pass, but DEWEY recorded "travel.state.gov 403" for its H-2 visa data page on 11/30 (`p/2026-11-30_from-DEWEY_marco-dr3-labor-scarcity-instruments.md:54`). The researcher learned this from the refusal sweep after the test had run. The one request went to a different file on that host (the advisory RSS) and got HTTP 200. It was not repeated.

**Not tested tonight, and why:** replacements on the same host as a refusal (Federal Register API, OpenFEMA, Cboe History CSVs, WGC rendered page); anything needing a key or token, even one the fleet already holds (FFIEC web service, CourtListener API); SEC EDGAR (needs the declared contact string; not needed for the test); FINRA's short-interest API (PROME tested it once on 11/29, HTTP 200, D:L1237 note); "Will pastes it" and "accept the loss" rows (nothing to test).

## 2. Refusals reported after the 11/30 overnight pass

A read-only reader swept `p/2026-11-30*`, `p/2026-12-0*` and the 11/2x files on 12/04 (keywords 403, refus, blocked, bot challenge, Access Denied, captcha, cloudflare, 429, just a moment) and read the matching passages. Each line below is as the reader reported it, with the reader's file:line; PROME's researcher re-read four of them at the record (DEWEY travel.state.gov, BRENT rig retry, VIOLET's MOVE line in STATUS, the CRWV gate row). The rest are the reader's reading (VERIFIED by the reader, not re-read here).

| Source | Desk | Date | What refused | Anything live | Evidence |
|---|---|---|---|---|---|
| CoreWeave investor news page | LIQUID | 12/03 | 403 | GATE-TERRY-CRWV-AIFIN-01 (live to 12/11): its entry needs the earnings date read from CoreWeave's own site | p/2026-12-03_from-LIQUID_closing-memo-loan-h41-freeze-payrolls.md:15 |
| Bloomberg (direct 403, beyond the paywall) | OSPREY, LIQUID | 12/02, 12/03, 12/04 | 403 | OSP-11 (D:L1037), OSP-10 (D:L1036), OSP-14 (D:L1405); WILL_QUEUE 836 | p/2026-12-04_from-OSPREY_c2-stepdown-grade*:6,:49 |
| www.cftc.gov flat file `deafut.txt` | SAM | 11/30 | Cloudflare bot challenge (it had answered the honest name 11/23 and 11/25) | SAM's yen positioning ledger; INFERRED exposure for GATE-BRENT-COT-35B and GATE-LIQ-076 leg (a) | p/2026-11-30_from-SAM_mof-total-boj-dates.md:24, :68 |
| S&P Global (four addresses) | ISHM; also ZHAO, DEWEY, HANS, KREW, OSPREY | 12/01 to 12/04 | 403 | ISHM R1 resolved CANNOT-FIRE 12/03 (D:L1080); successor is WILL_QUEUE 825 | p/2026-12-01_from-ISHM_pmi-ism-november.md:16, :82 |
| bls.gov | KREW, QUBE, WALTER | 12/02, 12/04 | 403 | none lost: LABOR and MARCO read the BLS API on 12/04; MAR-29 (D:L987) graded HIT | p/2026-12-04_from-MARCO_mar29*:11 |
| Stooq | REGINALD | 12/01 | bot challenge | REGINALD's settled-close grades now rest on one vendor witness | p/2026-12-01_from-REGINALD_D-L1301*:35, :84 |
| IBorrowDesk | TERRY | 12/01 | 403 (offers a paid API) | CRWV borrow cost, context not a leg (INFERRED) | p/2026-12-01_from-TERRY_morning-encode*:29 |
| fldoe.org | CORAL (DAEDALUS sweep) | undated | refuses automation | CORAL enrolment watch VX-CORAL-ENRL-01, no gate | p/2026-12-02_from-DAEDALUS_staleness-sweep-8-rollup.md:34 |
| travel.state.gov (H-2 visa page), flag.dol.gov, SSA, statcan.gc.ca, odesi.ca, RAMQ, broward.org, three tourism boards, Broward and Pinellas appraisers, Nogales city, cityoflaredo.com | DEWEY | 11/30 | 403 or challenge; **one DEWEY sub-agent re-fetched once after a 403 (disclosed by DEWEY)** | none | p/2026-11-30_from-DEWEY_* (dr2, dr3, dr4, dr5, canadian-owner-sales) |
| ukmto.org | HAWK | 11/30 | 403 | FAL-12 (D:L1042) read through relays | p/2026-12-01_from-FALCON_irgc-mine-claim-grade.md:17 |
| enabbaladi.net | HAWK | 12/02 | 403 | none | p/2026-12-02_from-HAWK_eurmil-and-syria-mou-checks.md:14 |
| france24.com, timesofisrael.com (403); freemalaysiatoday.com (challenge); dataportuaria.com, newsminimalist.com (429); gasworld (403) | FALCON, FERT | 12/02 | as stated | none | p/2026-12-02_from-FALCON_evening-glasgow-hodeidah-sweep.md:13, :49 |
| staradvertiser.com, archyde.com (403); japantimes.co.jp (402, a payment page, not counted) | SAM | 12/02 | as stated | none | p/2026-12-02_from-SAM_yen-161*:45 |
| FT, Kyiv Post | OSPREY | 12/02 | paywall or refusal | none | p/2026-12-02_from-OSPREY_evening-brief*:3 |
| qz.com (403) | VULCAN | 12/02 | 403 | none | D:L1237 note 12/02 17:06 |
| Research literature and data sites: SSRN, CORE, HKU, RePEc/CEPR, VoxEU, AAII, MIT DSpace (429), S&P methodology PDF, Washington Times, Business Standard, Star Tribune (429), Invesco API (406) | KREW, QUBE | 12/02 to 12/03 | as stated | none | p/2026-12-02_from-KREW_SET2-delivery.md:16; p/2026-12-02_from-QUBE_SET2*:27 |
| Company and exchange sites: Micron, NVIDIA, Apple, Amazon, Broadcom investor pages; listingcenter.nasdaq.com; ir.nasdaq.com; globenewswire.com; Wells Fargo, U.S. Bank, Regions investor pages; direxion.com; SABIC (406); MultiHousing News; inforuptcy; MLQ | QUBE, KREW, BRENT, CREED, BROCK, VULCAN | 12/02 to 12/03 | challenge or 403 | none | p/2026-12-03_from-QUBE_SET4A*:36; p/2026-12-03_from-KREW_SET5B-5F-delivery.md:36 |
| Others 12/01 to 12/03: blockspace.media, beincrypto, ctol.digital, fourweekmba, Law360, realtor.com, nsa.gov, media.defense.gov, fanniemae.com DUS lender page, Collier County (429, a stated one-per-day limit) | CREED, VULCAN, OTTO, CORAL, CYPHER, DEWEY | 12/01 to 12/03 | as stated | none | per the reader's table; files under p/2026-12-0* |
| Missed by the 11/30 pass: ice.com (ICE Endex settle, HANS 11/23), 8newsnow.com (429, AEOLUS 11/23), wp.mil.pl (challenge, OSPREY 11/20), a bank's own site (WAL, 11/11) | as stated | 11/11 to 11/23 | as stated | none | p/2026-11-23_from-HANS_t07-l3-exit-met-inbox-drain.md:51; others per the reader |

Two lines that are not refusals of this machine's name but belong with the list: OCC and FINRA's file server refused Python's default client and answered curl on 12/02; Will ruled that use under WILL_QUEUE 820 (RULED A, 12/03). Collier County's 429 is a published one-download-per-day limit, met on 12/02 and 12/03 without refusal.

## 3. Counting

- The 11/30 pass counted about 80 refusing publishers (give or take 5) from records through 11/30 01:30 ET.
- The 12/04 sweep added about 55 to 60 addresses (the reader's figure was "about 60"; this note removes those already counted, such as Stooq, NYSCEF, CourtListener and S&P). The combined figure, about 135 to 140, is INFERRED and depends on how sites are grouped.
- A "live" row means something registered rests on the source today (12/04 20:00 ET): a LIVE row in `PROME/GATES.tsv`, a PENDING dated row in `PROME/DOCKET.tsv`, a desk score input or a live card. Rows were checked at those files tonight, except where `REPORT.md` marks INFERRED.
