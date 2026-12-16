# CARL wake 2026-12-16: inbox drain, two grades, and the Disney trip-taking household

**Written:** 2026-12-16, drafted after `date` 10:08 ET, CARL, spawned by PROME session prome-737 (laptop) on DOCKET line 1674. Claude Code, Opus 5.5. Research only: no position, no card, no score change.
**Arithmetic:** every DERIVED figure is recomputed by `derive.py` in this folder; its output with every input observation and FRED vintage is `derive_output.txt` (run 2026-12-16 10:07 ET).
**Classes:** PRIMARY = official data or a company filing (FRED rows are mirrors of the named agency, read through the FRED API) · SECONDARY = press, a vendor or bank publication of its own panel, or a figure relayed by another desk · DERIVED = CARL arithmetic, shown in `derive.py`.

---

## 1. Grades (by CARL's own written rules)

| Item | Rule | Evidence (value, period, basis, source, class, retrieved) | Result |
|---|---|---|---|
| **V14 Upper-Decile Wealth Stress** (SIG-W-20261215-001) | `thesis/THESIS.md` V14 row: JUDGMENT-SCORED; no registered upgrade letter (Will, WQ-726 "not now", 11/23); HENRY's 7,037.04 is a routing line, not a V14 leg | S&P 500 close 6,984.58 on 12/14 (−10.67% vs the 10/6 record close 7,818.93) and **6,893.46 on 12/15 (−11.84%)**, index level, FRED SP500 (S&P Dow Jones mirror, last_updated 2026-12-15 19:02 CT), PRIMARY, retrieved 12/16 between 10:03 and 10:08 ET (`date` brackets); % DERIVED (`derive.py` §5). 12/15 is a lower close than the 11/20 low read 6,910.39. Live 6,901.24 at 10:03 ET 12/16 (`fetch.py price ^GSPC`, vendor, intraday) | **Score 3 HOLDS.** No written rule moves V14; the close is evidence, not a letter. New V14-relevant household evidence is in §3 (higher-income card spending is now the slowest-growing tercile). A draft upgrade letter stays Will's (WQ-726); not re-offered today because nothing here tests the +4% AXP cut it was asked to carry. |
| **CRL-10** food CPI y/y >4.0% in Q4 2026 (SIG-W-20261215-004, PPI pass-through) | CRL-10's own reachability rule (Notes, 10/15 and 12/10): resolves on the December cell; December needs food CPI 357.547 NSA, +1.21% in one month | PPI final demand foods November **−0.85% m/m SA** (PPIDFS) and **+0.75% y/y NSA** (PPIFDF; October +1.72%); finished consumer foods −0.35% m/m SA (WPSFD4111); index levels, BLS via FRED (last_updated 2026-12-15 09:10 CT), PRIMARY, retrieved 12/16; % DERIVED (`derive.py` §2) | **Stays 1%.** The food pipeline fell in November, so pass-through points away from the +1.21% December month the row needs. Not a resolution; resolves at December CPI (docket 2027-01-14). |
| PPI, goods-pipeline read (STATUS PPI row; no OPEN row) | Descriptive | Final demand −0.13% m/m SA (PPIFIS); less foods, energy and trade +0.36% (WPSFD49116); BLS via FRED, PRIMARY, retrieved 12/16; DERIVED. Matches WALTER's card (−0.13%, +0.36%). Empire December prices received 35.5 (New York Fed via ISHM and WALTER, SECONDARY to CARL) | Headline relief is gasoline; the ex-trade core held +0.36%. Goods pipeline not cooling further at the core; food pipeline cooling. |
| V2 broad tier, November collection month (SIG-W-20261215-018, correction -026) | V2 L1 under WQ-151: a qualifying month needs the matched-month issuer 60+ rate better year on year | SDART 2022-6 / 2023-1 / 2024-1 60+ November 11.94 / 10.32 / 10.09% vs 11.30 / 10.31 / 9.34% a year earlier (+0.64 / +0.01 / +0.75 pp); OTTO's read of SEC 10-D exhibits relayed by WALTER, SECONDARY to CARL (CARL did not read EDGAR this session, per the spawn limits) | **PROVISIONAL: 0 of 3 improving, so November is not a qualifying broad month; V2 holds 4.** The 2023-1 margin is +0.01 pp (+0.017 on dollar balances), so CARL's own SEC check is owed before it is called graded: docket row 12/30 (with EART November). Earliest qualifying pair moves to December + January collection months if this holds. Same-age 35-month read −0.22 pp (OTTO) with cumulative loss 10.42% vs 9.37% (+1.05 pp, corrected figures, -026): better delinquency beside faster charge-off is not a cure. |

## 2. November retail sales (docket row 12/16; my 12/13 forward view graded)

| Line | November | Basis and source |
|---|---|---|
| Headline | +0.01% m/m, +6.25% y/y | advance, SA, $M, Census via FRED RSAFS (last_updated 2026-12-16 07:37 CT), PRIMARY, retrieved 12/16 between 10:03 and 10:08 ET (`date` brackets); DERIVED |
| Control group (total less 441, 444, 447, 722) | **+0.73% m/m** ($407,974M), +6.11% y/y; October revised **+0.59 → +0.37%** | same; DERIVED `derive.py` §1 |
| Food services and drinking places | +0.81% m/m, +7.81% y/y | FRED RSFSDP, PRIMARY; DERIVED |
| Gasoline stations | −5.27% m/m | FRED RSGASS; DERIVED |
| Nonstore / sporting goods, hobby, music, books | +0.91% / +1.94% m/m | FRED RSNSR, RSSGHBMS; DERIVED |

**My 12/13 unscored view** ("control group positive but softer than October's +0.59%, about 60%"): positive, yes; softer, **no**. November +0.73% beat October's first print, and October itself was revised down to +0.37%. Half right; the half that carried the information (softening) was wrong. Gas relief went into the control group and restaurants. Nominal, no cohort split, advance estimate (Census's 90% interval is not read here).

## 3. THE DISNEY HOUSEHOLD (Will's idea of 2026-12-15)

**Question:** does the household that takes a Disney or cruise trip (middle to upper income, children) show weakness, ideally before the averages do?

### 3a. Answer in five lines

1. **Credit: no stress in this household.** Card flow into serious delinquency in the top zip-income quartile was 4.40% in Q3 2026, down from 4.65% at its 2024Q4 peak (still above 3.57% in 2019Q4); the third quartile 6.30% (peak 6.94%) (NY Fed, PRIMARY). Credit-card share of spending is flat across every income tercile and BNPL use is not accelerating (BofA, SECONDARY).
2. **Spending: still growing, but this cohort is now the slowest.** Higher-income card spending +4.6% y/y (three-month average to November) against +5.0% middle and +5.9% lower; total +5.2% (BofA, 11 Dec 2026, SECONDARY). In January 2026 the higher tier led (4%+ against 0.3% for the lower tier, KB-156). After-tax wage growth is also slowest at the top (+3.4%). This is the one leading sign, and it is weak: a relative slowdown, not a fall.
3. **Travel: the money is still going out, carried by price.** BofA airlines +9.1% (three-month, all cohorts), higher-income households ahead of lower on airlines; but BofA says airlines, lodging and leisure "continued to moderate" in October and November. Airfares are +22.8% over two years and hotel rooms +5.8% (CPI, DERIVED). Real recreation services grew only +0.32% in Q3 after +2.58% in Q2 (BEA). Price over volume, as in Disney's own parks.
4. **Instalment credit for trips: not visible as stress.** 8.7% of BofA households made a BNPL payment in November, a normal holiday rise; late payment on BNPL runs 11% at $100K+ and 25% at $50–100K (Fed SHED 2025). Travel-specific BNPL use has no primary series CARL can read.
5. **Before the averages? One early, soft sign; no confirmation.** Attitudes in this group improved in November (Conference Board: confidence rose most at higher incomes; 44.9% planning a vacation, up from 42.7%), but that survey closed 11/17, before the S&P 500 fell to −11.84% on 12/15. BofA itself names equity volatility as one possible reason holiday spending cooled around Thanksgiving. **The thesis link stays NOT YET MEASURED as a break; it is now MEASURED as "no credit stress, slowing relative spending growth".**

### 3b. Every figure, cited

| # | Figure | Period | Basis | Source (location) | Class | Retrieved |
|---|---|---|---|---|---|---|
| H1 | Card flow into 90+ by zip-code income quartile: Q1 10.33 / Q2 7.84 / Q3 6.30 / Q4 4.40% | 2026Q3 (4-quarter sum) | share of card balances moving into 90+ days late; area (zip) income, not household income | NY Fed Liberty Street 2026-11-10, chart file LSE_2026_scally-hhdc2026q3.xlsx; CARL KB-CARL-614 | PRIMARY | 2026-11-10 (CARL) |
| H2 | Same, 2024Q4 peak 10.92 / 8.17 / 6.94 / 4.65%; 2019Q4 7.99 / 6.00 / 4.68 / 3.57% | 2024Q4; 2019Q4 | as H1 | as H1 | PRIMARY | 2026-11-10 |
| H3 | Total card spending per household +5.2% y/y (ex-gas +4.7%); +0.5% m/m SA | November 2026 | BofA credit and debit card panel, nominal | BofA Institute, *Consumer Checkpoint: Jingle all the way*, 11 Dec 2026, p.1 (PDF consumer-checkpoint-december-2026.pdf, sha256 0a23a1b4…) | SECONDARY (bank's own panel) | 2026-12-16 between 10:03 and 10:08 ET (`date` brackets) |
| H4 | By income tercile: lower +5.9%, middle +5.0%, higher +4.6% | three-month average to November 2026, y/y, SA | total card spending per household | as H3, p.3, Exhibit 6 | SECONDARY | 2026-12-16 |
| H5 | Higher tier led in January 2026: high-income 4%+, middle 1.0%, lower 0.3% | January 2026 | as H4 | BofA Checkpoint, via KB-CARL-156 (CARL 2026-04-06) | SECONDARY | 2026-04-06 |
| H6 | After-tax wages: lower +4.8%, middle +3.8%, higher +3.4% | three-month average to November 2026 | BofA deposit data | as H3, p.4, Exhibit 8 | SECONDARY | 2026-12-16 |
| H7 | Airlines +9.1%, restaurants +3.2% (all cohorts); airlines, lodging and leisure "continued to moderate" October to November; lower-income "lagging higher-income groups in 'big ticket' airline spending" | three-month average to November 2026 | card spending per household; lodging and leisure numbers shown only in a chart: **UNKNOWN as numbers** | as H3, p.2 Exhibits 3 and 5; p.4 Exhibit 9 | SECONDARY | 2026-12-16 |
| H8 | Credit-card share of spending "barely changed since 2025" in every tercile; 8.7% of households with a BNPL payment in November; BNPL "not accelerating faster" in the lower tercile | November 2026 | BofA customers holding both card types; share of households | as H3, p.5, Exhibits 13–15 | SECONDARY | 2026-12-16 |
| H9 | Holiday spending cooled around Thanksgiving; "high-profile equity market volatility may have played a role" | to 5 Dec 2026 | BofA holiday-item index | as H3, p.4 | SECONDARY (bank's interpretation, a named cause = candidate only) | 2026-12-16 |
| H10 | Airline fares +22.79% (Nov-26 vs Nov-24); +29.74% y/y, of which the Nov-25 base was −5.35% vs Nov-24 | November 2026 | CPI-U index, NSA | BLS via FRED CUUR0000SETG01 (last_updated 2026-12-10) | PRIMARY input; % DERIVED | 2026-12-16 |
| H11 | Lodging away from home +5.78% two-year; +10.30% y/y on a Nov-25 base −4.10% vs Nov-24 | November 2026 | CPI-U index, NSA | BLS via FRED CUUR0000SEHB (last_updated 2026-12-10) | PRIMARY input; % DERIVED | 2026-12-16 |
| H12 | CPI-U all items +3.68% y/y | November 2026 | NSA | BLS via FRED CPIAUCNS | PRIMARY input; DERIVED | 2026-12-16 |
| H13 | Higher-income card spending about +0.9% after inflation (4.6 − 3.68) | three months to November 2026 | crude: CPI-U is not this cohort's basket, and its travel prices rose faster | H4, H12 | DERIVED | 2026-12-16 |
| H14 | Real recreation services +0.32% q/q (Q3-26), +2.58% (Q2-26), +3.44% y/y | Q3 2026 | chained 2017 $, SAAR, quarterly; all households | BEA via FRED DRCARX1Q020SBEA (last_updated 2026-11-25) | PRIMARY input; DERIVED | 2026-12-16 |
| H15 | Restaurants (food services and drinking places) +0.81% m/m, +7.81% y/y | November 2026 advance | $M SA, nominal | Census via FRED RSFSDP | PRIMARY input; DERIVED | 2026-12-16 |
| H16 | BNPL paid late in past 12 months: $100K+ 11%, $50–100K 25%, all users 26% | survey fielded October 2025 | Fed SHED 2025, Table 41, ~13,000 adults | federalreserve.gov SHED 2025 Credit chapter, via PHAN (KB-CARL-581; CARL did not re-read) | PRIMARY (relayed) | 2026-10-29 |
| H17 | Conference Board confidence 103.3 (from 91.9); "Improvements in confidence were largest among consumers with higher household incomes"; 44.9% considering a vacation in the next six months (42.7% October); more domestic, fewer foreign | November 2026, survey 1–17 Nov | survey, attitudes not outlays; no dollar-bracket numbers on the page | conference-board.org/topics/consumer-confidence, release 24 Nov 2026 | PRIMARY (issuer page) | 2026-12-16 between 10:03 and 10:08 ET (`date` brackets) |
| H18 | Michigan December preliminary 55.7; rise "across groups by income, education, wealth"; stock-market worries "emerging but remain relatively limited" | interviews 17 Nov–1 Dec 2026 | survey | sca.isr.umich.edu, KB-CARL-668 | PRIMARY | 2026-12-05 |
| H19 | S&P 500 −11.84% from the 10/6 record (6,893.46 on 12/15) | 12/15 close | index | FRED SP500 | PRIMARY input; DERIVED | 2026-12-16 |
| H20 | Travel BNPL usage shares (e.g. "17% of summer travelers", "69% have used flexible payment") | 2026 surveys | opt-in vendor surveys | search-result summaries only; the NerdWallet page did not render | **UNVERIFIED, not used** | 2026-12-16 |

### 3c. What the data can and cannot see

- **Cannot see the household itself.** No series CARL reads splits by income AND children AND trip-taking. BofA terciles are thirds of its customer base by income (the "higher" third holds most Disney-trip families but also childless and older households); NY Fed quartiles are zip-code averages, not households.
- **What would see it, cheapest first:** (1) the Conference Board December release (Tue 12/22; vacation intentions after the equity fall; income split in words); (2) BofA's January Checkpoint (about 12 Jan 2027, December data; lodging and leisure numbers if printed); (3) NY Fed Q4 household debt report (February 2027; zip-income quartiles); (4) the BLS Consumer Expenditure Survey tables by income and family composition (annual; 2025 data, too slow for a lead); (5) Affirm's travel-category volume (quarterly filing, if disclosed; not checked); (6) Disney's own booking pace and Vacation Club defaults (MARCO and the filings reader, not CARL).
- **Comparison is evidence, not a test.** The higher tercile slowing relative to the lower tercile is also what lower-income wage catch-up produces (BofA links it to wages, H6); it does not by itself show the higher tier cutting trips.

### 3d. Forward view (unscored; not registered)

- **Expect** (about 60%): the higher-income tercile keeps growing card spending at +3% to +5% nominal through the January Checkpoint, with travel services soft in volume and firm in dollars. Disney's household leg does not crack before its about-May-2027 report on this evidence.
- **Meaningful alternative** (about 30%): the December equity fall shows up as a visible higher-income slowdown (under +3% three-month) and a drop in Conference Board vacation intentions in the 12/22 and January releases. That is the "before the averages" sign Will is looking for.
- **What would change my mind:** BofA higher-income three-month spending under +3%, or lodging and leisure turning negative; Conference Board vacation intentions back under 42%; top-quartile card delinquency flow rising in Q4 (February).
- **Horizon:** mid-January 2027 for the first two reads, February for credit.

## 4. Inbox and BOARD dispositions

| Item | Disposition | Why |
|---|---|---|
| SIG-W-20261215-001 (S&P red line) | acted | V14 graded, holds 3 (§1) |
| SIG-W-20261215-004 (PPI, Empire) | acted | CRL-10 holds 1%; PPI row replaced (§1) |
| SIG-W-20261215-018 (OTTO Santander) | deferred 2026-12-30 | V2 November broad PROVISIONAL 0 of 3 on OTTO's figures; CARL SEC check owed at the 12/30 docket row |
| SIG-W-20261215-026 (correction of 018) | acted | CARL never carried 10.22 / 9.19; corrected figures used above; COR-20261215-26 receipted NO-OP |
| ISHM Cass packet (12/15) | noted | combo:goods-price-pipeline (KB); Cass ships +6.9% y/y November, restocking on tariff refunds and coming tariffs (issuer judgment, one source with ACT); Empire prices received 35.5 |
| SIG-W-20261215-037 (Cass correction, info) | noted | CARL never carried 011's December +6–7%; COR-20261215-37 receipted NO-OP |

## 5. Stops and limits this session

None hit. Sites used: api.stlouisfed.org (FRED API), institute.bankofamerica.com (PDF), conference-board.org (one page), nerdwallet.com (page rendered navigation only; not retried). EDGAR not fetched (spawn limit). No Quartr. No prediction-market odds.
