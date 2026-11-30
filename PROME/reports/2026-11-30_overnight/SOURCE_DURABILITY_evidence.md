# Source durability list: evidence

**Written:** 2026-11-30, started 01:33 ET (from `date`), by a read-only researcher for PROME (Claude Code, Opus 5.5), on Will's approval of PROME's option 11 at 01:08 ET. Companion to `SOURCE_DURABILITY.md` in this folder.
**Method:** repository records only. No network request of any kind was sent; no site was tested; no price was pulled. Every refusal below is as a desk recorded it. "D:L<n>" = `PROME/DOCKET.tsv` physical line n. "processed/" = `PROME/inbox/processed/`. Evidence tags: **VERIFIED** = a dated desk record of the refusal read tonight at the cited line; **RELAYED** = the record quotes another desk or a card; **INFERRED** = drawn from records, not stated in one.

---

## 1. Ranked rows (numbered as on the page; rows 8 and 12 sit together here because both are FFIEC)

### Row 1. S&P Global (pmi.spglobal.com; www.spglobal.com)
- **Refusals:** `processed/2026-11-25_from-ISHM_durables-g17-deere-read.md:60` and `:102` (issuer press-release index HTTP 403, 11/25); `processed/2026-11-29_from-ISHM_catch-up.md:49` (403 again 11/29); `processed/2026-11-29_from-ISHM_sunday-night.md:54`, `:69`; `PROME/reports/2026-11-30_overnight/SOFTBANK_SP_PRIMARY_READ.md:86` (spglobal.com ratings search 403 to `research-bot/1.0`, 06:25 UTC 11/30); `processed/2026-11-23_from-CREED_florida-flood-cre-exposure.md:65` (a CREED helper got 403 from spglobal.com, 11/23). VERIFIED.
- **Dependence:** D:L1080 (ISHM R1 successor, grade at the November S&P final, Tue 12/01 09:45 ET, PENDING); `AGENTS/ISHM/STATUS.md:18` ("missing composition = CANNOT-FIRE"); ISHM 11/29 memo line 54: "if still blocked, R1 is CANNOT-FIRE unless the issuer wording can be read". Ratings text: SoftBank (SAM, SHADE, RED; SOFTBANK report § 7), France (HANS 11/29 GAPS "S&P's own release unread", `processed/2026-11-29_from-HANS_sunday-night.md:65`, refusal not stated there), CARL ("S&P and Moody's rating pages unread", `processed/2026-11-29_from-CARL_sunday-night.md:83`, refusal not stated).
- **Substitute today:** secondary press for the headline number (flash 54.5 SECONDARY, ISHM 11/25 line 60). No substitute for the issuer's composition wording, which R1 needs.
- **Count:** 4 dated refusals 11/23–11/30, 5 desks touched (ISHM, SAM, SHADE, RED, CREED; HANS and CARL unread without a stated refusal).

### Row 2. CME Group (cmegroup.com)
- **Refusals:** `memory/auto/reference_cme_site_blocks_this_box_ip.md` (403 "This IP address is blocked due to suspected web scraping"; first explicit wording 9/24; hard block about 10/26–10/28); `AGENTS/DAEDALUS/runs/2026-11-29_SUNDAY_NIGHT.md:49-66` (trace table, at least nine desks, VERIFIED 9/24 at `AGENTS/HENRY/reports/2026-09-24_F1-basis-named.md:23`); `AGENTS/MIDAS/sources/SOURCES.md:69`. Will's written promise 2026-11-29 15:13 ET: no automated access to cmegroup.com, block or no block (memory file; D:L1324). CME's reply 11/29 17:43 ET pointed to CME DataMine, no price, nothing on the block (D:L1324). VERIFIED.
- **Dependence:** MIDAS gold score M1 and the $3,317 kill line: WILL_QUEUE 763 RULED B (`PROME/WILL_QUEUE.md:80`, the rule's source becomes the vendor's daily close for December gold, "carried as a copy and not as an exchange record") and 770 RULED A (`:73`, "the two sources may share one data feed, so this is weaker proof"). BRENT settles labelled EST vendor (`processed/2026-11-27_from-BRENT_brt33-failed-and-the-roll-artifact.md:48`; `processed/2026-11-27_from-BRENT_ras-tanura-somo-barrels-and-opec-readiness.md:82`); HENRY FedWatch unread (`processed/2026-11-25_from-HENRY_pce-split-hedging-and-cards.md:87`); LABOR market consensus unread because the search hits were CME-hosted (`processed/2026-11-29_from-LABOR_sunday-night.md:45`, `:77`); MIDAS GCZ26 last-trade date unconfirmed (`processed/2026-11-29_from-MIDAS_WQ763-encoded.md:14`).
- **Substitute today:** vendor daily close (Yahoo, through the FORGE price tool) labelled a copy; wire-reported settles labelled EST; a broker record. The vendor path is the WILL_QUEUE 774 question (special row).
- **Count:** at least nine desks (DAEDALUS trace); refusals on record 9/09 to 10/28; never requested since 11/29 by promise.

### Row 3. Investing.com (www.investing.com), the MOVE bond-volatility index
- **Refusals:** `PROME/reports/2026-11-23_honest-name-test/probe.tsv` row `www.investing.com ... REFUSED 403 ... 14:01:00` (11/23, `research-bot/1.0`); `REPORT.md:80` ("403, also 11/20"). VERIFIED.
- **Dependence:** `AGENTS/VIOLET/STATUS.md:28` (MOVE 95.30 [11/27], "investing.com primary, yfinance agrees"); `:60` (Rates vol score 5, "MOVE 95.30 [11/27], F1 line 72.41 breached by 23").
- **What the record shows about current reads (facts only):** `AGENTS/VIOLET/scripts/move.py:65-66` requests `https://www.investing.com/indices/ice-bofaml-move-historical-data` with a `Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 ...` client string; `processed/2026-11-23_from-VIOLET_L1229-close-read.md:22` says `move.py` was not switched ("refused in your test"); `AGENTS/VIOLET/workbook/MOVE.tsv:101-102` carry 2026-11-25 97.54 and 2026-11-27 95.30 with source "investing.com", committed 1acf4452c4 (2026-11-25 10:19 ET) and 991105cb56 (2026-11-29 22:52 ET). Both reads post-date the 11/23 refusal of the plain name. Whether those runs sent the browser string is INFERRED from the script; no run log was read.
- **Substitute today:** Yahoo `^MOVE`, which the desk calls unreliable alone (froze at 70.88 for 17 sessions in July; `move.py:7`, `:165`).
- **Replacement on record:** none free and official found (`REPORT.md:80`).

### Row 4. Fannie Mae (www.fanniemae.com; capitalmarkets.fanniemae.com)
- **Refusals:** `processed/2026-11-23_from-HOMER_florida-flood-home-values.md:110` ("fanniemae.com PDFs refused (403)", 11/23); `processed/2026-11-24_from-HOMER_full-data-refresh.md:14` ("Fannie Oct (403)", 11/24); `processed/2026-11-23_from-CREED_florida-flood-cre-exposure.md:65` (helper 403, 11/23). Also D:L1237 note of 11/24 ("fanniemae.com 403 to HOMER"). VERIFIED.
- **Dependence:** `PROME/GATES.tsv` GATE-HOMER-THESIS-KILL, leg C2 GSE: max(Freddie MF DQ, Fannie MF SERIOUS DQ) < 0.50% on 3 consecutive prints (kill-deciding); `AGENTS/HOMER/STATUS.md:39` (Fannie MF serious DQ 0.65% Oct, "Monthly Summary, PDF from Will 11/24").
- **Substitute today:** Will downloaded the Monthly Summary PDF by hand on 11/24.

### Row 5. Cboe delayed-quote service (cdn.cboe.com/api/global/delayed_quotes)
- **Refusals:** `processed/2026-11-20_from-HENRY_h4-applied-audit-rows-graded-red-line-map.md:5` (Cloudflare block page, 307 then 403, first seen 11:34 ET 11/20); `processed/2026-11-23_from-VIOLET_L1229-close-read.md:18` (`_VIX.json` 403 to `research-bot/1.0`, 16:12 ET 11/23); `processed/2026-11-24_from-HENRY_drain-and-closeout.md:14`, `:26` (403 under both client strings, 23:37 ET 11/24); `AGENTS/DAEDALUS/runs/2026-11-29_SUNDAY_NIGHT.md:70` (VERIFIED at `AGENTS/HENRY/research/2026-11-20_map/MAP.md:7`). VERIFIED.
- **Dependence:** `AGENTS/HENRY/STATUS.md:27` (gamma map last published 11/19), `:39` (vol regime inputs: "the delayed-quote JSON still refused"); HENRY's rules carry the dealer-gamma regime every session (`processed/2026-11-23_from-HENRY_hen64-graded-red-line-confirmed-monday-read.md:20`); VIOLET `implied_corr.py` loses Cboe's live COR quote (VIOLET 11/23 line 22).
- **Calls after the refusal:** HENRY disclosed two default-path calls on 11/21 (`processed/2026-11-21_from-HENRY_late-close-read-red-line-fired-hen64-hen65.md:18`); DAEDALUS reader: HENRY's `gamma_flip.py` and VIOLET's scripts kept calling the endpoint after 11/20 (run file `:70`, "per reader; not re-checked"). HENRY built `--source vendor` 11/23 with default `auto` (11/23 memo line 14).
- **Substitute today:** vendor option chain through the yfinance library (`gamma_flip.py --source vendor`), described by HENRY as a free-tier proxy. The 11/23 plain-client test of that library failed every option call (0 of 6; `REPORT.md:106-109`).
- **Not affected:** Cboe History CSVs answer (table (a)); VIO-PRED-11 (D:L1228) resolves there.

### Row 6. UKMTO and JMIC maritime notices (ukmto.org); CENTCOM releases (centcom.mil)
- **Refusals:** `processed/2026-11-21_from-FALCON_card002-bahrain-industrial-hit-graded.md:35` ("UKMTO (403, standing)"); `processed/2026-11-25_from-FALCON_red-sea-followup-jazan-hit.md:22`; `processed/2026-11-25_from-FALCON_red-sea-hodeidah-saudi-ports.md:46`, `:100`; `processed/2026-11-27_from-FALCON_ras-tanura-still-one-report.md:22` (UKMTO 403 standing; centcom.mil refused WALTER); `processed/2026-11-29_from-FALCON_sunday-night.md:67`; `processed/2026-11-29_from-HAWK_sunday-night.md:71` ("ukmto.org/JMIC 403 (WALTER)"). centcom.mil: `AGENTS/FALCON/SOURCES.md:152` ("still 403s from this box (documented since 9/1)"). VERIFIED.
- **Dependence:** GATE-FALCON-001 leg 1 letter ("UKMTO/Ambrey/JMIC-confirmed ... attack", FIRED 7/23, so no grade waits on it today); D:L1042 FAL-12 (12/31; sources "IMO table plus UKMTO, JMIC, NAVAREA IX, CENTCOM, flag state"); FALCON ship-loss census (`AGENTS/FALCON/STATUS.md:13`, `:77`, `:87`); HAWK war-risk. D:L1267 FAL-13 does NOT name UKMTO (checked).
- **Substitute today:** wire and press quotations of UKMTO notices, WALTER card images, network live blogs, globalsecurity.org mirror of CENTCOM (`FALCON/SOURCES.md:137`).
- **Count:** at least 5 dated refusals 11/21–11/29, 3 desks (FALCON, HAWK, WALTER).

### Row 7. Mortgage Bankers Association (mba.org)
- **Refusals:** `processed/2026-11-20_from-HOMER_thesis-formal-grade-L545.md:26`, `:50` ("mba.org 403, site-wide", 11/20); `processed/2026-11-25_from-HOMER_A1-cure-half-and-thesis-adopted.md:14`; `AGENTS/HOMER/STATUS.md:29`, `:101` ("MBA NDS primary 403-gated site-wide"); idea row `PROME/ideas/list.tsv:109`. VERIFIED.
- **Dependence:** GATE-HOMER-THESIS-KILL amplifier A1 (graded, not kill-deciding; state cell: "read on a verbatim mirror, mba.org refused; the cure YoY conjunct has no reading, WQ-700"); HOMER FHA delinquency row (orange, STATUS:29); MBA weekly applications (STATUS:56, "two secondary copies agree"); HOM-02 resolved MISSED on a mirror 11/20.
- **Substitute today:** CalculatedRisk verbatim mirror; secondary tier.

### Row 8. FFIEC call-report website (ffiec.gov, CDR web pages)
- **Refusals:** `processed/2026-11-25_from-REGINALD_D-L1291-banks-lending-to-nonbank-mortgage-companies.md:31` ("ffiec.gov 403"); `processed/2026-11-29_from-DEWEY_sunday-night.md:88`, `:94` (CAPTCHA). VERIFIED.
- **Dependence:** D:L1052 REG-35 (2027-03-01; "Valley Call Report ... FFIEC CDR"); FLG Q4 Call Report pull before 2027-01-31 (D:L1286).
- **Official interface on record:** FFIEC CDR Public Web Service, token-based: `AGENTS/FLG/scripts/ffiec_pull.py:14` (`https://ffieccdr.azure-api.us/public/RetrieveFacsimile`); `AGENTS/FLG/inbox/processed/2026-11-01_from-PROME_ffiec-token-renewed-expiry-2027-01-31.md:5` (Will generated a PWS token; expiry 2027-01-31); D:L1286 (renew before the Q4 pull). Whether it serves REGINALD's RC-C Memo fields: untested tonight.
- **Substitute today:** FDIC-hosted instructions and FDIC data fields (DEWEY 11/29 line 88).

### Row 12. FFIEC National Information Center (FR Y-9C, FR Y-15)
- **Refusals:** `processed/2026-11-27_from-GIBBS_united-fidelity-leg6.md:32` ("FR Y-9C unreachable (CAPTCHA)"); `processed/2026-11-29_from-GIBBS_fix-now.md:40` ("FFIEC NIC site blocks automation with a CAPTCHA ... standing route block ... Will hand-fetch ask has stood since 11/16 ... Next use is the re-cut around 2027-02-14"). VERIFIED.
- **Dependence:** GIBBS perimeter re-cut (no dated prediction found).

### Row 9. Federal Register website (www.federalregister.gov)
- **Refusals:** `processed/2026-11-25_from-ZHAO_section-301-china-read.md:91` ("federalregister.gov unblock page, govinfo 502"); `processed/2026-11-29_from-REGINALD_sunday-night.md:51`, `:57` (full-text endpoint "High endpoint volume; temporarily deactivated"). VERIFIED.
- **Dependence:** D:L1050 CORAL-04 (12/31; "Federal Register"); D:L1275 CARL (Federal Register text of the Section 301 proposal, 12/01); ZHAO China forced-labor rate INFERRED 12.5%.
- **Official interface on record:** CORAL read "FR API, published since 11/20: none" on 11/25 (`processed/2026-11-25_from-CORAL_declaration-confirmed-and-flood-watch.md:28`).

### Row 10. FEMA (fema.gov; DisasterAssistance.gov)
- **Refusals:** `processed/2026-11-24_from-CORAL_florida-declaration-L1244.md:96` ("Access Denied", curl, 04:2xZ 11/25); `processed/2026-11-25_from-CORAL_declaration-confirmed-and-flood-watch.md:73-74` (Akamai Access Denied to `curl/8.5.0` and to `research-bot/1.0`); `processed/2026-11-29_from-AEOLUS_sunday-night.md:59`; `FUNDING_LAPSE_1211_PRIMARY_READ.md:157` (403 Akamai, 11/30). VERIFIED.
- **Dependence:** CORAL Florida flood work (declarations, cost share, NFIP lapse wording, `FUNDING_LAPSE_1211_PRIMARY_READ.md:44` "CANNOT TELL at the primary"); D:L784 CORAL FEMA cost-shift commission (12/04).
- **Official interface in use:** OpenFEMA (AEOLUS 11/29 line 59; CORAL 11/24 line 25).

### Row 11. Bloomberg (bloomberg.com)
- **Refusals:** `SOFTBANK_SP_PRIMARY_READ.md:87` ("403 to WALTER on 11/27, per card -012"), RELAYED; paywall: `processed/2026-11-27_from-OSPREY_L914-L1057-C3-killed-C1-not-met.md:64` ("Bloomberg 4-wk after 11/8 not found (paywalled; asked BRENT)"); `processed/2026-11-24_from-LIQUID_D-L1252-issuance-freeze-read.md:23`, `:54`. VERIFIED (paywall) / RELAYED (403).
- **Dependence:** D:L1037 OSP-11 (12/18; "a Bloomberg 4-week crude print below 3.50"); D:L1036 OSP-10 (12/31; "EA Analytics via Bloomberg, Kpler fallback", Kpler paid per FALCON 11/27 line 22); D:L1065, D:L1066 RED-31, RED-30 list Bloomberg among five or six outlets (not dependent).
- **Substitute today:** free relays and syndication (Yahoo republication in the SoftBank read).

### Row 13. NOAA tide service (CO-OPS)
- **Refusal:** `processed/2026-11-24_from-AEOLUS_california-tides-D-L1248.md:19`, `:72` (HTTP 403 from about 23:27 ET 11/24 after AEOLUS's own scan of about 300 requests in a few minutes; rate limit or block UNKNOWN per D:L1237 note). VERIFIED.
- **Dependence:** `AGENTS/AEOLUS/STATUS.md:90` item 18 (mid-December West Coast residual, "CO-OPS 12/1–15", by 12/22).
- **Substitute today:** Weather Service gauge feed NWPS (`api.water.noaa.gov`), matched NOAA to 0.01 ft at four California gauges (same memo line 19).

### Row 14. Bureau of Labor Statistics website (bls.gov)
- **Refusals:** `processed/2026-11-21_from-CARL_V14-red-line-graded-michigan-final-WQ715-answer.md:61` ("bls.gov 403s from this box"); `processed/2026-11-25_from-CARL_l860-crl32-leg1-grade.md:49` (same, used FRED's release calendar instead); idea row `list.tsv:109` (11/20). Then `FUNDING_LAPSE_1211_PRIMARY_READ.md:161` ("bls.gov answered HTTP 200 to a plain client this time", 11/30). VERIFIED; intermittent.
- **Dependence:** D:L987 MAR-29 (12/04; BLS series LNU01073395); LABOR's JOLTS (12/01), claims, NFP (12/04) grades (LABOR 11/29 lines 56-62).
- **Official interface (common knowledge):** BLS Public Data API; FRED mirrors BLS series (CARL already uses FRED's API for the calendar). Untested tonight.

### Row 18. Baker Hughes rig count (rigcount.bakerhughes.com)
- **Refusals:** `processed/2026-11-20_from-BRENT_friday-routine-flags.md:6` ("primary still 403-blocked", 11/20); `probe.tsv` (403 "Access Denied" 14:00:40 11/23); `processed/2026-11-27_from-BRENT_friday-routine-flags.md:7` ("still 403-blocked, as usual", 11/27). VERIFIED.
- **Dependence:** none live: BRT-26 resolved 9/25 and the rig line is retired, record-only (11/20 flags line 6; `AGENTS/BRENT/STATUS.md:37`).
- **Substitute today:** Newsquawk, Trading Economics, EnergyNow (two converging secondaries); on 11/27 none had indexed the week, so that print is NOT FOUND. Proposed replacement on record: EIA's monthly rig series, untested (`REPORT.md:79`).
- **Code fact (see section 6):** `AGENTS/BRENT/scripts/instrument_check.py:664` retries a failed rig-listing request with a fuller browser header set.

### Row 17. New York State courts (NYSCEF, iapps.courts.state.ny.us)
- **Refusal:** `processed/2026-11-29_from-FLG_fix-now.md:11`, `:75` (HTTP 403, Cloudflare "Just a moment...", 14:10 ET 11/29); `processed/2026-11-29_from-FLG_sunday-night.md:83`. VERIFIED.
- **Dependence:** FLG trigger T-12 (graded from press under WQ-477; re-dated 2027-01-08; `FLG fix-now:43`).
- **Substitute today:** press reports; exact wording and notice-of-entry date unknown.

### Row 15. ICE investor site (ir.theice.com)
- **Refusal:** `processed/2026-11-24_from-HOMER_predictions-A1-draft-corrections.md:16` ("issuer page 404, September 200; ir.theice.com 403, unread"). VERIFIED.
- **Dependence:** D:L1261 HOM-07, D:L1262 HOM-08 (12/15; ICE October First Look); GATE-HOMER-THESIS-KILL leg C1 (ICE foreclosure sales, kill-deciding); `AGENTS/HOMER/STATUS.md:120`.
- **Substitute today:** ICE's own First Look page answered 200 for September; the October 404 meant not yet published (same line). INFERRED that the resolving page is not the refusing one.

### Row 16. World Gold Council data download (gold.org Excel)
- **Refusal:** `AGENTS/MIDAS/sources/SOURCES.md:19` ("Old automated Excel 403 wall survives, rendered page accessible"); `processed/2026-11-30_from-MIDAS_key-file-sweep.md:35`. Date of the refusal not in these lines. RELAYED (undated).
- **Dependence:** D:L822 (12/04; WGC October central-bank net purchases, ≥ 50 t supports, < 25 t weakens).
- **Substitute today:** the rendered WGC page (same publisher).

### Row 19. Spain's Interior Ministry (interior.gob.es; infoelectoral.interior.gob.es)
- **Refusal:** `processed/2026-11-29_from-HANS_sunday-night.md:53`, `:65` (HTTP 403 to a plain client, 11/29). VERIFIED.
- **Dependence:** no registered forecast found; HANS's Spain–Germany band reads the ECB monthly (`AGENTS/HANS/STATUS.md:64`).
- **Substitute today:** Publico's 99.8% table; the final count starts 12/04.

### Row 20. US Embassy Baghdad alerts (iq.usembassy.gov)
- **Refusal:** `probe.tsv` (403, 14:00:38 11/23); `REPORT.md:78` ("403, also 11/20"). VERIFIED.
- **Dependence:** FALCON `baghdad_watch.py` (automatic watch; no gate); `processed/2026-11-25_from-FALCON_closeout-red-sea-wake.md:7` (not switched; waits for the 12/07 list).
- **Proposed replacement on record:** travel.state.gov advisory feed, untested (`REPORT.md:78`).

### Row 21. Artemis catastrophe-bond page (www.artemis.bm)
- **Refusals:** `processed/2026-11-23_from-AEOLUS_stale-KB-rows-reviewed.md:7` (bot challenge to curl's default name, 16:05 ET 11/23); `probe_2026-11-26_recipes.tsv` (403 "Just a moment...", 22:26:22 11/26, `research-bot/1.0`); `AGENTS/AEOLUS/hurricane/SOURCES.md:106`. VERIFIED.
- **Dependence:** search instrument for AEO-03, not its resolver (the 1/1 rate-on-line print); last read 4.57% [9/25].

### Row 22. CourtListener docket web page
- **Refusal:** `processed/2026-11-26_from-DEWEY_L517-plaza-docket-recheck.md:9` (HTTP 403 to `research-bot/1.0`, 11/26). VERIFIED.
- **Official interface on record:** CourtListener API with a token; the laptop copy of the token is WILL_QUEUE 687, Will's hands (`PROME/WILL_QUEUE.md:60`). The public feed works without a token (DEWEY line 9).

### Row 23. Russian state sites (mid.ru, tass.ru, mil.ru; the Warsaw embassy site)
- **Refusals:** `processed/2026-11-20_from-YURI_poland-embassies-yur007.md:36` ("mid.ru, tass.ru and the Warsaw embassy site refused or challenged; mil.ru timeout"); `processed/2026-11-27_from-YURI_catch-up-and-1128-rows.md:49`; `processed/2026-11-20_from-HAWK_poland-missiles-grade-c8.md:33`. VERIFIED.
- **Dependence:** YURI's statement nulls rest on a PARTIAL perimeter; no registered forecast found that needs these sites by name.
- **Substitute today:** Kremlin, Defence Ministry, Foreign Ministry and Zakharova Telegram channels; TASS and RIA posts as read elsewhere (YURI 11/20 line 5).

### Row 24. Grouped: other refusals with no live gate, card, forecast or score on record
Each is a dated desk record read tonight (VERIFIED unless marked):
- County and court records (Florida and elsewhere): www.bcpao.us Cloudflare challenge 11/23 (`processed/2026-11-23_from-DEWEY_flood-parcels-to-lenders-example.md:36`); Seminole clerk Cloudflare, Marion clerk login and reCAPTCHA, Volusia terms (`processed/2026-11-26_from-DEWEY_thanksgiving-assignment-return.md:19`); Collier clerk Cloudflare (`processed/2026-11-28_from-DEWEY_ufb-county-records-equity-and-loans.md:71`); San Diego County Recorder 403 10/12 (`processed/2026-11-29_from-OZK_fix-now.md:23`); omniagentsolutions.com (Car-Mart claims agent) 403 (`processed/2026-11-27_from-OTTO_catch-up-crmt-chapter-11-chu-ruling.md:39`); EMMA 403 (`processed/2026-11-23_from-CORAL_followup-corrections-and-association-example.md:27`, `processed/2026-11-28_from-DEWEY_sponsor-creditors.md:38`); Ginnie Mae issuer list reCAPTCHA (same DEWEY 11/28 line 38); floridaelectionwatch.gov Cloudflare 11/17 (`processed/2026-11-25_from-CORAL_declaration-confirmed-and-flood-watch.md:72`); MIAMI REALTORS 403 (`processed/2026-11-23_from-CORAL_florida-flood-sweep-and-L1204.md:83`); Tennessee WARN site refused 10/21, final (`processed/2026-11-29_from-LABOR_fix-now.md:18`).
- Company and investor-relations sites: Oracle IR 403/Cloudflare (`processed/2026-11-20_from-TERRY_L831-L929-tape-read-JT-inbox.md:9`; the card lapsed 11/20); iren.gcs-web.com 403 to the WebFetch tool's string (`processed/2026-11-25_from-BROCK_private-credit-managers-read.md:72-75`); UniCredit IR 403 (`processed/2026-11-29_from-HANS_sunday-night.md:35`; HNS-09 graded HIT without it); Nornickel 403 (`processed/2026-11-30_from-MIDAS_key-file-sweep.md:31`); sap.com Trust Center 403 (`processed/2026-11-27_from-CYPHER_sap-dwp-lloyds-catch-up.md:44`); Hapag-Lloyd 403 (`AGENTS/AEOLUS/water/SOURCES.md:346`, undated).
- Official and quasi-official: ccdi.gov.cn CAPTCHA 11/25 (`processed/2026-11-25_from-ZHAO_section-301-china-read.md:58`); EUR-Lex robot challenge (`processed/2026-11-29_from-HAWK_fix-now.md:21`; `AGENTS/HAWK/SOURCES.md:123`); NAIC 403 (`processed/2026-11-29_from-SHADE_fix-now.md:43`; `AGENTS/AEOLUS/wildfire/SOURCES.md:71`); USDA agency calendar 403 11/25 (`processed/2026-11-25_from-FERT_L844-ERS-not-firing-G5-no-new-print.md:12`); congress.gov listing pages and crsreports.congress.gov Cloudflare 403 11/30 (`FUNDING_LAPSE_1211_PRIMARY_READ.md:156`, `:158`); af.mil 403 (CYPHER 11/27 line 44); mass.gov and msufcu.org 403 (`processed/2026-11-29_from-CYPHER_fix-now.md:39`); Maine AG viewer 403 to the fetch tool (`processed/2026-11-26_from-CYPHER_due-rows-and-inbox-drain.md:11`); Polish Operational Command CAPTCHA and Nacionale 403 (HAWK 11/20 line 33); admin.ch 403 to curl (`AEOLUS/water/SOURCES.md:346`, undated); Taiwan MOEA newsletter 403 (`AGENTS/HAWK/SOURCES.md:139`, undated); Baltic Exchange challenge (`AGENTS/OSPREY/SOURCES.md:129`, undated; its AWRP watch was discharged 9/19, `OSPREY/STATUS.md:94`); LBMA 403 and Stooq challenge 11/29 (`processed/2026-11-29_from-MIDAS_fix-now.md:37`, `:75`); Swiss Re 403 on two attempts (`AGENTS/AEOLUS/hurricane/SOURCES.md:136`, undated).
- Press and trade press: reuters.com refused the fetch tool (CYPHER 11/27 lines 12, 17, 44); cnn.com HTTP 451 (`processed/2026-11-23_from-VULCAN_nvda-gap-cause-huang-reinstated.md:51`; FALCON 11/25 line 46; FALCON 11/27 line 22); seekingalpha.com 403 (`processed/2026-11-24_from-LIQUID_D-L1252-issuance-freeze-read.md:57`); businesswire.com 403 (CREED 11/23 line 65; `processed/2026-11-26_from-GIBBS_inbox-drain.md:84`); connectcre.com, therealdeal.com, crenews.com, chicagobusiness.com 403 (`processed/2026-11-30_from-CREED_T-04-fire-and-catch-up.md:22`); Seatrade 403 (FALCON 11/25 line 22; `processed/2026-11-29_from-CRUISE_catch-up.md:13`); Saudi Gazette 403, IranWire 403, Bahrain News Agency HTTP 402 (FALCON 11/21 line 35); qz.com 403 (FALCON 11/27 line 22); bleepingcomputer.com 403 and The Verge (fetch tool) (CYPHER 11/27 line 44, 11/26 line 50); cbonds 403 and Fitch "closed to this client" (`processed/2026-11-25_from-LIQUID_D-L1290-partA-servicer-bonds.md:26`; `processed/2026-11-25_from-HOMER_three-open-items-answer.md:8`); Morningstar 403 (`processed/2026-11-26_from-HANS_inbox-drain.md:67`); pslc.org 403, fich.unl.edu.ar bot page (`processed/2026-11-23_from-AEOLUS_two-price-levels-for-will.md:14`).
- Paywalls (not counted as automation refusals): The Information (VULCAN 11/25 line 15); Bloomberg/LCD, Octus, IFR weekly HY totals (LIQUID 11/24 lines 54, 57, 104); Guggenheim post (`processed/2026-11-29_from-SHADE_fix-now.md:20`); Argus, LMA JWC (`processed/2026-11-27_from-HAWK_C3-limb2-grade-and-drain.md:56`); Kpler, Vortexa, LSEG (paid; FALCON 11/27 line 22).

### Count of refusing addresses
Counted by publisher (a site and its own subdomains once; a timeout, a paywall, a 402 payment page or a terms bar is not counted).
- **Rows 1–23: 26 publishers.** S&P Global, CME, Investing.com, Fannie Mae, Cboe (one endpoint), UKMTO, CENTCOM, MBA, FFIEC (rows 8 and 12 once), Federal Register, FEMA, DisasterAssistance.gov, Bloomberg, NOAA CO-OPS, bls.gov, Baker Hughes, NY courts, ICE IR, WGC download, Spain Interior, iq.usembassy.gov, artemis.bm, CourtListener web page, mid.ru, tass.ru, Russian embassy Warsaw site (mil.ru excluded: a timeout).
- **Row 24: 54 publishers.** County and court 11 (bcpao.us, Seminole clerk, Marion clerk, Collier clerk, San Diego Recorder, omniagentsolutions.com, EMMA, Ginnie Mae, floridaelectionwatch.gov, MIAMI REALTORS, Tennessee WARN; Volusia excluded, terms); company and IR 6; official and quasi-official 18 (ccdi.gov.cn, EUR-Lex, NAIC, USDA calendar, congress.gov, crsreports, af.mil, mass.gov, msufcu.org, Maine AG, Polish Operational Command, Nacionale, admin.ch, Taiwan MOEA, Baltic Exchange, LBMA, Stooq, Swiss Re); press 19 (reuters.com, cnn.com, seekingalpha.com, businesswire.com, connectcre.com, therealdeal.com, crenews.com, chicagobusiness.com, Seatrade, Saudi Gazette, IranWire, qz.com, bleepingcomputer.com, The Verge, cbonds, Fitch, Morningstar, pslc.org, fich.unl.edu.ar; Bahrain News Agency's 402 excluded).
- **Total about 80**, most dated 11/17 to 11/30; CME (9/24) and CENTCOM (9/1) older; seven undated registry notes. Four of the 80 (reuters.com, The Verge, Maine AG, iren.gcs-web.com) are recorded as refusing the WebFetch tool's own client, with no plain-client request on record. The figure depends on grouping (INFERRED, about ±5); it covers memos 11/20–11/30 that matched the keyword grep and the desk registries named in the brief, not every desk file.

---

## 2. Live gates, cards, forecasts and scores that lean on rows 1–23

| Kind | Item (owner) | Source row | Ungradeable without it? |
|---|---|---|---|
| LIVE gate, open leg | GATE-HOMER-THESIS-KILL C2 GSE leg (HOMER) | 4 Fannie Mae | Yes, unless Will supplies the monthly PDF (he did 11/24) |
| LIVE gate, open leg | GATE-HOMER-THESIS-KILL C1 leg (HOMER) | 15 ICE IR | No: ICE's own First Look page answered (September) |
| LIVE gate, amplifier | GATE-HOMER-THESIS-KILL A1 (HOMER) | 7 MBA | Partly: mirror carries the level; the cure conjunct has no reading |
| LIVE gate, fired leg | GATE-FALCON-001 leg 1 (FALCON) | 6 UKMTO | No grade waits: leg fired 7/23 |
| Dated grade row | D:L1080 ISHM R1, Tue 12/01 (ISHM) | 1 S&P Global | Yes: CANNOT-FIRE without the issuer's wording |
| Forecast | D:L1042 FAL-12, 12/31 (FALCON) | 6 UKMTO/CENTCOM | No: dated search over several authorities |
| Forecast | D:L1050 CORAL-04, 12/31 (CORAL) | 9 Federal Register | No: FR API answered 11/25 |
| Forecast | D:L1052 REG-35, 2027-03-01 (REGINALD) | 8 FFIEC | No if the CDR web service serves it (untested) |
| Forecast | D:L1261 HOM-07, D:L1262 HOM-08, 12/15 (HOMER) | 15 ICE IR | INFERRED no |
| Forecast | D:L1036 OSP-10, D:L1037 OSP-11 (OSPREY) | 11 Bloomberg | OSP-11 yes if no free relay appears |
| Forecast | D:L987 MAR-29, 12/04 (MARCO) | 14 bls.gov | No: FRED and the BLS API exist |
| Dated grade row | D:L822 WGC October purchases, 12/04 (MIDAS) | 16 WGC | No: rendered page |
| Desk score | MIDAS M1 gold score and $3,317 kill line | 2 CME | Graded on a vendor copy (WQ-763 B, WQ-770 A) |
| Desk score | VIOLET rates-vol score (5) | 3 Investing.com | Only fallback is unreliable alone |
| Desk score input | HENRY dealer-gamma regime | 5 Cboe delayed quotes | Vendor proxy |
| Desk score row | HOMER FHA delinquency row; GSE row | 7 MBA; 4 Fannie | Mirror; Will's hand copy |
| Trade card | none of TERRY's live cards (CRWV ×1 approved NOT-FIRED to 12/11; HYG approved, window to 12/04) leans on a refusing source | — | They lean on FRED, DTCC and Yahoo, none refused. The CRWV card's "earnings date read from its IR first": no record either way (UNKNOWN) |

Totals: **1 live gate with open legs** (HOMER's kill rail, three legs touched) plus 1 live gate whose touched leg already fired (FALCON); **10 dated forecast or grade rows** (L1080, L1042, L1050, L1052, L1261, L1262, L1036, L1037, L987, L822); **5 desk score inputs**; **0 live trade cards**. Sources: `PROME/GATES.tsv` (LIVE rows read 01:45 ET), `PROME/DOCKET.tsv` (113 PENDING "PREDICTION RESOLUTION" rows keyword-scanned, candidates read whole), `AGENTS/TERRY/CARD_LEDGER.tsv`, `AGENTS/TERRY/STATUS.md:6-7`.

---

## 3. Special row: Yahoo (query1.finance.yahoo.com) through the yfinance library

- **WILL_QUEUE 774** (`PROME/WILL_QUEUE.md:56`), UNRULED, registered 2026-11-30 00:22 ET; options A, B, C; the row's recommendation column reads **A**.
- **Library fact:** yfinance 1.4.1 session `curl_cffi Session(impersonate="chrome")` at `.venv/lib/python3.12/site-packages/yfinance/_http.py:61` (as read by MIDAS and PROME; not re-read tonight).
- **Plain-name tests on record:** 11/23 one chart call 200 (`probe.tsv` last row); 11/23 same window: first history call, company-info call and both option calls "Too Many Requests" (`REPORT.md:72`); 11/23 slow retry, one call per 90 s: 7 of 8 failed, company info and options 0 of 6, history 1 of 3 (`REPORT.md:94-111`, "Inferred, not proven: this is a refusal of the honest client on Yahoo's cookie-based calls, reported as a rate limit"); 11/30 00:12 ET MIDAS one chart call to `GCG27.CMX` HTTP 200 (`processed/2026-11-30_from-MIDAS_key-file-sweep.md:29`).
- **Dependence:** every live price under root rule #4 through `FORGE/tools/market-data/fetch.py` and the dashboard; MIDAS gold instruments (WQ-763 B, WQ-770 A); TERRY CRWV card's $48.00 close leg and HYG close leg (GATES rows 32-33, read through vendor screens); HEN-65 vendor fallback (D:L1227); HENRY vendor option chain (row 5's substitute); VIOLET `^MOVE` cross-check (row 3's substitute); BRENT vendor bars labelled EST (row 2's substitute).

---

## 4. Table (a) evidence: not blocks, or failing for another reason

| Source | What happened | Artifact |
|---|---|---|
| PJM Data Miner 2 (price and outage feed) | HTTP 401 to the fleet's key since 14:12 ET 11/16; cause (key or PJM's side) not established | `PROME/WILL_QUEUE.md:59`; D:L867 (WATT-13 due 12/02, resolver DM2 forced outages); D:L1161; `processed/2026-11-29_from-WATT_sunday-night.md:7`, `:74` |
| Trepp (www.trepp.com) | The WebFetch tool cannot fetch it; plain `research-bot/1.0` 200 | `processed/2026-11-23_from-CREED_florida-flood-cre-exposure.md:65`; `probe.tsv` (200, 14:01:20 11/23); `processed/2026-11-30_from-CREED_T-04-fire-and-catch-up.md:22`. Dependence: D:L953 PRED-CREED-014, D:L980 HOM-05, CREED-T-04 fired 11/30 |
| Cboe History CSVs | 307 redirect to cdn-api.cboe.com, then 200; mistaken for a block in HENRY's STATUS 11/20–11/29 | `processed/2026-11-29_from-HENRY_sunday-night.md:34`; `processed/2026-11-29_from-VIOLET_sunday-night.md:51`; `processed/2026-11-21_from-VIOLET_L1031-pred08-confirmed-vix30-high-vol.md:7` |
| GIE storage API (agsi.gie.eu) | "Invalid or missing API key": a missing key, not a refusal; works with the fleet's key | D:L1237 notes of 11/25 and 11/26 |
| EIA weekly files (ir.eia.gov) | 403 "outside of a release window" before 10:30 ET: an embargo page | `processed/2026-11-25_from-BRENT_l1224-eia-and-gulf-read.md:34` |
| Nasdaq API (api.nasdaq.com) | No answer within 20–30 s (11/20, 11/23, 11/27); not a refusal message | `REPORT.md:81`; D:L1237 (OZK 11/27). OZK now reads FINRA's own API (200, 11/29) |
| Reuters RSS (feeds.reuters.com) | Host does not answer; feed dead | `REPORT.md:82` |
| US Labor Department (dol.gov) | WALTER card reported 403 11/25; LABOR got 200 with `research-bot/1.0` the same morning | `processed/2026-11-25_from-LABOR_claims-and-wq723-edit.md:7` |
| SEC (www.sec.gov) | Refuses a client without the declared contact string SEC requires; supplying it is compliance (root Data Hygiene) | `processed/2026-11-25_from-HOMER_servicing-cash-drain-answer.md:20`; `REPORT.md:68` |
| Kalshi | Credentials absent, but unsigned public reads answered every request | `processed/2026-11-29_from-ORACLE_sunday-night.md:44` |
| Redfin weekly | HTTP 429, a rate-limit code, one request 11/29 | `processed/2026-11-29_from-HOMER_fix-now.md:19` |
| Senate Appropriations news page | HTTP 410: a moved page | `FUNDING_LAPSE_1211_PRIMARY_READ.md:159` |
| Yahoo Finance story page, MarketScreener page | 404; empty page | `SOFTBANK_SP_PRIMARY_READ.md:90-91` |
| ICE October First Look | 404 = not yet published | HOMER 11/24 line 16 |
| Saudi Press Agency (spa.gov.sa) | Serves only a script shell to the fetcher; "not a block" | `processed/2026-11-26_from-FALCON_jazan-refinery-grade.md:18` |
| BSEE press-release index | "Access denied" text inside an HTTP 200 page; the RSS feed works | `AGENTS/AEOLUS/hurricane/SOURCES.md:118`, `:128`; `probe_2026-11-26_recipes.tsv` (bsee.gov RSS 200) |
| Kansas City Fed, Banxico calendar | Guessed or moved paths returned 404 | ISHM 11/25 line 102; `processed/2026-11-29_from-MARCO_sunday-night.md:86` |

## 5. Table (b) evidence: reached only under a plainly named client after the default was refused

| Source | Default refused | Plain name served | Dependence | Artifact |
|---|---|---|---|---|
| SPDR gold trust archive (api.spdrgoldshares.com) | 403 to Python urllib's default client, 11/23 12:1x ET | `research-bot/1.0` 200, 18:01 UTC 11/27 | D:L1008 MIDAS-18 (GLD tonnes ≥ 1,045.64 t, retrieve 2027-01-04); MIDAS asks PROME/Will to rule if read the other way | `processed/2026-11-23_from-MIDAS_L1113-L819-1120-grade.md:8`; `processed/2026-11-27_from-MIDAS_L1113-backstop-graded.md:15`; `processed/2026-11-30_from-MIDAS_key-file-sweep.md:33`; `AGENTS/MIDAS/sources/SOURCES.md:70` |
| CFTC (www.cftc.gov) | 403 with no client string (10/30 record; 10/20–10/21 403 cleared 10/23) | `research-bot/1.0` 200, 11/23 and 11/25 | GATE-BRENT-COT-35B; GATE-LIQ-076 leg (a); MIDAS COT legs; VIOLET | `processed/2026-11-30_from-MIDAS_key-file-sweep.md:34`; `AGENTS/MIDAS/sources/SOURCES.md:18`; `probe.tsv` (200 14:00:52 11/23); `REPORT.md:122` |
| Smithsonian volcano reports (volcano.si.edu) | `reports_weekly.cfm` 403 to a plain fetch tool | RSS feed "with a user-agent"; `research-bot/1.0` 200 on 11/26 | AEOLUS seismic watch, no gate | `AGENTS/AEOLUS/seismic/SOURCES.md:68`; `probe_2026-11-26_recipes.tsv` |
| bls.gov | 403 to CARL 11/21 and 11/25 (client not recorded) | plain client 200, 11/30 | see row 14 | row 14 artifacts |
| NAIC documents (content.naic.org) | 403 to curl | The written recipe says retrieve with the WebFetch tool instead; how that tool names itself is not on record (UNKNOWN) | AEOLUS wildfire research; SHADE's NAIC read still 403 11/29 | `AGENTS/AEOLUS/wildfire/SOURCES.md:71`; `processed/2026-11-29_from-SHADE_fix-now.md:43` |

## 6. Table (c) evidence: scripts carrying a browser-style client string or a CME address

**The one permitted grep**, run 01:4x ET: `grep -rln "impersonate\|Mozilla/5.0" --include=*.py AGENTS FORGE scripts PROME/tools`: **110 files** (PROME's 11/25 count was 127, `REPORT.md:127`). By desk: WALTER 33, MIDAS 14, BOND 12, BRENT 11, LIQUID 7, SAM 5, REGINALD 5, VIOLET 4, HENRY 4, TERRY 2, OZK 2, FORGE/tools 1, FORGE/_archive 1, OSPREY 1, NEXUS 1, MARCO 1, HAWK 1, FERT 1, FALCON 1, CYPHER 1, CATO 1, CARL 1.

**Paths in a desk's `scripts/` folder or in `FORGE/tools/` (these look like live tools; every other hit sits in a dated research, archive, sources, runs, outputs, analysis or audits folder; the matching line is quoted, no judgement made):**

| Path | Matching line | Desk's own record |
|---|---|---|
| `AGENTS/VIOLET/scripts/move.py:66` | `UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "` | Not switched under WQ-735 (VIOLET 11/23 line 22); MOVE.tsv rows 11/25, 11/27 sourced investing.com |
| `AGENTS/BRENT/scripts/instrument_check.py:79`, `:664` | `BROWSER_UA = ("Mozilla/5.0 (Windows NT 10.0; ...`; `shapes = [{"User-Agent": "Mozilla/5.0", "Accept": "*/*"}, dict(BROWSER_HEADERS)]` (the second shape is tried after a failed first request; urllib raises HTTP 403 as a subclass of the error caught, INFERRED) | BRENT switched other legs of this script 11/25; "rigcount.bakerhughes.com not switched (rule 1)" (D:L1237 note 11/25) |
| `AGENTS/BRENT/scripts/tests/test_rig_reader.py:76` | asserts the first request's client string is `Mozilla/5.0` | test file for the line above |
| `AGENTS/REGINALD/scripts/settled_bars.py:54` | `headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"}` | api.nasdaq.com bars; no answer to the plain name 11/23 (`REPORT.md:81`) |
| `AGENTS/FALCON/scripts/baghdad_watch.py:41` | `USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "` | Not switched; refused source, waits for the 12/07 list (FALCON 11/25 line 7) |
| `AGENTS/HAWK/scripts/sanctions_tracker.py:116` | `'User-Agent': 'Mozilla/5.0 (compatible; HAWK/1.0; +research)'` | Names HAWK inside a Mozilla-form string; no record read tonight on its targets |
| `FORGE/tools/news-sweep/sweep.py:52` | `USER_AGENT = "Mozilla/5.0 (compatible; Prome/1.0; +research)"` | Names "Prome/1.0" inside a Mozilla-form string; feeds not in the 11/23 test (`REPORT.md:90`) |

Not matched by the grep but reported by desks: the yfinance library itself (`.venv/.../yfinance/_http.py:61`, `impersonate="chrome"`; section 3, special row).

**Frozen records, as the desks reported them:** SAM's 9/09 scripts (`AGENTS/SAM/research/outputs/2026-09-09_followthrough/collect.py`, `broker_sources.py`, `followup_sources.py`; DAEDALUS: the only code in git history that names cmegroup.com, run file line 47); MIDAS's twelve dated `capture.py`/`review.py` files that import `curl_cffi` ("records, not re-run", `processed/2026-11-30_from-MIDAS_key-file-sweep.md:26`); MIDAS's 10/12 CME retry record `AGENTS/MIDAS/sources/2026-10-12_pgm-followup/cme_retry_access.json` (a data record). MIDAS: no cmegroup address in any `.py`/`.sh` under `AGENTS/MIDAS/` or `FORGE/tools/market-data/` (same memo line 37). The other 103 grep hits sit in dated folders; none was opened tonight; whether any is re-run is UNKNOWN. (The test file `test_rig_reader.py` is one of the 7 listed above; 6 are tools.)

**First 60 paths as the permitted grep printed them (`| head -60`):** `AGENTS/CYPHER/research/2026-10-30_binance-first-read/scripts/rpc.py`; WALTER 33 dated `research/2026-10-1x…2026-11-09` pull, sweep and probe scripts (`pull.py`, `pull_observations.py`, `pull_sources.py`, `sweep.py`, `intake_design_probe.py`, `hans-extras.py`, `close_snapshot.py`, `red/pull.py`); `AGENTS/HAWK/scripts/sanctions_tracker.py`; SAM `research/outputs/2026-09-08_integration/before/scripts/boj_ois.py`, `2026-09-14_stale-sweep/before/scripts/bis_gli.py`, `2026-09-09_followthrough/{collect,broker_sources,followup_sources}.py`; LIQUID `archive/2026-10-14_staleness-sweep/scripts/boot.py`, `research/2026-11-04_credit-followthrough/{source_access,supplement}.py`, `research/2026-10-14_alert-SRF-repair/archive/scripts/boot.py`, `research/2026-11-06_oracle-cds-loop/pull.py`, `research/2026-11-05_live-catchup/{supplement.py,after_1033/collect2.py}`; HENRY `research/2026-11-02_L888/oi_vintage_check.py`, `research/2026-10-19_repeat-losers/pull.py`, `research/2026-10-19_event-audit/{fetch_filings,pull_sec}.py`; `AGENTS/CARL/research/2026-09-16_key-file-audit/collect.py`; OZK `sources/2026-10-12_GAP_PASS/fetch_public.py`, `sources/2026-10-12_DURABILITY/fetch_public.py`; `AGENTS/CATO/runs/2026-09-19_1303_marco-bts-fetch.py`; VIOLET `research/2026-10-29_WQ545/ovx_fire_study.py`, `research/2026-11-06_close/putcall_pull_2024on.py`, `research/2026-11-06_close/putcall_pull_2019to2023.py`, `scripts/move.py`; `AGENTS/OSPREY/research/2026-09-16_cross-war-oil/collect.py`. (Full printed list reproduced by re-running the grep; it is not pasted line by line here to keep this file readable.)
