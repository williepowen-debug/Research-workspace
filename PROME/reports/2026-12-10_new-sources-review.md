# New sources review, 2026-12-10

**Asked by:** Will, 23:58 ET 12/09, in PROME's chat: look at the system, agents and research for sources or sites to consider that are not already in the intake.
**Written:** 2026-12-10 00:05 ET (`date`) by PROME session prome-8a (laptop).
**Status of every candidate below: UNTESTED.** Each is named from PROME's general knowledge of what these publishers offer, not from a fetch tonight. None has been contacted. Each needs one try under the blocked-sites rule (root `CLAUDE.md` § Data Hygiene) and the owner desk's judgment of fit before it counts as a source. No paid feed is proposed (Will 12/04).
**Evidence:** two read-only readers on Opus, reports reproduced whole in the appendices. Their counts and quotes are theirs; PROME did not re-open the desk files. The gaps reader launched four sub-readers of its own, unasked.

## 1. Fix first: sources we already have that are mis-wired (no new source needed)

| Item | Who | Evidence |
|---|---|---|
| CFTC positioning scripts still call the stopped www.cftc.gov host; the public data service (publicreporting.cftc.gov) already works for SAM | VIOLET (no positioning source since 12/01), BRENT, LIQUID, the collection lane's own fetcher | Appendix A § E, Appendix B closing notes (reader's look at the code, INFERRED) |
| PJM key refused since 11/16 | WATT, two forecasts ungradeable | WILL_QUEUE 695, Will's hands |
| Gmail label for newsletters: approved 12/05, not built, trial to 12/18 | WALTER | WILL_QUEUE 840 A, DOCKET line 1490 |
| NASA fire-detection key: BRENT uses it, YURI's page calls it unavailable | YURI | Appendix B closing notes |
| Collection lane housekeeping: dead Reuters lines, one expired search, ZeroHedge listed but never fetched, two overlapping memory searches | lane (PROME, class C7) | Appendix A § E |

## 2. Candidates to test, ranked by the live work each would support

| # | Candidate (free) | Gap it addresses | Desk | Caveat |
|---|---|---|---|---|
| 1 | Russian oil export trackers published free by research institutes: CREA's monthly Russia fossil tracker, the KSE Institute's Russian Oil Tracker, Bruegel's Russian crude tracker | Russian seaborne crude known only through Bloomberg relays; OSP-10/11/13/14 dated | OSPREY, BRENT, HAWK | monthly or weekly, analysts' estimates, not ship-level |
| 2 | State layoff-notice (WARN) files direct from state labor departments (California, Texas, New York, Florida, Michigan) | WARN notices reach LABOR only through an aggregator | LABOR (T-07) | formats differ by state; some state sites may refuse |
| 3 | FINRA's free data service (aggregate corporate-bond trading statistics; needs a free developer account, Will's hands) | TRACE "unreachable"; high-yield volume second-hand | LIQUID, BOND, NEXUS (M-11) | aggregates only; does not give an energy high-yield spread; whether it carries single-bond prices for VULCAN is UNKNOWN |
| 4 | Redfin's and Zillow's free weekly and monthly housing data files; the Optimal Blue daily mortgage-rate series on FRED | Mortgage Bankers Association data only through a mirror | HOMER | substitutes, not the MBA applications index itself; HOMER's kill legs are written on MBA and Fannie figures |
| 5 | Official press and data feeds added to the collection lane as feeds, not searches: Federal Reserve, FDIC (including the failed-bank list), OCC, Treasury, SEC litigation releases, New York Fed, ECB, Bank of England, Bank of Japan, BIS | the lane has four feeds; official releases arrive only if a news search catches a story about them | WALTER, all desks | adds volume; the lane already drops most headlines at its per-source cap |
| 6 | The EU Publications Office's data service for the Official Journal (a different address from EUR-Lex) | EUR-Lex refuses automated access | HAWK (sanctions texts) | UNKNOWN whether it shares EUR-Lex's block |
| 7 | Florida Realtors' monthly condo statistics; Florida DBPR condominium filings (an account exists) | no statewide condo index; receiverships "sourced from nothing" | CORAL | Florida Realtors publishes summaries, not records |
| 8 | Philadelphia Fed's quarterly large-bank credit-card and mortgage report; the credit bureaus' free monthly credit-trend releases | consumer credit depth; buy-now-pay-later gap unexplained | CARL | quarterly; does not replace AAA daily gas |
| 9 | Kroll's, Stretto's and Epiq's free bankruptcy case pages (claims agents other than the two that refuse us) | plan and docket documents otherwise PACER-only | OTTO, BROCK, DEWEY | only helps when the case uses one of those agents |
| 10 | KBRA's free monthly CMBS performance reports; brokers' free quarterly office-market reports (CBRE, JLL, Cushman) | CMBS delinquency via a Trepp excerpt; Moody's vacancy unreachable | CREED, REGINALD (REG-T-07) | KBRA may need a free registration (Will's hands); not the same series a trigger is written on |

## 3. Gaps with no free source PROME can name
CME settlements (never contacted, by Will's promise) · the energy high-yield spread · cross-currency basis (HANS T-12, SAM) · the TTF gas curve · China customs · Rhine freight rates · S&P's full PMI dataset and the rating agencies · earnings-call transcripts (Quartr declined) · bank holding-company reports (Will pastes) · New York court decisions. These stay as accepted losses, Will's pastes, or paid-only.

## 4. Not re-proposed (Will's rulings; Appendix A § D)
War-risk paid feed · Quartr · licensed futures settlements · Kpler and Vortexa · paid fertilizer feed · the paid X account feed · Bright Data · the PACER docket set · MT Newswires and anything about $125 a month or more.


---

## Appendix A: what we already collect (reader report, whole)

**Sources already collected: inventory as of 2026-12-10**

Everything below was read in the named file (VERIFIED) unless marked INFERRED. I changed nothing and wrote no files.

### A. News-collection lane (`/home/willi/Research-Intake`; runs twice daily, 7 days a week)
**68 Google News searches, 4 RSS feeds, 1 scrape target that never runs, 5 structured fetchers** (`scripts/newsweep_config.py`, `scripts/collect.py`). VERIFIED.

| Theme | Searches (labels) | # |
|---|---|---|
| Private credit, BDCs, insurers | private-credit, bdc-names, pe-insurance, position-pe, shade-D1…D6, shade-E1/E2, credit-spreads, stability-reports | 14 |
| AI capex, semis | memory-cycle, memory-pricing, ai-capex, megacap-leadership-event, gpu-obsolescence-1…4, ai-financing, ai-dc-force-majeure, ai-training-pause | 11 |
| Banks, funding, rates | bank-stress, position-banks, funding-stress, nano-banc, bank-vendor-incidents-core/-msp, treasury-moves | 7 |
| Energy, power | oil-energy, gas-supply, aramco-osp, diesel-export-policy, russia-fuel-export-ban, russia-ukraine-energy, power-grid | 7 |
| Global macro, FX | japan-boj, china-asia 1–3, eu-sovereign-spreads, ecb-rate-decision, ttf-storage-gilts | 7 |
| Gulf, Red Sea | gulf-theater 1–4, saudi-redsea, war-risk-insurance | 6 |
| Housing, Florida, CRE | cre-stress, housing, housing-2, homebuilder-earnings, florida, flg-rent-freeze-litigation | 6 |
| Commodities, climate | metals, pgm-producers, fertilizer, climate-macro | 4 |
| Labor, consumer | labor-layoffs, labor-nfp, consumer-stress | 3 |
| Cruise · volatility | cruise-operators, cruise-fundamentals · vol-regime | 3 |

| Other legs | Detail |
|---|---|
| RSS | FT home, BBC Business, BBC World, EIA Today in Energy |
| Scrape | ZeroHedge is listed but never fetched (liveness.json: "no scrape leg") |
| FRED API | 18 series: claims, sentiment, delinquencies, CPI, rates, HY/BB/B spreads |
| EIA v2 API | 5 weekly petroleum stock series |
| SEC EDGAR 8-K | 15 filers: WAL, OZK, EGBN, ZION, VLY, FLG, MU, MSFT, GOOGL, AMZN, META, CCL, RCL, NCLH, NCLC |
| TreasuryDirect | auction results |
| CFTC | weekly financial-futures file (VIX positioning only) |

### B. Other automated sources in the research repo
Free unless stated.

| Source | User |
|---|---|
| yfinance (Yahoo), FRED, EIA v2 incl. EIA-930 power data, EDGAR (`FORGE/tools/market-data`, `filing-watch`) | all desks |
| Cboe settlement and history files | VIOLET, HENRY, RED |
| PJM Data Miner 2 key and emergency-postings scrape | WATT |
| FFIEC call-report web service (token expires 2027-01-31) | FLG, WAL, REGINALD |
| CourtListener API token | OTTO, DEWEY |
| NASA FIRMS fire detections | FALCON, OSPREY |
| e-Stat (Japan CPI) | SAM |
| GIE AGSI+ gas storage | HANS, BRENT |
| Kalshi signed API (account), Polymarket | ORACLE (cron, 5 runs a weekday) |
| X bookmarks API (pay-per-use, $10/month cap) | WALTER, at Will-launched boots only |
| NWS alerts and NOAA water-gauge feed (Florida, California) | WALTER |
| Inbox drop folder (Will's files) | WALTER |
| Other free APIs (INFERRED from desk scripts) | New York Fed, Fiscal Data, FDIC, FINRA, BLS API, ECB, BoE, Bundesbank, HKMA, BIS, StatCan, Banxico, USDA, DOL, OCC, CISA, TrendForce, SIFMA |

### C. Blocked or retired
Full list: `PROME/registry/SITE_STOPS.md`, about 45 stopped hosts plus about 110 older refusals.

| Source | Replacement on record |
|---|---|
| CME (never contacted, at its written request) | labelled vendor copy (WQ-763 B, 770 A) |
| www.cftc.gov (whole host) | publicreporting.cftc.gov |
| Federal Register site | GovInfo, answered 12/09 (WALTER commit c0a79f35f0) |
| FFIEC website | FFIEC web service; FDIC BankFind |
| AAA gas prices | FRED weekly gas price series (GASREGW) |
| Cboe quote service | none; intraday data accepted as lost |
| www.bls.gov | BLS API, OMB release schedule |
| S&P PMI | ISM report (WQ-825 A) |
| Bloomberg | relays under a written rule (WQ-836 A) |
| Fannie Mae, FR Y-9C, Florida Dept of Education, Tricolor docket | Will downloads them by hand |
| UKMTO | press quotations; NGA service answered 503 |
| Investing.com (MOVE index) | Yahoo ^MOVE alone, labelled uncorroborated |
| Baker Hughes rig count | EIA monthly drilling series |
| Reuters RSS | dead; delete the lines |

Retired with no replacement needed: Telegram (10/27), phone sweep (10/21), Bright Data (WQ-708 A), SENTRY feeds workflow (WQ-127), OpenClaw server, `FORGE/tools/news-sweep` (dark since May).

### D. Operator rulings on sources
Paths are under `PROME/`; "arch" means `PROME/archive/WILL_QUEUE_ROWS_<date>.md`.

| Row | Date | Source | Verdict | File |
|---|---|---|---|---|
| — | 6/29 | Adding more feeds to the lane | **PARKED** (cited in row 245) | arch 09-26 |
| 41 | 8/21 | War-risk paid feed | **DECLINED**; reopens only in a live escalation | arch 08-28 |
| 220 | 9/10 | Quartr | **DECLINED**, no subscription | arch 09-26 |
| 230 | 9/22 | War-risk data | no paid access; free search added | arch 10-03 |
| 277 | 9/23 | Licensed futures settlements | **DECLINED** | arch 10-03 |
| 296/362 | 9/26, 10/1 | Kpler, Vortexa | quote asked, then **LAPSED** | arch 10-08, 10-10 |
| 310 | 9/27 | Fairfax CPAN ($150/quarter) | **DEFERRED** | arch 10-08 |
| 329 | 9/28 | BRENT paid data | **DEFERRED** | arch 10-08 |
| 466 | 10/21 | Fertilizer paid feed | **DECLINED** (C) | arch 10-29 |
| 373 | 10/3 | X bookmarks | phase 1 approved; paid 10–15-account feed **HELD** | arch 10-10 |
| 383→708 | 10/4→11/17 | Bright Data | free tier tried, then **RETIRED** | arch 12-04 |
| 546 / 547 | 10/29 / 11/10 | PACER | $5 read approved / docket set **DECLINED** | arch 12-04 |
| 695 | 11/16 | PJM key rejected (HTTP 401) | **OPEN**, needs Will | `WILL_QUEUE.md` |
| 847 B, 860 B | 12/04, 12/08 | Blocked-site rule; SEC contact string | ruled | `WILL_QUEUE.md` |
| 825 A, 836 A | 12/05 | ISM, Bloomberg rule | approved, **not yet encoded** | `WILL_QUEUE.md` |
| 840 A | 12/05 | Gmail label "WALTER" for newsletters, trial to 12/18 | approved, **not built** (DOCKET line 1490) | `WILL_QUEUE.md` |
| — | 12/04 | MT Newswires; anything about $125/month or more | **DECLINED** | `memory/auto/feedback_no_new_paid_data_subscriptions.md` |
| — | 12/08 | Florida tax-roll request, paid StatCan table, PACER fees | offers lapsed unanswered; reopen only if Will names one | `PROME/SCRATCH.md` line 11 |
| idea | 11/20 | Rank blocked sources, then pick one paid source | **HELD** (WQ-727 item 7) | `PROME/ideas/list.tsv` |
| — | 12/04 | CME DataMine, ICE MOVE licence, IBorrowDesk API | asked of Will; no ruling found (UNKNOWN) | `PROME/reports/2026-12-04_refusal-list/REPORT.md` |

### E. Stale, dead or duplicated
- **Personal email in committed files.** `fetch_edgar_8k.py:99` and, per WQ-565, `FORGE/tools/filing-watch/poll_edgar.py` carry Will's personal email written into the code. WQ-860 B forbids that address in any committed file; it must come from the `SEC_CONTACT` setting.
- **Scripts still pointed at the stopped CFTC host.** The lane's `fetch_cftc_cot.py`, BRENT `cot_grade.py` and LIQUID `cftc_tff_rates.py` read www.cftc.gov (INFERRED as live). The lane's call runs from GitHub's machines, not this one.
- **Browser-style names left over.** `fetch_newsweep.py` and `fetch_cftc_cot.py` still send a "Mozilla/5.0" client name.
- **Duplicate searches.** memory-cycle and memory-pricing share terms (TrendForce, DRAM contract price).
- **Thin searches.** None returned zero; across 69 run-days (Oct–Dec) the thinnest were housing-2 (9 saved), EIA Today in Energy (16), shade-D6 (20), pe-insurance (23). On 12/09, 2,628 of 3,442 headlines were dropped by the 15-per-source cap.
- **Expired search.** flg-rent-freeze-litigation passed its 10/07 expiry and is marked "RETIRE at next config touch".
- **Outdated config text.** The config still says the schedule is weekdays once a day, points at the dead OpenClaw server path, and dates its entity and watch lists 2026-04-03. The README lists only the EIA fetcher.

---

## Appendix B: what the desks say they lack (reader report, whole)

I surveyed 40 desks: 39 of them in full (34 active and Tier-2 desks, plus RED and NEXUS), and DEWEY from a sample of its output files. Four read-only readers grepped and read each desk's STATUS, CLAUDE, MEMORY and its recent packets in `PROME/inbox/processed/`. I read the fleet's list of blocked sites (`PROME/registry/SITE_STOPS.md`), the 12/04 report on refusals (`PROME/reports/2026-12-04_refusal-list/REPORT.md`) and WALTER's 12/10 test of alternatives myself. **V** means a reader read the quoted text in the named file. I did not re-open the 40 desk quotes myself.

Paths: S = `AGENTS/<desk>/STATUS.md`, C = `CLAUDE.md`, M = `MEMORY.md`, pkt = a desk packet in `PROME/inbox/processed/`.

| Desk | Tracks | Main sources now | Stated gap (quote, file) | Matters? | |
|---|---|---|---|---|---|
| REGINALD | regional bank stress | FRED, FFIEC call reports, EDGAR, FDIC | office CMBS delinquency is a "TreppTalk excerpt via WALTER" (S:126); CLO "STALE — no vintage" (S:80) | yes: trigger REG-T-07 rests on a relay | V |
| GIBBS | large-bank read-across | EDGAR/XBRL, Fed data, FFIEC via REGINALD | holding-company reports (Y-9C) "⛔ BLOCKED — CAPTCHA" (C:96); JPM guide "on relays only" (S:16) | partly: KB-GIB-110 | V |
| OZK | Bank OZK CRE book | FDIC filings, call reports | county recorder 403, "browser-only" (M:39); "no public source without a sign-in" (S:97) | yes: OZK-09 recognition leg UNKNOWN | V |
| WAL | Western Alliance credit | 10-Q/8-K, call reports | CourtListener "refused (401/403)" (S:80); lien records "human-only" (S:75) | mostly no: "no grade depends on" them | V |
| FLG | Flagstar rent-freeze | call reports, filings, press | T-12 "graded… from press; decision text unread, NYSCEF 403" (S:127) | yes: T-12 appeal watch, 12/31 | V |
| KREW | KRE ETF mechanics | Yahoo, FINRA, OCC, State Street | "one vendor's data are not independent validation" (C:66) | unknown: no gate | V |
| CREED | CRE / CMBS | Trepp, FDIC quarterly profile, REIT filings | CMBS new-issue spreads "⛔ BLOCKED ON A DATA SOURCE" (S:59); "Moody's office vacancy is UNREACHABLE" (S:66) | yes: two vectors blocked | V |
| BROCK | private credit / BDCs | EDGAR BDC filings, FRED | "PRESS-sourced" redemption cells (S:33); "PACER paid" (pkt 12-04, 12-09) | yes: BRK-32 stuck | V |
| SHADE | insurer-lenders (Athene and similar) | NAIC statements, SEC, Delaware DOI | "NAIC site returns 403" (pkt 11-29); "Moody's primary is subscription-only" (pkt 11-18) | yes: trigger T-SHADE-01 | V |
| OTTO | subprime auto fraud | ABS 10-D filings, CourtListener, Manheim | Verita (claims agent) "BLOCKS this box since 12/01" (M:18); NYSCEF and Law360 403 | yes: Tricolor and Car-Mart rows frozen | V |
| LIQUID | credit spreads, funding | FRED (ICE spreads), NY Fed, OFR | energy high-yield spread "permanently unmeasured… paid lines declined" (S:72); TRACE "unreachable" (C:98) | yes: energy trip and KB-LIQ-081 leg cannot fire | V |
| BOND | Treasury market, auctions | Treasury, FiscalData, NY Fed | high-yield issuance "[EST CAM/Bloomberg repost]… GAP, not zero" (S:37) | yes: VX-BND-02/-11 | V |
| HENRY | equities, dealer gamma | Yahoo chain, FRED, BLS API | Cboe "refused since 2026-11-20", gamma map "UNPUBLISHED" (C:186, S:37) | yes: regime read; HEN-66 CPI leg | V |
| SAM | Japan, yen, JGBs | MOF, BOJ, Totan, CFTC API | CME yen-vol index (CVOL) "license-gated" (M:28); yen cross-currency basis instrument "still owed" (M:60) | partly: SAM-31 | V |
| ZHAO | China flows | MOFCOM, PBOC, ChinaBond, TIC | customs (GACC) "HTTP 412"; trade and SAFE data only "at secondaries" (S:22-24) | yes: ZHA-01/05/06/07/10 sources owed | V |
| HANS | Europe rates, gas | ECB, AGSI+, Eurostat, BoE | T-12 euro basis "UNINSTRUMENTED… CANNOT FIRE" (C:151); no TTF gas curve without ICE (S:37) | yes: T-12 dead, T-08 single source | V |
| VIOLET | VIX complex | Cboe History, FRED, Yahoo | MOVE "UNCORROBORATED"; CFTC VIX positioning "no source after the 12/01 report" (S:36,74) | yes: GATE-LIQ-076 leg | V |
| QUBE | QQQ positioning | Yahoo, free option chains | Cboe block makes positioning "a free-data proxy"; "needs point-in-time membership" (S:102) | partly: QUB-01 context | V |
| LABOR | jobs, layoffs | BLS, DOL claims, Challenger | state layoff (WARN) notices only via LayoffAlert "[2ND]" (S:16,53); "A lapse halts BLS releases" (S:97) | yes: T-07 | V |
| ISHM | manufacturing cycle | ISM, Census, BEA, AAR | "S&P Global's full PMI dataset is paid", Nov final "SECONDARY" (C:173, S:17) | yes: R1 "CANNOT-FIRE on source" | V |
| BRENT | oil supply, Hormuz | EIA, NASA FIRMS, vendor bars | CME "IP-blocked" (S:18); "no Kpler/Vortexa/Argus" (pkt 12-03) | yes: trade card on fallbacks | V |
| WATT | PJM power stress | PJM Data Miner, EIA-930, FERC | Data Miner "key refused (HTTP 401)", prices since 11/14 "UNKNOWN" (S:64,91) | yes: WATT-13/16 ungradeable | V |
| FERT | fertilizer prices | DTN, World Bank, USDA, CF filings | New Orleans (NOLA) weekly price "no free successor" (S:26); China customs "relays" (S:106) | yes: kill-rail rock leg, gate G3 | V |
| MIDAS | gold, copper | vendor bars, COT, World Gold Council | "No reachable source certifies a COMEX settlement" (pkt 11-29) | yes: $3,317 kill leg | V |
| HOMER | housing credit | Freddie Mac, FRED, HUD, ICE | Mortgage Bankers Association "403 site-wide", CalculatedRisk copies (M:56); Fannie Mae 403 | yes: thesis-kill legs C2 and A1 | V |
| VULCAN | AI capex financing | SEC, Silicon Data | "every cash-bond leg unread"; "no primary on loan terms" (pkts 12-03) | yes: S5 kill letter blocked | V |
| HAWK | geopolitical synthesis | OFAC, Federal Register, ISW | "EUR-Lex refuses automated access" (S:98); Taiwan LNG/coal "UNMEASURED" (S:23) | yes: VEN-01, TWN-01 | V |
| FALCON | Iran/Gulf theater | PortWatch, TankerMap, NAVAREA | "no paid access; free press = one data point" (M:45); UKMTO and CENTCOM stops | yes: war-risk rows CANNOT-FIRE, FAL-09 | V |
| OSPREY | Russia/Ukraine energy | strike ledger, Kpler blog, relays | Bloomberg "never contacted"; seaborne crude "only through relays" (C:184) | yes: OSP-10/11/13/14 | V |
| YURI | Russian state decisions | pravo.gov.ru, kremlin.ru | "No imagery, SIGINT or paid OSINT; FIRMS key UNAVAILABLE" (S:59) | low: 0 gates | V |
| CORAL | Florida condos, insurance | Citizens, OIR, OpenFEMA | condo receiverships "sourced from nothing" (`DATA_SOURCES.md`:35); no statewide condo index (S:106) | yes: ATTOM refresh owed | V |
| AEOLUS | climate → economy | NWS, NOAA, CPC, river gauges | Rhine freight "no free source exists" (pkt 11-23) | yes: C4 kill CANNOT-FIRE, C5 NOT GRADEABLE | V |
| MARCO | Florida migration | BLS API, Census, BTS | Florida Dept. of State hosts behind a bot challenge (S:12); tsa.gov stop leaves ~3-month lag (M:51) | partly | V |
| CARL | consumer credit | FRED, EIA, NY Fed | AAA gas: V5 "now has no instrument" (pkt 12-05); buy-now-pay-later survey has a "21pp gap unexplained" (S:21) | yes: V5 | V |
| CRUISE | cruise operators | SEC filings, port data | "Quartr not available", transcripts unread; "no live fare series" (S:113) | yes: VX-CRU-05 | V |
| CYPHER | cyber → markets | CISA KEV, 8-K Item 1.05, NVD | Verisk PCS "MIRROR-WALLED" (S:94); Bloomberg, WSJ and FT paywalled (S:97) | yes: insured-loss matrix row | V |
| ORACLE | prediction-market odds | Polymarket API, Kalshi API | Kalshi fee page a "STOP"; "maker terms unverified" (S:15) | yes: Jan Fed card (WQ-870) | V |
| TERRY | trade cards | Yahoo chains, broker screenshots | CRWV loan "No primary for the pricing" (pkt 12-05) | yes: CRWV card | V |
| RED | bear case | FRED, EDGAR | "IG OAS STALE"; flood claims file "stops 11/16" (S:54) | partly: FT grades | V |
| NEXUS | cross-desk synthesis | desk briefs, FRED | "US HY weekly volume (paywalled)" (pkt 11-25) | yes: M-11 has no number | V |
| DEWEY | deep research | multiple sources | bankruptcy-plan economics "PACER-only" (`output/2026-11-12_*`) | unknown | V |

**Not reached:** WALTER's own needs (I read only its 12/10 test of alternatives), and none of the service or review desks beyond RED and NEXUS. HANS and LABOR last wrote STATUS on 12/05, so their rows are five days old.

**The 10 gaps that matter most, ranked:**
1. **CME exchange settlements.** CME is never contacted; Will promised it no automated access. This leaves MIDAS's $3,317 kill leg without a source and hits BRENT, FERT, SAM (CVOL), HANS (TTF) and LABOR.
2. **Paid credit-market data** (TRACE, ICE energy high-yield spreads, high-yield issuance and volume). LIQUID's energy trip cannot fire, and BOND and NEXUS work from second-hand figures.
3. **Tanker and shipping flows.** Bloomberg Russian seaborne crude, UKMTO and CENTCOM notices, and no Kpler, Vortexa or Argus. This hits OSPREY, FALCON, BRENT, HAWK and TERRY, and OSP-10/11/14 and FAL-12 are dated.
4. **Court dockets** (PACER is paid; NYSCEF, CourtListener and the claims agents Verita and Omni refuse). This hits FLG (T-12, 12/31), BROCK, OTTO, WAL, CORAL and DEWEY.
5. **CFTC positioning.** www.cftc.gov is a stop. VIOLET has had no source since 12/01, and the refusal report flags BRENT's COT gate and a LIQ-076 leg as at risk (its inference).
6. **Cboe quote service.** HENRY's gamma map has been unpublished since 11/19, and VIOLET and QUBE work from proxies.
7. **Housing and CRE primaries** (Mortgage Bankers Association, Fannie Mae, Trepp relays, Moody's vacancy, CMBS new-issue spreads). These touch HOMER's kill legs, REGINALD's REG-T-07 and CREED.
8. **S&P Global PMI and the rating agencies** (S&P, Moody's, AM Best). ISHM's R1 grade could not fire, and HANS, ZHAO, SHADE and CREED are affected.
9. **WATT's PJM Data Miner key**, refused since 11/16. It is one desk, but two predictions cannot be graded.
10. **Federal data during a possible funding lapse from 12/12, plus the www.bls.gov stop.** This exposes LABOR, HENRY, CARL (EIA), CORAL (flood claims) and NEXUS together.

Other gaps that recur but touch fewer live rows: earnings-call transcripts (Quartr's paid plan was declined; REGINALD, OZK, WAL, FLG, GIBBS, CRUISE) and cross-currency basis (HANS T-12, SAM).

**Things to know before anyone looks for new sources:**
- **Free alternatives already tested.** WALTER tested four on 12/10 (`AGENTS/WALTER/research/2026-12-10_walter-boot/BLOCKED-SITE-ALTERNATIVES.md`): GovInfo for the Federal Register, FFIEC's web service for call reports, Yahoo option chains in place of Cboe, and FRED's weekly gasoline series in place of AAA. Each desk still has to judge whether its replacement fits.
- **Most top gaps are paid feeds.** Will ruled out new paid feeds of about $125 a month or more (memory note, 12/04), so many of the top gaps can only be closed with a free source or one of his pastes.
- **Records that disagree:**
  - BRENT uses the NASA fire-detection (FIRMS) key, but YURI's STATUS calls that key "UNAVAILABLE".
  - CYPHER's `DATA_ROUTES.md` lists NYDFS and SEC Archives as reachable, but both have refused since then.
  - VIOLET's CFTC script calls only www.cftc.gov, while SAM's script uses publicreporting.cftc.gov and got the 12/01 report. That comes from the reader's look at the code, and VIOLET's files don't mention it.
