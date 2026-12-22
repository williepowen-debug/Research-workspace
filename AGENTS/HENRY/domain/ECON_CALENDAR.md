# Economic Release Calendar — HENRY's Watch

**Purpose:** Flag surprises vs consensus on release mornings. Translate to rate path → bank NIM → regional repricing.

**Action on release days:** log actual vs consensus vs prior in `STATUS.md` (Data Release Protocol, `CLAUDE.md`). Cross-agent threshold fires route as SIGNALS via WALTER.

**Window verified:** 2026-12-09 → 2027-01-29, rebuilt 2026-12-09 12:4x–12:5x ET (HENRY, desk-launched, Will's "housekeeping" ask). **Read today at the source:** BEA machine-readable release dates (apps.bea.gov `release_dates.json`) and news schedule page; Census economic-indicator list view and the retail-trade release schedule; Federal Reserve FOMC calendar (last update 11/18/26); **OMB *Schedule of Release Dates for Principal Federal Economic Indicators for 2027*** (whitehouse.gov PDF, Oct 2026), which carries the BLS and Fed (G.17, G.19) dates. **Not readable:** ⛔ **www.bls.gov refused the browser-style client name at 12:45 ET 12/09 with its 'Access Denied … bot activity … prohibited' page: a STOP under root Data Hygiene (WQ-847 B), not retried, reported to PROME.** BLS December dates below are WALTER's read of the BLS December list (page modified 12/7, SIG-W-20261208-029); BLS January dates are OMB's PFEI table. Census list view still shows January 2027 onward only. ISM, ADP and the FOMC minutes are pattern dates, labelled. **Rebuild before 2027-01-22**, or it is stale again. Prior window (2026-11-19 → 12-23): `git log -p -- AGENTS/HENRY/domain/ECON_CALENDAR.md`.

**Funding: SIGNED Sat 2026-12-12 (updated 2026-12-13).** H.R. 1520 continues appropriations to **2027-03-19** (White House notice read by WALTER 14:25 ET 12/12, SIG-W-20261212-005). No workday lapse: every row below runs on its agency date. The **L** marks below record the 12/08 exposure only and no longer apply. Next funding date 2027-03-19. History: KB ML-HEN-302, `research/2026-12-08_funding-lapse/READ.md`.

**Standing context lives in `STATUS.md`, not here.** This file is the schedule only, so it cannot carry a stale regime read.

---

## NEXT ~30 DAYS (all times ET)

| Date | Time | Release | Data for | Source (basis) | Why it matters to HENRY |
|------|------|---------|----------|--------|-------------------------|
| **Wed Dec 9** | 14:00 / 14:30 | **FOMC statement, projections; press conference** | — | Fed calendar (read 12/09) | HEN-63 resolves; the 12/08 branch table grades |
| Wed Dec 9 | 17:30 | Nvidia 10-Q extended deadline (12b-25) | Q3 FY27 | NT 10-Q (WALTER) | VULCAN grades; chip-discount leg |
| **Thu Dec 10** | 8:30 | **CPI; Real Earnings** | Nov | BLS via WALTER 12/08 (page modified 12/7) | Headline vs core; Kalshi settles on the NSA one-decimal y/y (ORACLE 12/08) |
| Thu Dec 10 | 8:30 | BEA: real PCE and real personal income by state, 2025 | 2025 | BEA JSON (read 12/09) | — |
| Thu Dec 10 | 8:30 | Initial claims | week to Dec 5 | DOL pattern | LABOR grades |
| Fri Dec 11 | midnight | Federal funding expired (P.L. 119-103 Sec. 106(3)) | — | GovInfo (read 12/08) | **Resolved: H.R. 1520 signed Sat 12/12, funding to 2027-03-19; no release lost** |
| **Tue Dec 15** | 8:30 | **PPI** **L** | Nov | BLS via WALTER 12/08 | FD m/m >0.4/>0.5/>0.6 |
| Wed Dec 16 | 8:30 | Retail sales (advance) **L** | Nov | Census retail schedule (read 12/09) | Consumer demand; CARL owns |
| Wed Dec 16 | 8:30 | Employment Cost Index (as listed; content not checked) **L** | — | BLS via WALTER 12/08 | LABOR owns |
| Thu Dec 17 | 8:30 | Import and export prices **L** | Nov | BLS via WALTER 12/08 | Goods inflation pass-through |
| Fri Dec 18 | 8:30 | International transactions, Q3 **L** | Q3 | BEA JSON (read 12/09) | — |
| Fri Dec 18 | 10:00 | State employment **L**; U. Michigan sentiment, final | Nov; Dec | BLS via WALTER; UMich PDF (read 11/11) | Florida read (CORAL/MARCO); inflation expectations |
| Fri Dec 18 | — | Quarterly options expiry (third Friday); BOJ decision | — | calendar; SAM | Larger gamma roll-off than a monthly; yen leg (SAM) |
| **Wed Dec 23** | 8:30 | **GDP third estimate + profits, Q3; Personal Income and Outlays (PCE)** **L** | Q3 / Nov | BEA JSON (read 12/09) | Core PCE vs >0.3% hot line |
| Wed Dec 23 | 8:30 / 10:00 | Durable goods; new home sales | Nov | PROME brief 12/22 (not read at Census by HENRY) | ISHM, HOMER grade |
| Thu Dec 24 | 13:00 / 14:00 | Early closes: NYSE 13:00 (options 13:15), bonds 14:00 recommended | — | NYSE hours page via search summary; SIFMA holiday page (read 12/22) | Thin session |
| Fri Dec 25 | — | Christmas, markets and agencies closed | — | — | — |
| Thu Dec 31 | 14:00 | Bonds: 14:00 recommended early close | — | SIFMA holiday page (read 12/22) | HEN-61 grading day |
| Mon Dec 28 | 8:30 | Census Advance Economic Indicators **L** | Nov | Census (read 11/29) | ISHM, CARL grade |
| Wed Dec 30 | 14:00 | FOMC minutes (Dec 8–9 meeting) | — | **pattern** (three weeks after; not on the Fed page) | Read on further hikes (HEN-66) |
| Wed Dec 30 | 8:30 | Metropolitan area employment **L** | Nov | BLS via WALTER 12/08 | — |
| Fri Jan 1 | — | New Year's Day, closed | — | — | — |
| Mon Jan 4 | 10:00 | ISM Manufacturing; construction spending **L** | Dec; Nov | ISM pattern (1st business day; not read); Census list (read 12/09) | ISHM grades |
| Wed Jan 6 | 8:15 / 10:00 | ADP employment; ISM Services | Dec | **pattern** (ADP: Wednesday before payrolls; ISM: 3rd business day) | LABOR / ISHM |
| Thu Jan 7 | 8:30 / 10:00 | Trade balance **L**; factory orders full report **L** | Nov | BEA JSON; Census list (read 12/09) | — |
| **Fri Jan 8** | 8:30 | **Employment Situation (payrolls)** **L** | Dec | OMB PFEI 2027 (read 12/09) | LABOR owns; first step of my flip order is January odds |
| Fri Jan 8 | 10:00 / 15:00 | U. Michigan sentiment, preliminary; consumer credit (G.19) | Jan; Nov | UMich PDF; OMB PFEI | Inflation expectations |
| **Wed Jan 13** | 8:30 | **CPI; Real Earnings** **L** | Dec | OMB PFEI 2027 | Last CPI before the Jan 26–27 FOMC (HEN-66) |
| **Thu Jan 14** | 8:30 | **PPI** **L** | Dec | OMB PFEI 2027 | FD m/m bands |
| Fri Jan 15 | 8:30 | Retail sales **L**; import and export prices **L** | Dec | Census list; OMB PFEI | — |
| Fri Jan 15 | 9:15 | Industrial production (G.17) | Dec | OMB PFEI 2027 | ISHM context |
| Fri Jan 15 | — | Monthly options expiry (third Friday) | — | calendar | Gamma roll-off |
| Wed Jan 20 | 8:30 | Housing starts **L** | Dec | Census list (read 12/09) | HOMER owns |
| Fri Jan 22 | 10:00 | U. Michigan sentiment, final | Jan | UMich PDF (read 11/11) | — |
| **Tue–Wed Jan 26–27** | 14:00 Wed | **FOMC** (no projections) | — | Fed calendar (read 12/09; tentative until confirmed 12/9) | **HEN-66 (hike, 0.40) resolves 1/27** |
| Wed Jan 27 | 8:30 / 10:00 | Durable goods; Advance Economic Indicators; new home sales **L** | Dec | Census list (read 12/09) | — |
| **Thu Jan 28** | 8:30 | **GDP advance, Q4; Personal Income and Outlays (PCE)** **L** | Q4 / Dec | BEA JSON (read 12/09) | Core PCE |
| Fri Jan 29 | 8:30 | Employment Cost Index **L** | Q4 | OMB PFEI 2027 | First print on BLS's re-weighted basis (LABOR) |
| — | — | Housing starts (Nov), JOLTS (Nov, Dec), industrial production (Nov) | — | **UNVERIFIED this rebuild** (Census list view starts in January; bls.gov STOPPED; PFEI table read for 2027 only) | Confirm before citing |

**University of Michigan consumer sentiment, 10:00 ET, added 2026-11-11 (WALTER packet a34c796f9d: the 11/6 preliminary went uncarded about 8 hours because it was not listed here).** Dates read 11/11 13:4x ET from UMich's own release-date PDFs (data.sca.isr.umich.edu, survey-info page, "2026 Release Dates" docid 79628 and "2027 Release Dates" docid 81621); 10:00 ET from the sca.isr.umich.edu next-release note. Beyond this window: **2026: Dec 4 (Fri) December preliminary · Dec 18, 2026 (Fri) December final · 2027: Jan 8 prelim, Jan 22 final, Feb 12 prelim, Feb 26 final, Mar 12 prelim, Mar 25 final (a THURSDAY, flagged in UMich's PDF).** UMich notes November and December interviewing runs off its normal pattern for holidays. CARL owns the consumer read; HENRY reads the inflation-expectations leg for the rate path.

**Three regional and weekly releases, added 2026-12-22 (WALTER packet 08:34 ET 12/22: the Chicago Fed index of Mon 12/21 went uncarded a day because it was not listed here).** Chicago Fed National Activity Index, 08:30 ET: next **Mon 2027-01-25** (December data), then 2027-02-22 (Chicago Fed calendar, WALTER's read 12/22). ADP weekly employment estimate (NER Pulse), Tuesdays 08:15 ET: next **Tue 2027-01-12** (ADP release of 12/22, WALTER's read of a StockTitan copy). Philadelphia Fed Nonmanufacturing survey, 08:30 ET: next **Tue 2027-01-26** (January); its historical revisions post Tue 2027-01-19 08:30 ET (philadelphiafed.org survey page, HENRY's read 12/22). LABOR and ISHM grade; HENRY reads the rates consequence.

**Census Advance Economic Indicators (goods trade balance, wholesale and retail inventories), monthly, 8:30 ET, added 2026-11-29 (PROME packet 11/27: the October release of Fri 11/27 went uncarded about 14 hours because it was not listed here).** Dates read 11/29 13:3x ET at census.gov/econ/indicators/release_schedule.html (agrees with the census.gov calendar list view): October 2026 data Fri Nov 27, 2026 (printed: goods deficit $149.5B, WALTER SIG-W-20261127-007) · **November data Mon Dec 28, 2026** (just past this window) · 2027: Jan 27 (Wed), Feb 26, Mar 26, Apr 28, May 28, Jun 28 (Mon), Jul 28, Aug 27, Sep 30 (Thu), Oct 27, Nov 26, Dec 27 (Mon). The Dallas Fed trimmed mean PCE posts the same day as BEA's PCE (next 12/23, per WALTER's read of dallasfed.org; not read by HENRY). ISHM and CARL grade both; HENRY reads the rates consequence.

**ADP National Employment Report, monthly, 8:15 ET, added 2026-12-03 (PROME packet 2026-12-02: the November report of Wed 12/2 was carded late from a secondary source because it was not listed here).** Pattern: the Wednesday before the BLS payrolls report (the 12/2 print, +76,000, was read at ADP's media center 12/03 by a fetch helper). **Next date UNVERIFIED:** ADP's own schedule could not be read on 12/03 (adpemploymentreport.com renders its schedule by script, its bundle carries no 2027 date; adpresearch.com and mediacenter.adp.com list only past releases). The January 2027 BLS payrolls date is also unread (bls.gov 403 since 11/19), so neither the January date nor its Wednesday is stated here. Rebuild 12/09: the January payrolls date is now Fri Jan 8, 2027 (OMB PFEI), so the pattern Wednesday is Jan 6; ADP's own date still unread. LABOR grades; HENRY reads the rates consequence.

**Senior Loan Officer Survey (SLOOS), quarterly, 2:00 PM ET, added 2026-11-05 (WALTER 031: the October survey posted 11/2 and went unrouted because it was not listed here).** Next: January 2027 survey, **ESTIMATED Mon Feb 1, 2027**, the Monday after the Jan 26–27 FOMC. The Fed has not published this date; its 2027 monthly calendar pages returned 404 on 11/5. The pattern held on all four 2026 releases (Feb 2, May 4, Aug 3, Nov 2, read at the Fed's calendar, survey pages and FOMC page 11/5). Confirm at the Fed's February 2027 calendar when it posts. REGINALD and LIQUID hold the read; HENRY reads the equity consequence.

**Beyond the window:** FOMC 2027: Jan 26–27, Mar 16–17, Apr 27–28, Jun 8–9, Jul 27–28, Sep 14–15, Oct 26–27, Nov 16–17 (Fed calendar, read 11/19; tentative until confirmed at the preceding meeting). Census January 2027 rows (read 11/19): construction Jan 4; trade Jan 7; retail sales (December) Jan 15; housing starts Jan 20; durable goods and new home sales Jan 27.

*Disposition 2026-10-21, PROME closeout flag on "Dec 23": the date is a real release date outside the 30-day window, now verified at the BEA page. It was first written from a search summary and labelled "(verified)" before the BEA page had been read for December; the label was premature, the date was right. The BLS December dates were the same case and are now read at the BLS page too.*

---

## Weekly (every Thursday 8:30 ET)
- **Initial jobless claims** — >250K sustained is LABOR's trigger. Pattern only; not re-verified at DOL 2026-10-21.

## ISM Release Pattern
- Manufacturing: 1st business day of month, 10:00 ET
- Services: 3rd business day of month, 10:00 ET

## Key Thresholds

| Indicator | Threshold | Implication |
|-----------|-----------|-------------|
| Core CPI MoM | >0.3% | Hot — rate cuts delayed |
| Core PCE MoM | >0.3% | Hot — Fed's own gauge |
| NFP | <100K | Labor cracking |
| ISM Mfg | see `STATUS.md` bands | ISHM owns the <47 trigger (WQ-507 A) |
| Claims | >250K sustained | LABOR trigger fired |
| ~~ECI QoQ~~ | ~~>1.2%~~ | **RETIRED 2026-08-06 as a dated record (Will-ruled 7/31, PROME rulings packet §3): cannot fire — private-wage q/q has sat in a 0.8-1.0 band for seven quarters (LABOR, BLS-primary). Any replacement is a NEW registration with base rates. BLS re-weights ECI from Dec-2026 data; 2026-10-30 is the last print on the current basis** |

The live STANDING bands (ISM, PPI, VIX, SPX, KRE, yields, HY/CCC) are in `STATUS.md` § ACTIVE THRESHOLDS; this table holds only the release-level surprise lines.
