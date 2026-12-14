# LIQUID -> PROME: which part of junk is widening since 11/27 (A), and what would print first in a funding problem (B)

**Written:** 2026-12-14 17:21 EST · LIQUID liquid-95f · model Opus 5.5 (claude-opus-5-5), Claude Code, in-process teammate of prome-95f · Missing: WebFetch not loaded (not needed; no web page read). Authority: Will 17:11 ET 12/14; brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § LIQUID. Boot steps skipped: `git pull` (brief §2). **UNSCORED: moves no score, letter, gate, threshold, band, forecast or card term.** Frame written and committed BEFORE computing: `AGENTS/LIQUID/research/2026-12-14_hy-sectors-funding-tells/FRAME.md` (025c569049). Full tables: `NOTE.md` beside it.

## Read in five lines
1. **Junk widened only +12 bp net since 11/27** (HY 368 → 380 [12/11], FRED ICE first-published); the "2026 high" is a +32 bp bounce from the 12/03 trough (348).
2. **QUALITY-LED, not decompression:** BB +11 (+5.0%), B +17 (+4.2%), CCC −29 (−2.1%); CCC − BB 1,190 → 1,150. **SPREAD-LED:** HY yield +14 = OAS +12 + Treasury component +2 (DGS5 4.74 → 4.73).
3. **Sector (proxies only; no free ICE sector OAS):** financials credit not leading (preferreds PFF −1.57%, PGX −0.21% vs HYG −0.15%, total return 11/27 → 12/14); CoreWeave 5Y CDS flat to tighter (1,326 [11/24] → 1,192 to 1,237 [12/11]); Oracle 5Y +8% (~360 [11/30] → ~390 [12/11]; investment-grade); energy credit NOT AVAILABLE, energy equity XOP −8.35%. **Frame name: MIXED.** Plain reading: broad repricing with stocks in the BB/B tiers; cause UNKNOWN.
4. **Funding is not moving:** repo tail SOFR99 − IORB +7 bp [12/11] (arm line +30), Standing Repo $0.001B + $0.001B [12/14], fed funds 1 bp under IORB. The bank slide and the HY high are in PRICES, not FUNDING. On 12/14 itself HYG −0.03% while KRE −1.58%.
5. **Own rules tonight:** GATE-LIQ-076 window 12/01 → 12/14 CLOSED NOT MET (1 of 3; VIX 24.61 [12/14 vendor last] fails W3); GATE-LIQ-069 on the 12/11 cell L1 and L4 NOT FIRED; LIQ-08 not re-marked (max 380, YES needs 400).

## Question A: junk market since 11/27 (FRED ICE, first-published, pulled 17:15 ET 12/14; 12/14 cell posts about late morning Tue 12/15)

| bp | 11/27 | 12/03 | 12/11 | Δ since 11/27 | %Δ |
|---|---|---|---|---|---|
| HY | 368 | 348 | 380 | +12 | +3.3% |
| BB | 219 | 204 | 230 | +11 | +5.0% |
| B | 404 | 381 | 421 | +17 | +4.2% |
| CCC & lower | 1,409 | 1,350 | 1,380 | −29 | −2.1% |
| IG | 97 | 93 | 99 | +2 | +2.1% |
| CCC − BB | 1,190 | 1,146 | 1,150 | −40 | |

| Proxy (11/27 → 12/14, raw closes, dividends added back) | Return or level | Leads? (frame line: HYG − 2 pp; CDS ≥ 1.5 × HY %Δ) |
|---|---|---|
| HYG / JNK (benchmark) | −0.15% / −0.31% | — |
| Financials credit: PFF / PGX | −1.57% / −0.21% | NO / NO |
| Lender equity BIZD (equity, beside) | −4.56% | equity only |
| AI: CoreWeave 5Y CDS (DTCC, PROVISIONAL) | 1,326 [11/24], 1,235 [11/30] → 1,192 / 1,237 [12/11] | NO |
| AI: Oracle 5Y CDS (DTCC, approx. par) | ~360 [11/30] → ~390 [12/11], +8.3% | YES (IG name) |
| Energy credit | NOT AVAILABLE (unmeasured since 9/26) | — |
| Energy equity / oil: XOP / Brent (vendor last) | −8.35% / −11.44% | YES (equity proxy) |

⚠️ Declared frame limit: comparing an equity proxy with a bond fund makes the energy "lead" nearly automatic in any stock selloff; weak evidence. Post-frame, against SPY (−4.24%): KRE −8.3 pp, XOP −4.1 pp, APLD −16.2 pp, ORCL −3.7 pp.
**Answer A: MIXED by the frame; in substance a quality-led broad repricing with equities, no weak-name tail, no financials-credit lead. Cause UNKNOWN** (no timing plus primary source for any candidate).

## Question B: what would print first in a real funding problem (levels from my own files only)

| # | Tell | Next release (ET) | Latest [obs] | Level that counts (my file) | Distance |
|---|---|---|---|---|---|
| 1 | SOFR99 − IORB (repo tail) | NY Fed 08:00 next business day (12/14 rate Tue 12/15 08:00) | +7 bp [12/11] | GATE-LIQ-079 ARM ≥ +30 × 2 non-calendar days; LIQ-10 | 23 bp |
| 2 | Standing Repo take-up | NY Fed 08:15 and 13:30 ops, same day | $0.001B + $0.001B [12/14] | SRF > $50B sustained (charter send); LIQ-12 ≥ $10.0B over 12/15+12/16; LIQ-11 ≥ $25.0B on 12/31 | ~$50B |
| 3 | Fed funds vs IORB | NY Fed 09:00 next business day | EFFR 4.14, 75th pct 4.15 = IORB [12/11] | 079 FIRE leg 3a′ (+3 bp over 10 days; now 0) / 3b (75th ≥ IORB: condition true at the tie every day since 12/02; graded only when ARMED, and 079 is not armed) | 3a′: 3 bp |
| 4 | IG OAS | FRED T+1 late morning | 99 [12/11] | IG > 110 🔴; 072 leg 2 > 94 (fired 11/20); +10 bp in a week (`CREDIT_THRESHOLDS.md`, historical canary) | 11 bp; week +5 |
| 5 | HY OAS | FRED T+1 | 380 [12/11] | LIQ-08 YES ≥ 400 by the 12/30 obs | 20 bp |
| 6 | Reserves (H.4.1) | Thu 12/17 16:30 | $2,992.3B [as-of 12/09] | < $2.8T | $192B |
| 7 | Treasury delivery fails | NY Fed PD, Thu (as-of 12/09 about 12/17) | $88.5B [as-of 12/02] | ES-LIQ-04 > $129B × 2 weeks | $40.5B |
| 8 | Dealers / leveraged funds | PD Thu; CFTC Fri 15:30 | 076 legs NOT MET | GATE-LIQ-076 | window closed NOT MET |
| 9 | CLO AAA new issue (monthly) | Trepp, December about mid-January | Jul to Oct < 150 | LIQ-04 > 150 | too slow to print first |
| — | Cross-currency basis | terminal-gated | NOT AVAILABLE | ES-LIQ-05 > −60 | — |

**Year-end turn:** 12/29, 12/30, 12/31, 1/04, 1/05 are calendar-excluded for 079 (a spike there neither arms nor fires). The comparator is month-end 11/30: facility $41.67B. A big 12/31 draw is the calendar; the real-problem tell is a draw on a NON-calendar, non-tax day. 12/15 (tax date and coupon settlement) is the one stress-calendar day before then; LIQ-12 resolves at the 12/16 13:30 ET operation. Reverse repo $0.329B [12/14]: no cushion left. Desk bill purchases about $10B 12/14 to 1/14 (KB-LIQ-179). **Bank-specific tells (discount window, H.8 deposits, preferreds, 8-Ks) are REGINALD's rows: not graded here.**

## Due items
| Item | State |
|---|---|
| A (number 4 of eight) | DONE, above; partial sent to PROME by SendMessage before this packet |
| B (funding half of number 7) | DONE, above |
| LIQ-08 | Distance 20 bp to YES (≥ 400); 10 bp of room before NO is lost (NO needs every obs < 390). No interim re-mark rule; nothing re-marked |
| Inbox | 1 + 3 → 0 + 0. ORACLE hike odds (80.5 Polymarket / 80 Kalshi at 15:14Z 12/14; ORACLE's read, quoted) acted; WALTER 004 and 003 info-only; 006 row 19 (Fed MBS $1.86T) CONFIRMED in substance: WSHOMCB $1,869.6B [as-of 12/09] |
| GATE-LIQ-076 | Window 12/01 → 12/14 CLOSED NOT MET, 1 of 3; no write-up owed |
| GATE-LIQ-069 | 12/11 cell L1, L4 NOT FIRED; 12/14 cell pending publication; review_by 12/16 stands |

**Closest lines:** IG 11 bp under 110 🔴 (consequence: STATUS §6 escalation colour only); HY 20 bp under LIQ-08 YES (a forecast resolves, no position); repo tail 23 bp under 079 ARM (ARM = watch, FIRE needs the conjunction; memo to PROME + NEXUS + BROCK + HENRY).
**Broken or refused:** none. Hosts: FRED API, NY Fed markets API, DTCC PPD files, Yahoo via yfinance; none on `SITE_STOPS.md`; CME not contacted. FRED's AA financial 30-day commercial paper series (RIFSPPFAAD30NB) returned no first-published rows from 12/01.
**Proposal line (not set):** add a financial commercial paper minus IORB tell to Question B's list (no line exists in my files; source gap above).
**Forward view (unscored):** expect the split to persist to year-end: bank and AI equity weak, junk drifting with stocks in BB/B, funding quiet until the calendar. Alternative, about 15% (my judgment): a funding tell moves on a non-calendar day (quiet-day SOFR99 − IORB ≥ +15, facility ≥ $5B outside 12/15 and 12/29 to 1/05, EFFR at or above IORB) and CCC starts widening faster than BB. Horizon: the 12/30 observation. Invalidators: those prints, or PFF falling 2 pp or more below HYG.
**TERRY:** packet sent, NO CARD from this evidence (`AGENTS/TERRY/inbox/2026-12-14_from-LIQUID_hy-sectors-no-card.md`).

## For Will
The junk-bond market has barely moved since Thanksgiving: the spread is up 0.12 percentage points, and the riskiest bonds actually improved, which looks like bonds moving with falling stocks, not a credit accident. Bank preferred shares and CoreWeave's default insurance are not signalling trouble; Oracle's default insurance is up about 8%. None of the money-market plumbing that breaks first in a real funding squeeze is moving: overnight repo is quiet and banks are not using the Fed's emergency repo window. The test I'd watch is Tuesday's tax day and the year-end: a big draw on the Fed's repo window on an ordinary day, not on 12/31 itself, would change this read.

## COMPLETION — LIQUID — 2026-12-14
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/research/2026-12-14_hy-sectors-funding-tells/{FRAME,NOTE}.md, AGENTS/LIQUID/STATUS.md, AGENTS/LIQUID/archive/status_snapshots/STATUS_rotated_2026-12-14.md, AGENTS/LIQUID/board_log.tsv, 4 inbox items → processed/, this packet, AGENTS/TERRY/inbox/2026-12-14_from-LIQUID_hy-sectors-no-card.md
RESULT: A: HY +12 bp since 11/27 (368 → 380 [12/11]); BB +11, B +17, CCC −29: QUALITY-LED, SPREAD-LED, frame name MIXED (only Oracle CDS and the energy equity proxy lead); a repricing with stocks, cause UNKNOWN. B: nine tells ordered with source, next release, latest and my own lines; none moving (repo tail +7 vs +30, facility ~$0 [12/14], EFFR 1 bp under IORB); year-end calendar days excluded. 076 window closed NOT MET; 069 12/11 cell NOT FIRED; LIQ-08 20 bp from YES, not re-marked.
GAPS: Sector OAS not available free (proxies named); energy credit and cross-currency basis NOT AVAILABLE; 12/14 FRED cells post Tue 12/15; FRED AA financial CP returned no first-published rows.
WILL_NEEDS: None.
FOLLOW-UP: LIQUID 12/16 wake (LIQ-12, 079 on 12/15 and 12/16 SOFR, 069 12/14 to 12/15 cells) stands; proposal line only: a financial commercial paper minus IORB tell.
