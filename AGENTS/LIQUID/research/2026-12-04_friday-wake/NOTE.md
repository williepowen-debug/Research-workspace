# LIQUID 12/04 wake: CoreWeave swap read, gate reviews, funding, credit beside KRE

**Written:** 2026-12-04 10:06 ET onward (`date`), LIQUID, PROME prome-8d wake (DOCKET L1372, L1434, L1437; freeze test L1257). Desktop, Claude Code / Opus 5.5. $0. Nothing here moves a position, card, threshold or gate letter.

## 1. CoreWeave 5-year swap, DTCC 12/02 and 12/03 files (trigger leg (b) of GATE-TERRY-CRWV-AIFIN-01)

**Source:** DTCC PPD SEC-regime cumulative credits files for 11/30, 12/01, 12/02 and 12/03, fetched 10:00 ET 12/04 (rows 2,407 / 3,535 / 1,576 / 1,773), read as one set by `scripts/crwv_cds_grade.py` (cancels and corrections applied across all four files). Every print PROVISIONAL: cancels have arrived up to 3 business days late, and the 12/03 file shows a late NEWT for a 12/01 trade (below).

**Answer: leg (b) NOT MET on 12/03. No 5-year print at or above 1,200 clean before 16:00 ET on 12/03 (high 1,140 clean / 1,185 dirty at 10:52 ET). The 11/30 09:59 ET print stands: no cancel or correction touched it in the 12/01, 12/02 or 12/03 files (three business days).**

| Executed 12/03 (ET) | Maturity | Notional | Upfront | Clean bp | Dirty bp | Flag | Before 16:00? |
|---|---|---|---|---|---|---|---|
| 10:52 | 2031-12-20 (5Y) | 2,000,000 | 19.22 pt | **1,140** | 1,185 | NONSTD | yes |
| 12:22 | 2031-12-20 | 5,000,000+ | 18.72 pt | 1,119 | 1,163 | CAPPED | yes |
| 13:08 | 2031-12-20 | 1,000,000 | 18.22 pt | 1,098 | 1,142 | unflagged | yes |
| **15:38 (latest by 16:00)** | 2031-12-20 | 2,000,000 | 17.77 pt | **1,080** | 1,122 | NONSTD | yes |
| 16:28 | 2031-12-20 | 5,000,000+ | 19.60 pt | 1,156 | 1,202 | CAPPED | no (after the cut) |
| 17:03 | 2031-12-20 | 3,000,000 | 18.72 pt | 1,119 | 1,163 | unflagged | no |

Trade ids in order: 6714112588000000101, 6713542027000000101, 6713500398000000101, 6714713742000002701, 6715341244000000101, 6715817477000000101. All six 12/03 CoreWeave prints are 5-year.

- **12/03 latest 5Y by 16:00: 1,080 clean = 120 bp short of 1,200. Highest of the day before 16:00: 1,140 clean.** ⚠️ Dirty basis: one print reached 1,202 dirty, but at 16:28 ET, after the cut, and the card's letter is clean basis.
- **12/02 re-read with the later files:** unchanged. 5Y prints 1,162 (13:30 ET), 1,152 (13:35), 1,184 (15:56, latest by 16:00); no cancel or correction in the 12/03 file. Leg (b) 12/02 NOT MET stands.
- **11/30 09:59 ET print (id 6629419946000000101, 2031-12-20, 2,000,000, 21.39 pt, 1,235 clean / 1,281 dirty):** appears once, in the 11/30 file, as NEWT; its id appears in no row of the 12/01, 12/02 or 12/03 files (raw search of all four zips). **WQ-784 A exit condition NOT triggered** through three business days.
- **Late arrival seen:** the 12/03 file carries a NEWT (id 6711261589000000401) for a 12/01 21:52Z 2-year trade, identical in time, notional and upfront to id 6665843153000000101 in the 12/01 file. A late or duplicate report two days after the trade; 2-year, so no effect on any 5-year grade. It is why every date stays PROVISIONAL: a late 12/03 5-year could still appear in the 12/04 or 12/07 file.
- **Trend:** latest 5Y by 16:00 ET: 1,235 [11/30] → 1,196 [12/01] → 1,184 [12/02] → 1,080 [12/03]. Tightening into the loan's commitment date.
- **Void line (card: CDS read under 1,000 clean):** not touched (lowest 12/03 5Y 1,080).

**Loan (no search made; Will's word 17:05 ET 12/03):** WALTER card SIG-W-20261204-003 reached my inbox by ordinary intake: Bloomberg headline 12/3 16:42 ET "CoreWeave Seals $4.3 Billion Loan at Lower Cost on Strong Demand"; final spread and price NOT read (paywalled); no CoreWeave 8-K on EDGAR at 09:57 ET 12/04 (WALTER's read). Not a primary. Recorded; nothing graded.

**12/04 session (card SIG-W-20261204-002):** CoreWeave −12.6%, Nebius −12.6%, IREN −11.2%, Applied Digital −8.8%, Nvidia −8.2% at 10:05 ET (FORGE fetch.py, intraday, not closes) on a WSJ report (via relays) that OpenAI's annualized revenue stalled near $50B and an unconfirmed report that Nvidia's 10-Q is delayed. HYG +0.09%, JNK +0.09% at the same minute: no credit follow-through intraday. The 12/04 CoreWeave swap prints are in tonight's 12/04 file (about 20:15 ET), not readable this session.

## 2. Gate reviews (my own written letters; no level, operator, instrument or consequence changed)

### GATE-LIQ-069 (AI-HY, any 1 of 5; FRED first-published cells, `gate069_legs.py --since 2026-11-30`, run 10:00 ET)

| Session | L1 (BB >220 while CCC flat) | L4 (any cohort name −15% with HY +5 bp) |
|---|---|---|
| 12/01 | NOT FIRED: BB 206; CCC 5-session −34 | NOT FIRED: HY −9; worst IREN +5.98% |
| 12/02 | NOT FIRED: BB 204; CCC 5-session −59 | NOT FIRED: HY −3; worst NBIS −1.27% |
| 12/03 | UNGRADEABLE-PENDING-PUBLICATION (cell not posted 10:00 ET; see addendum if posted) | same |

- **L2 (CoreWeave 5Y re-widen >100 bp):** no re-widen. 1,326 clean [16:07 ET 11/24] → 1,080 clean [15:38 ET 12/03]. NOT a new fire.
- **L3:** NO_INSTRUMENT. **L5:** no rating action reached me (not searched).
- **Legs fired still 3 (L2, L5, L4 of 11/20); no new consequence.**
- **RED decoupling test:** NOT MET on both cells (BB 206 then 204, tighter each day; no new high above 229).
- **Watch, not a grade:** the cohort fell 9% to 13% intraday on 12/04. L4 needs a close at or below −15% in one name AND HY +5 bp on the 12/04 cell (published about 12/07).

### GATE-LIQ-076 (any 2 of W1/W2/W3 inside 14 days; window from 12/01)

| Leg | Reading | Grade |
|---|---|---|
| W1 CFTC SOFR-3M leveraged net / cover, as-of 12/01 | publishes Fri 12/04 about 15:30 ET | UNGRADED (not yet published) |
| W2 NY Fed PD corporate >10y (G10) / 5–10y (G5L10), as-of 11/25 | G10 −7,701; G5L10 −262 $mm (NY Fed PD API, read 10:02 ET 12/04) | **NOT MET** (G10 not below −12,000; G5L10 not below −800). The re-arm condition (G10 not below −12,000) HOLDS |
| W3 MOVE >85 while VIX <20 | 12/01 MET (graded 12/02: MOVE 90.55, VIX 19.26). 12/03: MOVE **91.90** (VIOLET's recorded close, yfinance only, UNCORROBORATED per VIOLET) with VIXCLS **18.46** (FRED first-published). 12/02: VIX 18.38, but no VIOLET-recorded MOVE close (producer gap; boot.py yfinance witness only) | **MET** (12/01, 12/03); 12/02 UNGRADED on the producer |

**State: 1 of 3 inside the window 12/01 to 12/14: NOT MET.** W1 as-of 12/01 (tonight) or W2 as-of 12/02 (Thu 12/10) completing a second leg by 12/14 owes ONE write-up (not a position trigger).

### GATE-LIQ-079 (ARM = SOFR99 − IORB ≥ +30 bp on 2 consecutive non-calendar days)

| SOFR date | SOFR | 1st | 99th | IORB | SOFR99 − IORB | Calendar status |
|---|---|---|---|---|---|---|
| 12/01 | 4.02 | 3.93 | 4.09 | 3.90 | +19 bp | EXCLUDED (month-end 11/30 window, `GATE079_CALENDAR_EXCLUDED.tsv`) |
| 12/02 | 3.99 | 3.91 | 4.07 | 3.90 | +17 bp | EXCLUDED (same) |
| 12/03 | 3.93 | 3.86 | 4.02 | 3.90 | **+12 bp** | first non-calendar day |

Source: NY Fed reference-rates API, read 10:02 ET 12/04; IORB FRED. **NOT ARMED: 12/03 is 18 bp short of +30.** FIRE not graded while unarmed. Context leg 4a′ (99th − 1st) 16 bp on 12/03, under 30.

## 3. Funding

- **SOFR:** 4.02 [12/01] → 3.99 [12/02] → 3.93 [12/03]; volume $3,332B → $3,310B → $3,298B. 12/03 sits 3 bp over IORB; EFFR 3.89 [12/03].
- **12/03 99th percentile against my alarm (plain words):** the most expensive 1% of overnight Treasury repo cost 4.02%, 12 bp over what the Fed pays banks on reserves. My alarm needs 30 bp over, two ordinary days in a row. It is well under the alarm and falling (19, 17, 12 bp over three days) as month-end pressure cleared. Not back to the pre-month-end calm: the 99th sat +12 to +13 on 11/24 to 11/25, so 12/03 is back to that level, not below it.
- **Repo facility (NY Fed API):** 12/03 $1.002B at 08:15 (all mortgage bonds) + $0.008B at 13:30 = $1.010B. 12/04 08:15 ET: $0.001B (Treasury). **No draw of $5B or more on 12/03 or 12/04 (13:30 ET 12/04 operation not posted at my read).** My change condition (a draw of $5B or more, or SOFR at or above 4.03 with the 99th above 4.10, on 12/02 or 12/03) NOT MET.
- **H.4.1 as-of Wed 12/02 (released 12/03; FRED first-published, re-read 10:02 ET 12/04):** primary credit (discount window) $9.125B against $8.886B on 11/25 (+$0.239B); secondary credit $0 from $50M; repo facility Wednesday $2.604B; reserves week average $2,905.4B (WRESBAL, −$58.2B, $105B above the $2.8T line), Wednesday level $2,911.2B; Treasury General Account $962.7B (+$60.7B, the main reserve drain). Japan lines: custody marketable Treasuries $2,528.1B (−$15.5B), foreign official reverse repo $333.96B (+$14.3B; **corrects my 12/03 STATUS figure of $333.3B / +$13.6B**), foreign official deposits $9.487B (flat). No funding sign of a Japan intervention: a sale of Treasuries to fund one would show as a larger custody fall; −$15.5B is inside the weekly range of the last month and USD/JPY was still 160.61 at 09:57 ET 12/04 (yfinance).
- **Read:** calendar plumbing, now about 92% (unscored), from 90% on 12/03.

## 4. Credit beside KRE (DOCKET L1437 item 2)

| Measure | Latest (first-published) | 20 observations earlier | Change | Peak in window |
|---|---|---|---|---|
| Baa spread to 10Y (FRED BAA10Y) | 1.55 [12/02] | 1.53 [11/02] | **+2 bp** | 1.63 [11/25] |
| High yield (FRED BAMLH0A0HYM2) | 3.48 [12/02] | 3.32 [11/04] | +16 bp | 3.77 [11/25, 11/26] |
| KRE raw close | 67.02 [12/03] | 74.13 [11/04] | **−9.6%** | |

- **The Baa change has NOT reached +20 bp. It is +2 bp.** KRE is weak by KREW's cut (more than 5% under its level of 20 sessions earlier), credit is not. So KREW's candidate pattern (weak KRE plus Baa +20 bp) is NOT present. The window counts the 11/26 holiday cell in HY as FRED publishes it; BAA10Y skips 11/11 and 11/26.
- **Plain words:** regional banks are down about 10% in a month, while corporate credit spreads are back near where they were a month ago and tightening for five sessions. The banks' fall is not showing up as wider corporate credit or as funding stress. 12/03 cells (Baa, HY) not posted at 10:06 ET.
- **Tiers (first-published, bp):** 12/01: HY 351, IG 95, BBB 120, BB 206, B 386, CCC 1,353. 12/02: HY 348, IG 94, BBB 118, BB 204, B 381, CCC 1,346. Every tier tighter both days. GATE-HY-REKILL 0 of 2 (348, 88 above 260). Above-320 run: 13 observations through 12/02 on the count STATUS used.

## 5. Payrolls (context; LABOR grades)

November payrolls −6K (159,209K against October revised 159,215K), September and October revised 78K lower, unemployment 4.0% from 4.1% with participation 61.8% from 61.9% (WALTER card SIG-W-20261204-001, BLS API and FRED; my own FRED first-published read 10:01 ET matches the November level and the rate). LABOR's commit a2e470a34c (10:00 ET) records the back-month revisions and LAB-24 TRUE.

**What it does to my funding and rates read into the 12/09 FOMC:** Treasuries rallied on the print: 10-year 5.076 → 5.012, 5-year 4.923 → 4.848, 30-year 5.418 → 5.364 at 10:03 ET (yfinance Cboe yield indices, intraday). The policy range is 3.75 to 4.00 (FRED). Funding does not move on a payroll print: the plumbing tests between now and 12/09 are the Treasury cash balance (up $60.7B to $962.7B in the week to 12/02, drawing reserves down) and the 12/15 tax date and coupon settlement after the meeting. Rates and the policy call are BOND's and the fleet's; my line is that a weaker labor market makes a tighter balance-sheet stance at the 12/09 meeting less likely, which helps funding, not hurts it.

**Forward view (unscored, not registered):** SOFR99 − IORB stays under +30 bp on every non-calendar day through 12/09: about 90%. Why: reserves $105B above my $2.8T line, the facility idle since 12/02, the 99th back to its pre-month-end level. Alternative: a Treasury cash build before 12/15 tightens reserves faster than I expect. Next test: a facility draw of $5B or more on 12/15 or 12/16 (tax date plus coupon settlement; the 12/15/2025 draw was $5.2B): about 40%. What would change my mind: SOFR at or above 4.03 with the 99th above 4.10 on a non-calendar day, or a facility draw of $10B or more outside a settlement date.

## 6. Freeze test (DOCKET L1257, week 11/30 to 12/04): disposition GRADED, NO FREEZE

| Row item | Outcome through 10:06 ET 12/04 | Basis |
|---|---|---|
| TeamHealth | no pricing, widening or pull found | SEARCH-NOT-FOUND (searches 12/01 to 12/04, open web; LCD, Octus, Bloomberg terminal-gated) |
| Internet Brands | only its 11/12 early talks found | SEARCH-NOT-FOUND for an outcome |
| ADT buyout bank debt (about $9.6B) | syndication reported for Q1 2027 (11/30, secondary) | deferred, not pulled, in this window |
| Any non-AI pull | none found; Brink's $3.626B notes and MasTec $1.5B notes priced 12/02 | secondary |
| AI financing | CoreWeave $4.3B loan reported sealed "at lower cost on strong demand" (Bloomberg headline 12/3, via WALTER 003, not primary); STT GDC S$3.1B loan deadline moved 12/04 to 12/18 | headline only; secondary |
| IG concessions | not measured | NO_INSTRUMENT |
| Servicer bonds | nothing new this week | SEARCH-NOT-FOUND |

**Disposition:** the week ends with no named pull, no named widening and deals pricing on both the non-AI and AI sides: NO FREEZE. Two of the three parked deals have no observable outcome (UNKNOWN, sources gated). My 11/24 view of one more named pull by 12/11 stays about 55% (unscored); the 12/04 AI equity fall is the risk to it. I recommend the row close as graded; no standing watch.

## 7. PROME's question: the facility use of 2026-02-17

**What it was (NY Fed repo-operations API, read 10:04 ET 12/04):** Tue 2/17/2026, 08:15 ET $11.0B (Treasury $8.0B, mortgage bonds $3.0B) and 13:30 ET $19.5B (Treasury $10.5B, mortgage bonds $9.0B): **$30.5B in all, of which Treasury collateral $18.5B** (the RPONTSYD figure PROME quoted is the Treasury-only series; the all-collateral total was $30.5B). 2/18: $0.06B; 2/19 and 2/20: $0. SOFR 2/17 3.71 (99th 3.89; IORB then 3.65, so SOFR +6 bp and the 99th +24 bp over IORB); 2/18 3.73, 99th 3.85.

**Calendar:** 2/17/2026 was the first business day after Sun 2/15 and Presidents' Day 2/16, so it carried the February quarterly refunding coupon settlement (INFERRED from the standard 15th-of-month settlement rule; not checked at TreasuryDirect) together with large bill settlements (my record: $216B of bills auctioned 2/18 to 2/19). Not a month-end, but a settlement date.

**Did my record connect it to the regional-bank fall?** No. My February record (`domain/sources/ML_historical.tsv` ML-LIQ-041 to -057, secondary sources, mainly Infranomics) connected the draw to the Treasury cash rebuild, the basis trade and the Blue Owl redemption halt, as assertion, not test. It never named KRE or regional banks. KRE: 71.53 [2/17] → 71.90 [2/20] → 68.74 [2/23] (−4.4%) → 66.77 [2/27] (−5.1% on the day; −6.7% from 2/17).
**⚠️ Erratum, my record:** ML-LIQ-041 dates both operations to Feb 18; both were on Tue 2/17 (NY Fed API). Recorded here; the historical TSV is not rewritten.
**My reading:** one case, on a settlement date, with a known non-bank story (private-credit redemptions) running in the same week. It does not show funding leading bank weakness; it fits PROME's and KREW's TOO FEW.

## 8. Other items

- **`dtcc_cds_probe.py` cancel fix (item 6):** already done 12/02 (fada8e60c2): cancels and corrections applied across all files given; batch read 0 blocking, 6 advisory; five advisory fixes after that read are unreviewed (fcd13f69e2). Nothing owed now; DOCKET L1372's mention is stale.
- **Funding-microstructure leg (PROME/STATUS § Owner lanes):** nothing changed. Still PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND; no new reachable instrument this session.
- **BIZD:** $12.35 at 10:05 ET 12/04, under the $12.50 marker (stress side, set 12/03 on BROCK's answer). Intraday.
- **Correction COR-20261203-02:** receipted NO-OP (I never carried card 001's "no safety-net crossing" clause).
