# NOTE — which part of junk is widening since 11/27, and what would print first in a funding problem

**Written:** 2026-12-14 17:19 EST · LIQUID liquid-95f (PROME prome-95f; Will's word 17:11 ET 12/14). Frame committed BEFORE computing: `FRAME.md` (025c569049). **UNSCORED description; moves no score, letter, gate, threshold, band, forecast or card term.**

## A. Junk market since 11/27

### A1. Rating buckets (FRED ICE, first-published, `fetch.fred_fetch_vintage` output_type 4, pulled 17:15 ET 12/14; no missing dates). The 12/14 cell posts about late morning Tue 12/15.

| Series (bp) | 11/27 | 12/03 (trough) | 12/11 | Δ 11/27→12/11 | %Δ | Δ 12/03→12/11 |
|---|---|---|---|---|---|---|
| HY BAMLH0A0HYM2 | 368 | 348 | **380** | +12 | +3.3% | +32 |
| BB BAMLH0A1HYBB | 219 | 204 | 230 | +11 | +5.0% | +26 |
| B BAMLH0A2HYB | 404 | 381 | 421 | +17 | +4.2% | +40 |
| CCC & lower BAMLH0A3HYC | 1,409 | 1,350 | 1,380 | **−29** | −2.1% | +30 |
| IG BAMLC0A0CM | 97 | 93 | 99 | +2 | +2.1% | +6 |
| BBB BAMLC0A4CBBB | 122 | 117 | 124 | +2 | +1.6% | +7 |
| CCC − BB gap | 1,190 | 1,146 | 1,150 | −40 | | +4 |

**Frame test A1:** abs(ΔCCC − ΔBB) = 40 > 25 → not PARALLEL; %ΔBB − %ΔCCC = +7.1 pp > 5 → **QUALITY-LED (BB-led)**. Compression, not decompression. Sub-window from the 12/03 trough: %ΔBB +12.7%, %ΔCCC +2.2% → also QUALITY-LED.

### A2. Spread or Treasury yield
HY effective yield BAMLH0A0HYM2EY 8.42 → 8.56 (+14 bp) = OAS +12 + index Treasury component (yield − OAS) 4.74 → 4.76 (+2). DGS5 4.74 [11/27] → 4.73 [12/11]; DGS10 4.94 → 4.88. **Frame test: SPREAD-LED** (12 ≥ 2 × 2).

### A3. Sector proxies (none is an ICE sector OAS; every row is a PROXY)
Window 11/27 close → 12/14 close, yfinance raw closes (`auto_adjust=False`), dividends with ex-date inside the window added back (total ≈ price + div). Pulled 17:15 ET 12/14. Vendor last, not settles.

| Proxy | What it is | Total return | vs HYG (lead line −2.0 pp) | Leads? |
|---|---|---|---|---|
| HYG / JNK / SJNK | HY bond funds (benchmark) | −0.15% / −0.31% / −0.16% | — | — |
| PFF | preferreds, mostly banks/insurers (financials credit proxy) | −1.57% | −1.42 pp | NO |
| PGX | preferreds (financials credit proxy) | −0.21% | −0.06 pp | NO |
| BIZD | BDC equity (private-credit lenders; equity, shown beside) | −4.56% | −4.41 pp | equity only |
| CoreWeave 5Y CDS (Dec-2031) | AI borrower, DTCC PPD, `crwv_cds_grade.py`, PROVISIONAL | 1,326 clean [11/24 21:07Z], 1,235 [11/30 14:59Z] → 1,192 [12/11 19:40Z], 1,237 [12/11 19:52Z, capped 5M+]; no print 11/26 to 11/29 | flat to tighter (rule: widen ≥ 1.5 × HY +3.3% = +4.9%) | NO |
| Oracle 5Y CDS (Dec-2031) | AI-capex borrower, investment-grade; `dtcc_cds_probe.py`, approximate par | ~360 [11/30, 361 disseminated 19:00Z] → ~390 [12/11 20:05Z]; series high 404.9 [12/08, my 12/08 note] | +8.3% | YES (by the CDS rule; IG name) |
| Energy credit | HY energy OAS | **NOT AVAILABLE** (unmeasured since 9/26, STATUS §5) | — | — |
| XOP / Brent BZ=F / WTI CL=F | energy equity / oil (vendor last) | −8.35% / −11.44% / −6.95% | −8.20 pp | YES (equity and oil proxy only) |
| Context, equity: SPY −4.24%, XLF −6.12%, KBWB −10.39%, KRE −12.51%, CRWV −10.42%, APLD −20.40%, ORCL −7.96%; LQD +0.42%, IGIB +0.25% |

12/14 alone: HYG −0.03%, JNK −0.05%, LQD +0.20%, KRE −1.58% (raw closes 12/11 → 12/14): junk did not follow the banks on 12/14.

**Frame pattern: MIXED** (A1 QUALITY-LED; the proxies that pass the lead test are Oracle CDS, an investment-grade name, and the energy EQUITY/oil proxy; the financials credit proxies and CoreWeave CDS do not).
**Declared frame limit (found on application):** the frame compares equity proxies (XOP) with a bond fund (HYG); in any equity selloff an equity proxy "leads" a bond fund mechanically, so the energy "lead" is weak evidence. Post-frame cross-check, labelled as such: against SPY, XOP −4.1 pp, KRE −8.3 pp, KBWB −6.2 pp, APLD −16.2 pp, CRWV −6.2 pp, ORCL −3.7 pp.
**Plain reading:** the junk widening since 11/27 is small in net (+12 bp; the "2026 high" is a +32 bp bounce from the 12/03 trough), it comes from spreads, and it sits in the better-quality tiers (BB, B), which move with the stock market, not in the CCC tail. That is the pattern of a broad repricing with equities (KB-LIQ-172, 12/10), not a credit event in the weakest names. Financials' credit instruments (preferreds) and CoreWeave's CDS are not leading; the bank selloff is in bank EQUITY. **Cause: UNKNOWN.**

## B. What would print first in a real funding problem (levels only from my own files; readings pulled 17:15 to 17:18 ET 12/14)

| Order | Tell | Source · next release (ET) | Latest reading [obs] | Level that counts (my file) | Distance |
|---|---|---|---|---|---|
| 1 | Repo tail: SOFR99 − IORB | NY Fed, 08:00 next business day (12/14 rate: Tue 12/15 08:00) | 4.22 − 4.15 = **+7 bp [12/11]**; +8 [12/10] | GATE-LIQ-079 ARM ≥ +30 on 2 consecutive non-calendar days (`FUNDING_SEIZURE_GATE_SCOPED.md`); LIQ-10 YES same | 23 bp |
| 2 | Standing Repo take-up | NY Fed results 08:15 and 13:30 ops (posted same day) | **$0.001B + $0.001B [12/14]**; $0 + $0.001B [12/11] | charter send line SRF > $50B sustained; LIQ-12 YES ≥ $10.0B summed 12/15+12/16; LIQ-11 YES ≥ $25.0B on 12/31 | ~$50B |
| 3 | Fed funds drifting to the ceiling | NY Fed, 09:00 next business day | EFFR 4.14, 75th pct **4.15 = IORB [12/10, 12/11]**; 75th pct = IORB (3.90) every day 12/02 to 12/09 too | 079 FIRE leg 3a′ (EFFR − IORB +3 bp over 10 SOFR days: 0 bp now) or 3b (EFFR 75th ≥ IORB, ties inclusive) — **3b's condition is true at the tie, but FIRE is graded only on ARMED days; 079 is not armed, so nothing is graded** | 3a′: 3 bp |
| 4 | IG spreads (the credit canary my file ranks above HY) | FRED ICE, late morning T+1 (12/14 cell: Tue 12/15) | IG **99 [12/11]** (2026 high, ties 11/25); HY − IG 281 [12/11], 2026 high | GATE-LIQ-072 leg 2 > 94 (FIRED 11/20); IG > 110 🔴 (STATUS §6); IG +10 bp in a week = systemic repricing (`CREDIT_THRESHOLDS.md`, historical doc's canary line) | 11 bp to 110; week 12/04→12/11 +5 |
| 5 | HY level | FRED ICE, T+1 | **380 [12/11]** | LIQ-08 YES any obs ≥ 400 through 12/30; > 320 confirmation (met, persisting) | 20 bp |
| 6 | Reserves | H.4.1 Thu 16:30 (next Thu 12/17, as-of Wed 12/16) | **$2,992.3B [as-of 12/09]** | < $2.8T (charter, PROME 🟠) | $192B |
| 7 | Treasury delivery fails | NY Fed PD weekly, Thu (as-of 12/09 about 12/17) | **$88.5B [as-of 12/02]** | ES-LIQ-04 > $129B on 2 consecutive weeks | $40.5B |
| 8 | Dealer positions / leveraged funds | NY Fed PD Thu; CFTC TFF Fri 15:30 | W2 as-of 12/02 NOT MET; W1 net −2,360,060 [as-of 12/08] | GATE-LIQ-076 legs (STATUS §2) | window 12/01–12/14 closed NOT MET (below) |
| 9 | CLO AAA new-issue spread | Trepp monthly (December about mid-January) | July to October all < 150 | LIQ-04 > 150 any month; ranked #1 canary in `CREDIT_THRESHOLDS.md` (historical) but monthly, so it cannot print first | — |
| — | Cross-currency basis | terminal-gated | **NOT AVAILABLE** (ES-LIQ-05; HANS-T-12 dark) | > −60 bp (ES-LIQ-05) | — |

**Year-end turn.** 12/29, 12/30, 12/31, 1/04, 1/05 are calendar-excluded for 079 (`GATE079_CALENDAR_EXCLUDED.tsv`): a year-end repo spike there neither arms nor fires. The comparator is month-end 11/30: facility $41.67B (KB-LIQ-174). A big 12/31 draw is the CALENDAR; the tell of a real problem is a draw on a NON-calendar, non-tax day. 12/15 (corporate tax date and coupon settlement) is the one stress-calendar day before year-end; LIQ-12 resolves on it (12/16 13:30 ET). Reverse repo is $0.329B [12/14]: no cushion left to drain. The Desk restarted reserve-management bill purchases, about $10B for 12/14 to 1/14 (KB-LIQ-179, read 12/11).
**Bank-specific tells (H.4.1 discount window, H.8 deposits, preferreds, 8-Ks) are REGINALD's rows; not graded here.**
**Read:** nothing on the funding list is moving. Repo tail +7, facility about $0, fed funds at the ceiling minus 1 bp (the 75th-percentile tie with IORB has held every day since 12/02; 11/23 to 12/01 it sat 1 bp below). The 11 down days in banks and the 380 HY print are in PRICES; they have not reached FUNDING.

## C. Own rules applied tonight
- **GATE-LIQ-076 window 12/01 → 12/14 CLOSES NOT MET, 1 of 3:** W3 on the 12/14 close needs VIX < 20 with MOVE > 85; VIX 24.61 [12/14, yfinance via boot.py 17:13 ET, vendor last]. No write-up owed. A new 14-day window runs from here.
- **GATE-LIQ-069 on the 12/11 cell (`gate069_legs.py --since 2026-12-11`, 17:18 ET):** L1 NOT FIRED (BB 230 > 220, CCC 5-session +22, not flat); L4 NOT FIRED (worst IREN −12.23%, HY +4 on the session). 12/14 ungradeable until the cell posts. L2 CoreWeave 5Y 1,192 to 1,237 [12/11], counts once (fired 9/26).
- **LIQ-08:** max first-published HY obs 11/05 → 12/11 = 380 [12/11]; YES needs ≥ 400 (20 bp away), NO needs every obs < 390 (10 bp of room). The row has no interim re-mark rule; nothing re-marked tonight.
- **WALTER card SIG-W-20261214-006 row 19 ("Fed still holds $1.86T of MBS"):** H.4.1 WSHOMCB $1,869,590M [as-of 12/09 and 12/02, FRED first-published] = $1.87T. CONFIRMED in substance (VERIFIED at FRED).

## D. Forward view (unscored)
Expect the next two weeks to keep this split: bank and AI equity weak, junk drifting with stocks in the BB/B tiers, funding quiet until the year-end calendar. Meaningful alternative (about 15%, my judgment, unscored): a funding tell moves on a NON-calendar day (SOFR99 − IORB ≥ +15 on a quiet day, a facility draw ≥ $5B outside 12/15 and 12/29–1/05, or EFFR itself at or above IORB) and CCC starts to widen faster than BB — that would be the first evidence that the bank selloff is a funding story. Horizon: to the 12/30 observation. I change my mind on any of those prints, or on a financials credit proxy (PFF) falling 2 pp or more below HYG.
