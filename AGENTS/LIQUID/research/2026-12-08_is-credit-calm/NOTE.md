# Is credit right to be calm? LIQUID, Tue 2026-12-08

**Asked by:** Will, 15:03 ET 12/08 in PROME's chat ("Lets look into this as well"), on ORACLE's prediction-market report (`AGENTS/ORACLE/analysis/2026-12-08_prediction-market-movement-report.md`). DOCKET line 1525. Research only; no gate, threshold, score or prediction changed.
**Written:** 2026-12-08, from 15:05 ET (`date`). Data reads 15:05 to 15:10 ET. Reproduce: `hist.py`, `hist2.py` in this folder (yfinance and FRED; `.venv`).

## 1. The 12/07 credit cell, by my own rules (FRED first-published, `fred_fetch_vintage`, read 15:06 ET 12/08)

| Tier | 12/04 | **12/07** | d/d | 15-session change, percentile of 3-year history (latest-revised, `transmission_check.py --asof 2026-12-07`) |
|---|---:|---:|---:|---|
| HY | 355 | **363** | +8 | +40, 94th |
| BB | 210 | **217** | +7 | +31, 94th |
| B | 388 | **399** | +11 | +55, 97th |
| CCC | 1,358 | **1,364** | +6 | +48, 81st |
| IG | 94 | **96** | +2 | +7, 92nd |
| BBB | 118 | **121** | +3 | +10, 93rd |
| CCC − B gap | 970 | 965 | −5 | 33rd (d/d 17th) |
| B − BB gap | 178 | 182 | +4 | 96th |

Read: the widening is led by the middle of the market (B and BB), not by the weakest names (CCC). That is a repricing of ordinary high-yield borrowers, not a default scare in the tail. HY 363 is the second-highest close of 2026 (high 377 on 11/25; low 260 on 8/28).

| Gate / test | Letter (short) | 12/07 state |
|---|---|---|
| GATE-HY-REKILL | HY < 260 on two first-published observations | **NOT FIRED**, 0 of 2 through 12/07 (363, 103 above) |
| GATE-LIQ-069 L1 | BB > 220 while CCC flat (5-session CCC change within ±15) | **NOT FIRED**: BB 217, **3 bp under**; CCC 5-session −7 = flat **YES** (first time this episode the CCC half is met; on 12/04 it was −51) |
| GATE-LIQ-069 L4 | a cohort name −15% in a session with HY +5 or more | **NOT FIRED**: HY +8 (YES); worst APLD −9.04% (no name at −15%) |
| GATE-LIQ-069 L2 / L3 / L5 | CoreWeave 5Y CDS / new-issue concessions / Oracle fallen-angel | L2 stands (fired 9/26; latest graded 1,211 clean [12/04]; the 12/07 DTCC file is owed Thu 12/10, DOCKET line 1497, not read here); L3 NO_INSTRUMENT; L5 nothing new reached me. Legs fired: still 3. No new consequence |
| RED decoupling test | BB new high above 229 with VIX below 35.89, or BB wider on an S&P up day | **NOT MET**: BB 217 < 229; S&P fell on 12/07 (7,297.07 to 7,222.54, −1.02%, raw close) |
| GATE-LIQ-072 leg 2 | IG > 94 | IG 96 is above the line again; the leg already FIRED 11/20 and its consequence was taken 11/24; a repeat observation adds no new consequence under the letter as I hold it. HY − IG 267 vs < 180: no |
| GATE-LIQ-076 W3 | MOVE > 85 while VIX < 20 | **NOT MET** 12/07 (VIX 23.26 close) and 12/08 intraday (VIX 21.79). Window 12/01 to 12/14 still 1 of 3. W2 as-of 12/02 due Thu 12/10, W1 as-of 12/08 Fri 12/11 (not pre-graded) |
| GATE-LIQ-079 | SOFR99 − IORB ≥ +30 on two consecutive non-calendar days arms | **NOT ARMED**: +9 bp [12/07] (99th 3.99, IORB 3.90; NY Fed API read 15:09 ET), 21 bp short. Standing repo 12/08: $0 (08:15), $0.106B (13:30); 12/07 $0.008B. Reverse repo 12/08 $0.481B |
| Reserves / TGA (H.4.1 as-of 12/02) | reserves < $2.8T | $2,905.4B, $105B above; TGA $962.7B. Next H.4.1 Thu 12/10 |

**SHADE's T-SHADE-01** read MET at the 12/07 close using my 12/04 cell (355). The 12/07 cell (363) is also above its 280 level line; the 12/07 cell does not weaken its grade. SHADE's call, not mine.

## 2. How unusual is the gap? (history)

**Basis:** HY = ICE BofA HY OAS. 1996-12-31 to 2026-03-31 from VIOLET's frozen FRED download (`AGENTS/VIOLET/workbook/hy_oas_fred.csv`, FROZEN 7/11, latest-revised as of its pull; used here as history only, never current), 2026-04-01 onward first-published FRED. FRED itself now serves only about three years. Equity = yfinance adjusted closes (^SOX index, ^GSPC). Drawdown = close against the trailing 252-session high. Days after 2026-06-01 excluded from the reference sets.

**Now (12/07 cell; 12/08 intraday equity):** SOX index −38.6% under its 52-week high (SOXX −39.9%; Nvidia −45.3%), S&P 500 −7.6% (−7.1% intraday 12/08), Nasdaq −12.9%; HY 363, 103 bp above its 12-month low.

| Yardstick | Reference days (1997 to May 2026) | HY level: median (10th to 90th) | HY rise over its 12-month low: median | Share of reference days with HY at or below today's |
|---|---|---|---|---|
| **Chip stocks 35% to 45% under their high** | 353 days; years 1997-98, 2000-04, 2008-09, 2022-23, 2025 | 684 (329 to 1,257) | 218 | level: **17%**; rise: **25%** |
| **S&P 500 5% to 9% under its high** | 848 days, 27 years | 481 (340 to 690) | **100** | level: 20%; rise: **51%** |
| **Concentrated: chips ≤ −35% while S&P within 10%** | 99 days: 1997-98, 2000, 2004 only | 337 (294 to 773) | 89 | — |

First-crossing episodes (SOX first close 40% under its running record): 1998-06 HY 324 (at the chip peak 258; LTCM later took it to 543 within 90 days, a separate shock); 2000-10 HY 687 (516 at the peak; 936 within 90 days, S&P followed to −17%); 2022-09 HY 512 (302; 550); **2026-11-20 HY 376 (265 at the 6/22 chip peak)**.

Concentrated episodes, what came next (HY max within 90 days): 1997-12 288 → 316; 2000-09 665 → 913 (S&P then −17%); 2004-09 389 → 396. One of three followed hard, and in that one the broad market followed the chips.

**Read.** By the chip-stock yardstick credit is in the calmest quarter of history. By the broad-market yardstick it has moved **exactly** as much as usual: HY is 103 bp off its low against a median of 100 for an S&P 5% to 9% down. Credit is pricing the market it lends to, which is mostly not chips. The live path shows it: HY sat at 266 to 280 from June to late September while chips fell 15% to 29% with the S&P near its high; HY moved only when the S&P started falling (October onward).

**The two readings.** "Concentrated sector, little HY debt" is favoured: AI builders are 0% of the rated-CCC fund (XCCC, 12/02) and the widening is BB/B-led, in step with the S&P. "Credit lags equity" is not ruled out: the reference sets are small and overlapping (three concentrated episodes, one per era), and the B − BB gap at the 96th percentile says the middle tier is repricing faster than usual. **What separates them:** credit widening on days the S&P does not fall. That is exactly RED's test (BB wider on an S&P up day) and GATE-LIQ-069 L1 (BB through 220 with CCC flat). If both stay unmet while the S&P holds, the concentration reading holds. My lean: about 60/40 for concentration over lag (unscored).

Caveats: (1) overlapping days, hand-set bands, small episode count; (2) the frozen file is latest-revised as of mid-2026, not as-first-published; (3) SOX ^SOX history and SOXX differ slightly; (4) a −7% S&P in a hiking cycle may not be the same as one in a cutting cycle; no rate-regime conditioning was done.

## 3. Transmission map (what my instruments show today)

| Point | Instrument | Reading, date | Distance to its line |
|---|---|---|---|
| (a) AI builders, CoreWeave | DTCC 5Y CDS (`crwv_cds_grade.py`) | 1,211 clean latest by 16:00 ET [12/04]; 12/07 file owed Thu 12/10 (D:L1497) | 11 bp over TERRY's 1,200 card line |
| (a) CoreWeave equity | CRWV | $45.37 +0.30% [12/08 15:07 ET, intraday] | $2.63 under the card's $48.00 green-close leg |
| (a) CoreWeave loan | 424B2 12/07 | "in the process of entering into" the $4.3B loan; S+300 at 98.75 is a newsletter claim (WALTER 20261207-018 #3) | unconfirmed |
| (a) Oracle | ORCL equity; CDS history KB-LIQ-158 | $96.65 +1.96% [12/08 intraday]; banks shopping slices of its $18B Jupiter loan, HSBC sold about $300M in the mid-80s earlier (Semafor via relays, WALTER 018 #2; claim) | L5 fallen-angel: no new agency action seen |
| (a) AI new-issue | Octus via search (secondary) | Applied Digital $3.5B HY bond premarketing paused (about late October); Nexus $15B package postponed, first tranche projected January 2027 | L3 NO_INSTRUMENT; this week's AI calendar UNKNOWN |
| (a) rated CCC | XCCC holdings [12/02] | AI builders 0%; cable/telecom/media 18.27%; software 6.30% | composition, not a line |
| (b) Strategy's own credit | preferreds, yfinance closes | STRC $90.54 [12/07 close; 12/08 intraday same], built to trade near its $100 face value, December rate held at 12% (Strategy site; Saylor 11/16 via Bitcoin.com, secondary) ⇒ about 13.3% current yield; was $98.82 [12/02], low $87.06 [12/04]. STRF $90.11, STRK $53.09, STRD $56.93 [12/08 intraday] | STRC 9.5% under par: Strategy's own short-duration paper is priced as stressed credit while the crowd's bankruptcy market is 2.1 (ORACLE). Converts: TRACE-gated, not visible |
| (b) Stablecoin redemption | 4-week bill (DTB4WK), reverse repo, SOFR distribution | 4.10 [12/04] vs IORB 3.90 (+20, prices the hike; 4.10 to 4.13 for two weeks); RRP $0.48B [12/08]; SOFR 1st-to-99th spread 13 bp [12/07] | no bill dislocation; a redemption wave would show first as bill yields jumping beyond hike pricing and SOFR's tails widening; I cannot see stablecoin flows themselves |
| (c) Dealer / funding | 079 legs, SRF, reserves | SOFR99 − IORB +9 [12/07]; SRF $0.106B [12/08]; reserves $2,905B [12/02] | 21 bp to arm; $50B signal line; $105B above $2.8T |
| (c) Dealer positions | NY Fed PD (W2) | as-of 11/25 NOT MET; as-of 12/02 due Thu | — |
| (d) Primary market | search, WALTER cards | **This week UNKNOWN** (no December edition of a weekly tracker found; search-not-found). Week to 12/04: non-AI deals priced, AI deals stalled, no freeze (my 12/04 grade). Citigroup guided Q4 investment-banking revenue about −10% y/y (WALTER 016; GIBBS owns) | — |
| Private credit / BDCs | — | BROCK's (Thu 12/10). BIZD $11.91 [12/08 intraday], under the $12.50 line | hand-off |
| Insurers | — | SHADE's (Brighthouse buyer failed to show committed financing; Athene lending $526.6M to Apollo Debt Solutions per SHADE's dig) | hand-off |

## 4. No Fed help: where a wobble shows first

Ordered by distance today: BB 217 vs 220 (3 bp; 069 L1, CCC half already met) · IG 96 vs 94 (already over) · HY 363 vs its 2026 high 377 (14 bp) and vs 400 (37 bp; LIQ-08) · CoreWeave CDS 1,211 vs 1,200 (over) · STRC 9.5% under par · SOFR99 − IORB +9 vs +30 (21 bp) · SRF $0.1B vs $50B · reserves $105B above $2.8T. The reverse repo is empty ($0.5B), so reserves are the only buffer; a hike moves IORB with SOFR, so the reset itself is not a spread move (the gate is date-matched). A hike raises refinancing cost for B and BB issuers: the tier already leading.

## 5. Forward view to year-end (unscored except the registered rows)

- **Base (about 60%):** HY 340 to 395 through 12/30, moving with the S&P, not the chips; funding calm outside the 12/15 and 12/31 calendar dates.
- **Credit catches up (about 25%):** HY 400 or more by 12/30. Base rate: from HY 330 to 400 after a +25 to +55 run over 15 sessions, HY rose 37 bp or more within 16 sessions on 39% of days (n=160, overlapping, 13 years); unconditional 20%.
- **Relief (about 15%):** HY at or under 330 by 12/30.
- **LIQ-08 (HY ≥ 400 by 12/30, registered 10%) and LIQ-09 (≤ 320 on 12/30, registered 38%)** stay frozen; no rule of mine re-marks them. Registered fresh today I would write about 25% and about 10%.
- **What would tell me credit has started to follow:** BB wider on an S&P up day (RED's test; the 12/08 cell posts 12/09 and the S&P is up intraday 12/08); BB through 220 with CCC flat (069 L1); HY through 377; a named high-yield deal pulled outside AI; SOFR99 − IORB at IORB + 20 on an ordinary day; a standing-repo draw of $10B or more off a settlement date; STRC under $87 (its 12/04 low).

## 6. Could not establish

- Strategy's convertible bond prices (TRACE-gated); stablecoin flows; whether a stablecoin break would hit bills before repo (inference only).
- This week's high-yield and loan calendar (search-not-found for December).
- The CoreWeave 12/07 DTCC file (owed Thu, not read: no pre-grade).
- Rated-CCC composition refresh (last 12/02).
