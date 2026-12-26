# AEOLUS STATUS

**Last Updated:** 2026-12-26 09:25 ET (PROME wake D:L1788: tide grade, St. Johns, mail; KB-443…446. Other channels stand as read 12/24 09:47 and 10:50 ET, KB-432…441.) Earlier entries: `git log -p -- AGENTS/AEOLUS/STATUS.md`. **Rotated 11/27: the prior file is verbatim at `archive/STATUS_ARCHIVE_2026-11-27_full-pre-rotation.md`** (crc in its banner).
**Status:** 🟠 **Floods LIVE, no score consequence.** **North Florida:** Pinetta forecast **84.3** ft Tue vs major 83; CORAL owns (KB-445). **St. Johns** falling: Sanford **8.00** [12/26], no line forecast. **CA king tides: no record; my 12/21 ~80% call failed** (KB-443, provisional). 🔴 **C6 4:** Mead 1,042.10 [12/23]; agreement a finished DRAFT, Arizona Legislature expected to act in early January, so **RED on 1/1/27 ~97% unscored** (KB-432); band ORANGE today. 🟡 **C5 2:** Memphis 10.96, forecast fall now slower (8.6 on 12/31); Rhine clear (KB-434). ⚪ C1 1. 🟡 C2 2. 🟡 C3 2: Henry Hub $2.70 [12/22].
**Class:** Market-agent (climate → economy) · **Self-level:** L4 (fleet-map grade per DAEDALUS L5 confirm-read 12/02; L5 re-read pending)

> Data is primary-sourced and dated below. Per Critical Rule #3, verify against the primaries (CPC/NHC/USBR/WSV/ACP/NIFC/NWPS/CO-OPS) before any trade use. No naked numbers.
> **STATUS budget: 32,550 B (`READ_CAP.md`); keep under 70% (22,785 B) after the 11/27 rotation · <250 lines.** Measure with `PROME/tools/measure.py`. **Rulings that still govern:** `wksst9120.for` is the sole weekly ENSO figure (KB-088); CPC prose quotes the RELATIVE monthly index, never "weekly" (KB-181) · §C6 "USBR's path projects a breach" is SATISFIED-AT-WRITE-TIME, never a live leg · **SLOTS ≠ TRANSITS** · grade the Rhine on **UNROUNDED** means only · Mississippi on **UTC-day** means (KB-159) · NHC intensity in **KNOTS as stated** · coastal record = above BOTH NOAA top-ten and the 6-min series; between = name the basis (KB-335).

---
## CONVERGENCE MATRIX

| # | Channel | Score (1–5) | Local state | Independence | Key Signal | Upgrade Trigger |
|---|---|:--:|---|---|---|---|
| C1 | Insurance / reinsurance | **1 ⚪** (2→1 12/02) | season over; bear-kill met 11/30 | El Niño root (suppress) | final ACE 19.5325 = 15.93% of 122.58, 10 NS / 1 H / 1 MH; AEO-01 HIT (KB-355); Isaias DR-4955-FL IA all 8 counties (KB-276) | →2 on the 1/1/27 renewal (ROL >+5%, AEO-03) or a >$10B insured cat; season re-arms June 2027 |
| C2 | Agriculture / food | **2 🟡** | El Niño crop: SA maize (2027 harvest) | drought root w/ C4; Hormuz fertilizer = second root (KB-209), count once | USDA 12/10 WASDE: SA corn 15,000 kt = −8.65% vs 16,421; Aus wheat 32,500 = −5.98%; both unchanged, NOT FIRED (KB-377) | **→3:** SA ≤13,958 kt (−15%) OR Aus ≤−15%, each WASDE (next ~1/12/27) · **→4 (WQ-737/738):** both regions at −15% in one USDA reading AND FAO cereals ≥+20% y/y on 2 straight first prints (PROVISIONAL) |
| C3 | Energy demand | **2 🟡** | winter heating; shoulder season | El Niño root (w/ C1/C6) | CPC 12/17 JFM leans warm, 50–60% Great Lakes and Northeast (KB-423); 10 hPa 60N +23.22 [11/23 00Z], rebuilt (KB-309); 30-d HDD to 11/27 MidAtl −21.6%, ENC −22.2%; Henry Hub $3.29 [12/15] vs WQ-736 line ~$4.5 [12/08], run 0 | **→3:** DJF 30-d MidAtl/ENC HDD ≥0% vs 1991-2020 OR EEA2+ weather-caused OR **summer (WQ-924 A): US 30-d CDD ≥+15%, windows ending 7/15–8/31; exit <+10% for 4+ sessions; contribution ends after 8/31** · **→4 (WQ-736):** HH spot ≥1.5× prior-60-day median 3 straight days Nov–Mar AND CPC 7-d HDD ≥+10% within 7 days before (in-sample, 6 of 29 winters; counts only from 11/23) |
| C4 | Property / physical | **2 🟡** | fire cool; **flood leg LIVE in FL and CA, not a band input**; loss leg Isaias $1–4.5bn | fire = drought; Isaias = SAME event as C1; king tide = wind + SLR root; CA storm = El Niño root | FL St. Johns crests 11/21–12/03 above record at Sanford and DeLand, Sanford 8.00 [12/26] and falling (KB-353/445); CA king tides 12/23–25 set no record (KB-443); north Florida river floods 12/23–30 (KB-435/445); DR-4957 PA-B in Volusia and Seminole, Lake none [OpenFEMA 12/02]; CA 12/01 burn-scar flash floods, no loss figure (KB-354); CA 11/24–25 tide records (KB-338/339); Gallagher Re 9M 71.9% of 10-yr; Aon 9M $91bn (KB-251); NIFC PL 1 | Q3 cat tally ≥110% OR a >$10B insured cat OR PL ≥4 |
| **C5** | Supply chain / logistics | **2 🟡** (3→2 12/10; 4→3 11/22) | Rhine recovered; Panama eased; Mississippi forecast fall did not come | European basin own root; Mississippi = US-interior drought (w/ C2); Panama = ENSO (w/ C6) | Memphis 14.5 [12/17] after a +16.02 crest; fc 13.1 (12/21), +6.6 (12/28), +1.4 (12/31) vs −8 low reference; St. Louis barge 509.7% [wk 12/15]; Kaub 198.00 [12/16] high (KB-426); Panama draft 50.0 ft, 49.0 from 12/27 (KB-387) | **→5:** Rhine 40/180 test passing again · ⛔ no Mississippi level is a trigger (9/18) · **→3:** judgment, an observed Memphis fall toward −5 with barge rates turning up, or a Rhine low-water relapse |
| C6 | Water scarcity / allocation | **4 🔴** | physical band ORANGE (Mead 7.10 ft above 1,035 [12/23]) · **agreement band ORANGE from 12/02** · score 4 (judgment) | El Niño Western hydrology; Powell↔Mead ONE system | Mead 1,042.10 [12/23]; agreement a finished draft, unsigned, Arizona vote expected early January (KB-432); **MWD 12/08 Board Summary Report: item 8-7 conditional authority to execute (AEO-18 HIT, KB-401)**; **Dec 24MS: Mar-27 1,036.29, Apr 1,028.64, min 1,017.06 Jul-27; Hoover 313–322 MW May–Sep 2027 (KB-421)** | **→5:** §C6 legs below; leg 1 projected to fire April 2027 on the Dec path (my unscored odds ~70% by 4/30, ~88% by 6/30; KB-422) |

**Composite: 13/30 · kill rules fired 1 (C1) · confirm rules fired 0** (see triad). Conservation: 1+2+2+2+2+4 = 13. C5 3→2 on 12/10: the forecast Mississippi fall that held it at 3 did not come (KB-378). C1 2→1 on 12/02, forced by AEO-01 HIT and the C1 bear-kill met at season end (KB-355). ⚠️ Isaias is ONE event for C1 and C4. ⚠️ C6 held at 4 on the regulatory/legal leg, not on water; no December test stands. C5's 11/22 hold at 3 rested on a forecast Mississippi fall; observed Memphis rose instead, so it went to 2 on 12/10 (judgment, no grade).

---
## 🔴 UPGRADE TRIGGERS — live rules

**C1:** Isaias graded NOT FIRED 10/09 (90 kt vs ≥96 kt, KB-189). **Season ended 11/30: the C1 kill FIRED, exit leg 2 is spent; the long-RNR vehicle (TRADE.md row 1) is STOOD DOWN until the 2027 season opens (June 2027).** Next C1 test: the 1/1/27 renewal (AEO-03).

**C5 →5 — NOT FIRED since the window ending 11/13** (fired 11/04–11/12, first fire of the 40/180 key). Rule: Kaub ≤40 AND Duisburg-Ruhrort ≤180 cm, 3 most recent complete days (unrounded, ≥90 readings). Exit/re-entry = the same test. **"European low water ended" (WQ-741 A): RECORDED 2026-11-27** — Kaub daily mean ≥77 cm on 10 complete days 11/18–11/27 (94.6 → 197.6 cm, 96 of 96 readings each; KB-343). The grade is spent until a new 40/180 fire. Kaub falling: 152 cm 19:30 CET 11/29. Daily rows → `water/workbook/SERIES.tsv`.

**C6 →5 — enter on ANY leg, exit by the door you came in**
| Leg | Enter | Exit | State |
|---|---|---|---|
| 1 economic | Mead ≤1,035 ft (REALISED) | ≥1,045 × 5 d | 1,042.10 [12/23] NOT FIRED; Dec 24MS projects 1,028.64 end-Apr 2027 (projection, not graded) |
| 2 regulatory | Most Probable 24MS Mead <1,010 in 12 mo while Guidelines in effect, else <1,000 (KB-205); **line today 1,000** | next min ≥ line +10 | **Dec 24MS min 1,017.06 (Jul 2027) NOT FIRED; 17.06 ft above 1,000, 7.06 above 1,010** (KB-421); January study re-grades (~1/15, estimated) |
| 3 operational | REALISED Powell ≤3,510, never a 24MS table (KB-143) | ≥3,520 × 5 d | 3,541.92 [12/22] NOT FIRED |

**Milestone band (KB-205):** Y = LB agreement unexecuted ≤60 d before 1/1/27 (from 11/02) · O = ≤30 d (from **12/02**) OR a PI motion in *Nevada v. Burgum* · R = unexecuted at 1/1/27 OR a court vacates/enjoins. **State: 🟠 ORANGE since 12/02** (unexecuted ≤30 days out; YELLOW 11/02–12/01; KB-356). No PI motion found (search, not docket-verified: CourtListener needs an account). MWD board item 8-7 on 12/08 (committee 12/07): **retitled 12/04, 'Lower Basin Colorado River Interim Operating Plan Agreement for 2027 and 2028'; staff seek CONDITIONAL execution authority (MWD cap 818,400 AF of California's 880,000 AF; LB total 2.5 MAF over 2027-28); final terms not agreed, negotiations continue after 12/08, intra-California terms to the board January 2027 (KB-363)**; **12/08 vote: MWD's Board Summary Report (posted 12/11) records 'Authorized the General Manager to execute the Lower Basin Agreement for 2027–2028 … if' seven terms hold, incl. (d) ICS continues between Mead 1,025 and 1,000 ft — AEO-18 HIT (KB-401).** Release (dated 12/09, KB-371): the board agreed to contribute 818,000 AF over 2027-28 contingent on Lower Basin agreement conditions (Mead ICS access, no-precedent confirmation, a seat at later talks); MWD 409,000 + CVWD 31,000 AF/yr = California's 440,000; the release does not say signed. Legistar action record not read (Akamai block page 12/10 = stop)**; CAP 12/03 board outcome not found by my search; no PI/TRO reported; federal answer due 12/10: no report of it found by one search at 12:4x ET 12/10, not docket-verified (KB-379); absent a deal §5.3.A.3 Secretary sets the split, §5.4 no new ICS after 12/31/26; 1.25 maf CY2027 cut proceeds (KB-283/291/307).

---
## LIVE CHANNEL READS

| Ch | Metric | Current | As-of | Band | Source |
|---|---|---|---|---|---|
| ENSO | Weekly Niño-3.4 | **+3.6** [16DEC] (+3.6 09DEC); Niño-3 +4.9, 1+2 +6.0, 4 +1.4 (KB-434) | 16DEC | 🔴 | `wksst9120.for` |
| ENSO | ONI · RONI | ONI SON **+2.73** (record SON; ASO rev. 2.51) · RONI SON **+2.15** (ASO rev. 2.01) · Nov monthly +3.20 (Oct +3.25); RONI record +2.40 (1982-83) (KB-392) | SON | 🔴 | CPC files (KB-240) |
| ENSO | CPC odds | Advisory; strong-to-very strong >81% through JFM 2027, peak in 1–2 months; **historic (RONI ≥2.5) NDJ cut to 1 in 4** (was ~60%, 11/12); Nov relative Niño-3.4 +2.3 (KB-181 basis); next 1/14/27 (KB-372) | 12/10 | 🔴 | CPC ensodisc |
| C1 | Basin + ACE | **season final** ACE 19.5325 = 15.93% of 122.58; 10 NS / 1 H / 1 MH; no deck after bal10 (KB-355) | 11/30 | ⚪ | ATCF b-decks |
| C1/C4 | Loss leg | Isaias $1–4.5bn industry (never average); FL OIR 68,071 claims / $735.5M [11/06] = CORAL's number; Aon 9M $91bn, no event ≥$10bn, European drought >$8.5bn; 1/1/27 expectations −7.5% to −20% (KB-251/252/276) | 11/06 | 🟡 | SECONDARY |
| **C4** | 🟠 **Floods (FL rivers, CA coast)** | **St. Johns (KB-445):** Sanford **8.00** [13:30Z 12/26], DeLand 5.90, Astor 4.07, Cocoa 16.43; forecast (13:29Z) falls to 7.5 / 5.5 / 3.9 / 16.1 by 1/2; lines 9.0 and 9.5 neither met nor forecast; 0 apartment/condo hits in 24 FL alerts. **North Florida (CORAL owns):** Pinetta 63.78, fc **84.3** Tue vs major 83; Concord 42.27, fc 43.1 today vs 44; Marianna 23.37, fc 24.6 Sun vs 26; Bruce 16.74, fc 19.0 Sun vs 20. **Crests on record (KB-362):** Sanford 9.24, DeLand 6.51, Astor 4.47, Cocoa 18.77. **California king tides 12/23–25: no new high at any gauge** (preliminary; short by 0.28–0.33 ft in the south, 0.59 at SF, 0.47 at Arena Cove; KB-443). **Standing highs, 6-min, ft MLLW:** San Diego 8.654, La Jolla 8.114, LA 8.194, Santa Barbara 8.209, SF 8.663, **Arena Cove 9.029 (verified; was 9.216 preliminary, KB-444)**, North Spit 10.359, Crescent City 10.663. Impacts: roads, waterfronts, municipal piers. FL 2026 tide days at NWS moderate are the most on record at Key West 9, Virginia Key 14, Lake Worth 14 (KB-411); CPC JFM wet odds FL peninsula 80%, S. Calif. 70% (KB-423) | 12/26 | 🟠 | NWPS · CO-OPS · NWS |
| C2 | Crops | USDA 12/10 WASDE SA corn −8.65%, Aus wheat −5.98%, unchanged (KB-377); SA CEC maize area −12.37% y/y (KB-224); FAO cereals **113.6, +7.6% y/y [Nov, released 12/04]** (Oct 116.8; KB-364) | 11/10 | 🟡 | PSD · CEC · FAO |
| C2 | Drought | CONUS D1–D4 **32.44%** (34.06 → 32.67 → 32.44), D4 1.61 (KB-434) | valid 12/22 | 🟡 | USDM |
| C3 | Outlook · vortex · HDD | **CPC 12/17 JFM: above-normal odds 50–60% Great Lakes and Northeast; JFM HDD vs 1981–2010 MidAtl −7.3%, ENC −6.1% (KB-423)**; 30-d HDD MidAtl **−18.9%**, ENC **−14.9%** [to 12/22]; est. −21.6 / −17.9 for the 12/30 window (KB-438; report only until 12/30); Henry Hub $3.29 [12/15], run 0; 10 hPa 60N **+46.9 m/s** [12/24], forecast to weaken to ~27–30 by 1/1 then rebound, no reversal (KB-439) | 12/17 | 🟡 | CPC · FRED · NOMADS |
| C5 | Rhine + freight | Kaub daily mean **198.00**, Duisburg **421.09** [12/16]; falling: Kaub 148.98, Duisburg 326.68 daily means [12/23] (KB-434); 40/180 NOT FIRED; low water ENDED 11/27 (KB-343/426); Contargo not re-read | 12/21 | 🟢 | PEGELONLINE |
| **C5** | 🟡 Mississippi | **Memphis +10.96 [13Z 12/24]; NWPS fc (12/23) 8.6 on 12/31, −1.8 by 1/20; St. Louis barge 507.8% [wk 12/22] (KB-434).** Prior: +15.96 [16Z 12/15], crest +16.02 [11Z]; NWPS fc (16:02Z 12/15) 13.2 on 12/19, 14.1 on 12/21, +5.6 on 12/28, −2.2 by 1/11 (KB-406); lowThreshold −8; observed autumn low −5.79 [21Z 11/27]; **levels only, NO GRADE**; St. Louis barge **506.6% = $20.21/t [wk 12/08]** (515.9 12/01, 519.6 11/24; same week 2025 453.6, 2022 805.6); Cairo-Memphis 428.1% (KB-378) | 12/15 | 🟡 | NWPS · USDA AMS |
| C5 | Panama | **draft cut 50.0 → 49.0 ft effective 12/27 (A-44, 12/02: projected Gatún levels, low November rain)**; Gatún 86.22 [12/22]; transits Oct 33.19/day (Nov not found); slots 34/day; press 12/15: canal weighing 32 in Jan–Feb, lake ~84.4 ft by early Feb, no ACP advisory found (KB-312/387/427) | 12/15 | 🟡 | ACP |
| — | Other rivers | Danube 0 of 44 below LKV [12/10] but LKVs reset to the 2026 record lows (closest Apatin +9 cm); Contargo Kaub €300/20′ on 12/09, none 12/10 (KB-388); **Paraná restored (INA): Rosario 4.85 m [12/15], HIGH, 0.15 m under alert 5.00; Yangtze restored: Hankou 16.74 m, Datong 6.90 m [12/16 06:00 CST], no reference registered (KB-413)** | 12/15 | 🟡 | ArcGIS · Contargo |
| **C6** | 🔴 Mead · Powell | Mead **1,042.10 [12/23]**; Powell **3,541.92 [12/22]**; December 24MS as in §C6 (KB-421); WY2027 Powell inflow forecast 119% of average; my 12/15 evening line that the study was not posted was wrong (posted 15:34 ET, KB-428) | 12/16 | 🔴 | USBR 921/919 |

---
## EXIT / INVALIDATION — standing rule | state | FIRED?  (re-derived 2026-12-02 from the THESIS.md flip lines, on DAEDALUS sweep #6)

**Side:** KILL = the bear-kill (the channel dies); CONFIRM = the bull-confirm (the channel fires). Kill lines live in `THESIS.md` (C1 :25 · C2 :40 · C3 :54 · C4 :69 · C5 :89–93 · C6 :112–114); this table carries their state.

| Ch | Side | Standing rule | Current state | Verdict |
|---|---|---|---|---|
| C1 | KILL | ACE <90% normal + no major US landfall by 11/30 | final ACE 19.53 = 15.9%; Isaias Cat 2 only | **FIRED 11/30** — channel-kill; thesis migrates to C2/C3 (KB-355) |
| C2 | KILL | DJF ONI ≥1.5 AND SA corn >13,958 kt at 5/12/27 WASDE AND Aus final >−15% | in window | NOT FIRED (live to 5/12/27) |
| C3 | KILL | MidAtl AND ENC 30-d HDD <0% vs 1991-2020, 4+ sessions, windows ending Dec 30–Feb 28 | −20.6% / −19.3% [to 11/30], out of window | NOT FIRED (opens 12/30) |
| C4 | KILL | cat-loss <110% AND non-renewals stable 2+ qtrs | leg 2 has no instrument (KB-235); kept as is, Will WQ-892 A 12/10 (KB-390) | CANNOT-FIRE |
| C5 | KILL, European rivers | Kaub ≥ GlW (77–78 cm) 10 days AND Rhine spot freight <€40/t | river half met 11/27 (KB-343); no €/t source; kept as is, Will WQ-892 A 12/10 (KB-390) | NOT GRADEABLE as written |
| C5 | KILL, Panama | transits ≥32/day sustained AND no draft restriction | Oct 33.19/day, draft 50.0 ft (KB-312); one month, "sustained" not shown | NOT FIRED (leg met on one read) |
| C5 | KILL, pass-through | ⛔ RETIRED 12/10 (Will 15:46 ET; KB-384): CARL's instrument, never measurable here | — | RETIRED |
| C5 | CONFIRM | Kaub ≤40 AND Duisburg ≤180, 3 complete days | 124.95 / 312.79 [12/01] | NOT FIRED · low water ENDED 11/27 |
| C6 | KILL | Mead ≥1,045 × 5 d AND Most Probable 24MS no breach of 1,035 in 12 mo | 1,042.10 [12/23]; Dec 24MS 1,028.64 Apr-27 | NOT FIRED |
| C6 | CONFIRM | Mead ≤1,035 OR Tier-2/3 shortage OR LB agreement unexecuted at 1/1/27 OR a court vacates/enjoins | 1,042.10 [12/23]; agreement band ORANGE; the 1/1/27 leg is likely to fire (KB-432) | NOT FIRED |

**Fired: kill rules 1 (C1) · confirm rules 0.** The old single "fired count 0 of 6" mixed the two sides (DAEDALUS 11/30).

---
## PREDICTIONS
Canonical: `workbook/PREDICTIONS.tsv` (states dated in each row). **OPEN (9):** AEO-02 Niño-3.4 ≥1.5 NDJ 99% (first NDJ print, early Feb 2027, backstop 2/20; re-dated from 12/31 on WQ-980 A) · AEO-03 1/1/27 ROL ≤+5% 90% (1/15/27) · AEO-07 PJM DJF mean above normal 70% (3/15/27) · AEO-08 ≥1 PJM cold alert 65% (3/1/27) · AEO-10 Mead no breach of 1,035 by 12/31 80% (7.10 ft clear [12/23], in-window search logged 12/24 under WQ-952 A, unscored view ~99%, KB-434) · AEO-12 Panama draft ≤47.0 ft Jan–Apr 55% (4/30/27; A-44 cuts to 49.0 ft 12/27, unscored view ~65%, KB-387) · AEO-13 SA maize ≤13,958 kt 65% (5/12/27) · AEO-17 RONI OND ≥+2.50 40% (first OND print; NV 1/20/27; RONI SON +2.15, unscored view ~15%, KB-392) · AEO-19 FL DJF rain ≥9.78 in 75% (~3/10/27). **RESOLVED:** **AEO-18 HIT (12/13, 50% call; MWD Board Summary Report item 8-7, conditional authority to execute; KB-401)**; AEO-14 MISS (12/10, longest AO run 4 days, KB-370); AEO-01 HIT (12/02, KB-355); AEO-15 HIT, AEO-16 MISS (11/19); AEO-04/05/06/09/11 earlier.

---
## OPEN / NEXT — the OWED REGISTER
| # | Owed | By | State |
|---|---|---|---|
| 1 | C5 →5 watch on 40/180 each session (low water ENDED recorded 11/27, KB-343); observed Memphis vs the NWPS path and the weekly GTR barge print (re-judged 12/10: C5 3→2, KB-378; →3 line in the matrix) | each session | 🟡 LIVE |
| 3 | 24-Month Study: ✅ December graded 12/17 (leg 2 NOT FIRED, KB-421); **January study next** (~1/15, estimated; file `24Month_01_6.pdf`) | ~1/15 | OPEN |
| 4 | Colorado execution watch: ORANGE recorded 12/02 (KB-356); CAP 12/03 (outcome not found; cap-az.com pages 404; Arizona deal needs the Legislature, KB-385); MWD 12/08 conditional authority to execute, **AEO-18 HIT 12/13** (Board Summary Report, KB-401); federal answer 12/10 (no report found by search 12/10 or 12/11; public RECAP has nothing after ECF 35, KB-379/398); 12/15 search: no signing, no special session found (KB-417); **12/24: draft finalized 12/09, Arizona lawmakers expected to act early January, not December; RED on 1/1 ~97% unscored (KB-432)** | 1/1/27 | 🔴 OPEN |
| 9 | Q3 cat tally: Gallagher Re 9M 71.9% (secondary); Aon 9M $91bn; **Swiss Re 2026 preliminary $90bn, 26% under its 10-yr avg (12/16; KB-437), context, not the band series** | ~12/20 | PARTIAL |
| 10 | Paraná and Yangtze reads ✅ DONE 12/15: INA replaces FICH, the Yangtze page answers again (KB-413) | — | ✅ DONE |
| 12 | regime: IOD registered 12/15 on NOAA PSL (lags months, context only; BoM closed to automation, KB-416); CPC ENSO next 1/14/27, seasonal ~1/21/27 (12/17 issue read, KB-423) | 1/14/27 | LIVE |
| 13 | Hurricane worker proposals ✅ DONE 12/15: NHC outlook archive adopted, IEM fallback, P2 overtaken (KB-416) | — | ✅ DONE |
| 17 | AEO-13 attribution (CEC final 2026 read 11/29: 17,759,890 t, 2026 harvest, grades nothing, KB-347); next CEC = first 2027 forecast, late Feb | 2/27 | WATCH |
| 18 | King tides 12/23–25: ✅ graded 12/26 on complete-day PRELIMINARY data, no new high (KB-443). **Owed: final grade once NOAA verifies December** (monthly, no date given; rerun `sources/2026-12-26_wake/tide_grade.py`). (d) Florida Current BLOCKED (AOML block page 12/15) | ~1/15, backstop 2/1 | OPEN, PROVISIONAL |
| 19 | Water and wildfire proposals ✅ DONE 12/15: Rhine flow route works, 2026 low confirmed in flow (KB-414); Hoover release and P21 adopted; ELWIS fairway depths carry no values | — | ✅ DONE |
| 20 | Gatún at 1/1 and on each ACP draft advisory: **A-44 cuts draft to 49.0 ft from 12/27** (KB-387); AEO-12 unscored view ~65% (registered 55%) | 1/1 | 🟡 WATCH |
| 22 | Summer cooling band ✅ REGISTERED 12/17 on WQ-924 A (charter § THRESHOLDS; KB-425); first possible reading July 15, 2027 | 7/15/27 | ✅ DONE |
| 23 | NorCal 11/25 highs ✅ on VERIFIED data 12/26: Arena Cove 9.029, not 9.216, still the record; the rest unchanged (KB-444) | — | ✅ DONE |
| 24 | St. Johns: crests Sanford 9.24, DeLand 6.51, Astor 4.47, Cocoa 18.77 (KB-362); second rise easing. Wake lines unchanged: Sanford 9.5 forecast or observed, or a warning naming an apartment or condo building (Astor 4.5 and Cocoa 17.2 = wake NO). **12/26, after the front: Sanford 8.00, fc 7.5 by 1/2 (KB-445)**; re-read on a forecast above 9.0 or 3+ in of basin rain | event | 🟡 WATCH |
| 25 | Alert-vs-measurement pass ✅ DONE 11/29 (KB-348): gaps named at Rhine NfB, Mississippi notices, C3 NWS cold + PJM (AEO-08 resolver FOUND 12/15: PJM monthly System Operations Report, via WATT; KB-419), C2 FEWS/GEOGLAM; no new rule | 3/1/27 (AEO-08) | ✅ DONE, residue |
| 26 | KURA asks (`workbook/KURA_QUEUE.tsv`): 0001 and 0011 ruled 12/26. **0002 to 0006 by 1/12; 0002 (Marsh Re name) and 0006 (Panama) before the 12/31–1/1 grades**; the other 13 at the next full session | 1/12/27 | OPEN |

Closed rows (#2, #5–8, #14, #16, #21) → archives named in the 11/27 full-file rotation.
**Reader sweep 11/29, not defects:** SE FL watch outcome (SCRATCH 11/25) closed: the watch ended 01:00 ET 11/26 with no SE FL flood warning at my 11/27 or 11/29 alert reads, and station totals would grade nothing (Florida rain is CORAL's); `seismic/` dossier age is by design (event-triggered, no standing read; charter), FLOW.tsv gains rows only on a new pathway. Memo `PROME/inbox/2026-11-29_from-AEOLUS_fix-now.md`.

---
## BOTTOM LINE

**2026-12-26 09:25 ET:** Composite still **13/30**; no score moved and no trigger fired. **My 12/21 California call was wrong:** I put a Christmas tide record in the south at about 80%, and every gauge fell about 0.3 ft short (preliminary data; final grade in January). I assumed an unusual week of high water would last, and such weeks usually fade. **Florida:** the St. Johns keeps falling (Sanford 8.00 ft); the live risk is the Withlacoochee near Pinetta, forecast over its major line on Tuesday, which CORAL owns. **Colorado stays the top channel** (read 12/24, not re-read today): the agreement is very likely unsigned on 1/1/27, which turns my band RED on the calendar more than on a breakdown. Next: C3 window 12/30, the 12/31 to 1/1 grades, January study and the verified tide grade ~1/15.

*(Older bottom lines: `git log -p -- AGENTS/AEOLUS/STATUS.md`.)*
