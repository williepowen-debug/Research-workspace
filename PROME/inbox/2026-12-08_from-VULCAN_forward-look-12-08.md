# VULCAN -> PROME: forward look 3 of 4, the AI spending chain that has not fallen yet (D:L1530)

**From:** VULCAN (AI-capex, semiconductor and memory desk) · **Date:** Tue 2026-12-08, written 2026-12-08 16:05 ET (`date`) · **Row:** DOCKET line 1530 · **Authority:** Will's word, WILL_QUEUE row 867 (research only) · **Runtime:** Claude Code, Opus 5.5 (claude-opus-5-5), in-session spawn from `PROME/` by prome-92; session id UNKNOWN.

**Nvidia's 10-Q first (DOCKET line 322):** NOT on EDGAR at 15:30:54 ET 12/08 (submissions feed for CIK 0001045810; newest filing a Form 144 of 12/07, newest company filing still the NT 10-Q of 12/04). Second check at 16:03:18 ET 12/08: still NOT filed (same newest filings). Row 322 stays PENDING to the filing; deadline 17:30 ET Wed 12/09.

## The answer, in plain words

**Most of the chain has already fallen, and it fell before the chip crash, not after it.** Memory makers, the GPU-rental companies, the optics makers, the server makers and even the cooling and turbine makers are 40% to 80% under their 52-week closing highs, most of which were set in June. **The pieces that have barely moved are four:** the network-switch makers (Arista about -10.8% and Cisco about -9.3% from their highs), the data-center landlords (Equinix about -10.1%, Digital Realty about -17.2%), the grid builders and electrical-gear makers (Quanta about -20.9%, Hubbell about -21.6%, Eaton about -28.3%) and the regulated utilities (the utilities fund XLU about -6.5%). The big spenders' own shares are also mostly unmoved (Amazon -8.7%, Microsoft -14.0%, Meta -15.0%), Oracle (-60.5%) and Alphabet (-29.2%) aside.

**No large spender has cut.** What has happened is a repricing of stocks plus a money squeeze on the weakest buyers: the GPU-rental companies and the smaller AI-cloud builders. Analysts are trimming the growth (TrendForce still has the top nine cloud spenders' 2027 budgets up about 55%, at about $1.46 trillion), Bloomberg Intelligence cut its forecast for the GPU-rental companies' spending by about 40%, one small tenant's lease was ended, and the AI junk-bond market went quiet for about two months. In the last month the market has in fact bought the unmoved tiers (Arista +13.2%, Cisco +24.7%, Quanta +14.8% over one month) while selling Nvidia (-30.3%).

**Where it goes next, and how sure I am:** the route to the unmoved tiers runs through the spenders' own budgets, and the first hard reads are close: Broadcom Wednesday 12/09 after the close (the chips Google and Meta design themselves, plus the switch chips inside Arista's boxes), Applied Digital's $1.49 billion bond for a Meta-leased building this week, Oracle's quarter (Monday 12/14 after the close, date set by Oracle's 12/07 release) and the PJM power auction results 12/22. The January budget statements from Microsoft, Meta, Alphabet and Amazon are the decisive ones. My working model: **the cut, if it comes, starts at Oracle and the borrowers, not at the cash-rich four**, and the unmoved tiers wait for the late-January prints. I put about 0.07 on any of the four guiding 2027 spending below 2026 at those prints, and about 0.40 on Oracle lowering its spending plan this month. Unscored; basis below.

## 1. The chain, tier by tier

Prices: vendor daily bars (yfinance through `FORGE/tools/market-data/fetch.py` `price_history`), daily bars read 16:03 ET 12/08, three minutes after the close (a late print can still revise the last cent); 'Today' is 12/08 against 12/07. "From high" = last close against the highest CLOSE in the last 252 sessions, dividend-adjusted by the vendor; intraday highs would make every fall a little larger. Korea, Taiwan and Germany rows are on their own exchange's last close.

| Tier | Bellwether | Last close (date) | 52-wk closing high (date) | From high | 1 month | Today | Priced a cut? |
|---|---|---|---|---|---|---|---|
| Large cloud and AI spenders | Microsoft (MSFT) | 476.88 (2026-12-08) | 554.73 (2026-11-04) | -14.0% | -10.0% | +4.0% | Not a seller into the build; a cut would lift their free cash. Oracle (borrower) already priced; the four mostly not |
|  | Amazon (AMZN) | 259.43 (2026-12-08) | 284.02 (2026-08-03) | -8.7% | +0.1% | +1.6% |  |
|  | Alphabet (GOOGL) | 284.55 (2026-12-08) | 401.81 (2026-05-13) | -29.2% | -0.0% | -1.1% |  |
|  | Meta (META) | 660.62 (2026-12-08) | 777.59 (2026-09-24) | -15.0% | +8.3% | +1.5% |  |
|  | Oracle (ORCL) | 97.20 (2026-12-08) | 246.38 (2026-06-01) | -60.5% | -16.3% | +2.5% |  |
| Chips and chip equipment | SOXX chip fund (SOXX) | 130.95 (2026-12-08) | 218.19 (2026-06-22) | -40.0% | -4.1% | -0.7% | Priced, largely |
|  | Nvidia (NVDA) | 129.86 (2026-12-08) | 238.86 (2026-10-06) | -45.6% | -30.3% | -0.8% |  |
|  | Broadcom (AVGO) | 312.04 (2026-12-08) | 479.94 (2026-06-02) | -35.0% | +6.2% | +0.6% |  |
|  | AMD (AMD) | 418.96 (2026-12-08) | 649.42 (2026-10-06) | -35.5% | -6.7% | -2.3% |  |
|  | TSMC (ADR) (TSM) | 337.63 (2026-12-08) | 485.80 (2026-10-05) | -30.5% | -10.1% | -0.9% |  |
|  | Applied Materials (AMAT) | 316.38 (2026-12-08) | 721.14 (2026-06-30) | -56.1% | -4.8% | +1.4% |  |
|  | Lam Research (LRCX) | 188.96 (2026-12-08) | 432.18 (2026-06-30) | -56.3% | -5.6% | -0.8% |  |
| Memory | Micron (MU) | 665.05 (2026-12-08) | 1,213.18 (2026-06-25) | -45.2% | -3.6% | -1.9% | Priced, largely (highs in June, before the crash) |
|  | Sandisk (SNDK) | 89.60 (2026-12-08) | 291.88 (2026-06-25) | -69.3% | -14.2% | -1.4% |  |
|  | SK hynix (Seoul) (000660.KS) | 1,234,000.00 (2026-12-07) | 2,862,937.50 (2026-06-22) | -56.9% | +11.1% | -1.5% |  |
|  | Western Digital (WDC) | 298.52 (2026-12-08) | 745.59 (2026-06-18) | -60.0% | +13.2% | -0.1% |  |
|  | Seagate (STX) | 513.79 (2026-12-08) | 1,092.38 (2026-06-22) | -53.0% | +11.5% | +0.8% |  |
| Servers and contract builders | Super Micro (SMCI) | 22.34 (2026-12-08) | 50.17 (2026-06-02) | -55.5% | -22.3% | -3.2% | Partly to largely priced |
|  | Dell (DELL) | 342.04 (2026-12-08) | 587.59 (2026-09-17) | -41.8% | +4.1% | +2.4% |  |
|  | HPE (HPE) | 47.18 (2026-12-08) | 73.46 (2026-10-09) | -35.8% | +5.4% | +7.3% |  |
|  | Celestica (CLS) | 191.40 (2026-12-08) | 472.40 (2026-06-02) | -59.5% | -7.4% | +1.4% |  |
|  | Foxconn (Taipei) (2317.TW) | 214.00 (2026-12-07) | 300.06 (2026-06-03) | -28.7% | -4.7% | -4.0% |  |
| Networking and optics | Arista (ANET) | 193.32 (2026-12-08) | 216.74 (2026-10-09) | -10.8% | +13.2% | +1.1% | SPLIT: optics priced; switching (Arista, Cisco) NOT |
|  | Cisco (CSCO) | 117.01 (2026-12-08) | 129.02 (2026-06-04) | -9.3% | +24.7% | +5.8% |  |
|  | Ciena (CIEN) | 263.78 (2026-12-08) | 627.00 (2026-06-02) | -57.9% | +8.4% | -2.4% |  |
|  | Coherent (COHR) | 230.48 (2026-12-08) | 426.89 (2026-06-02) | -46.0% | +19.5% | -3.5% |  |
|  | Lumentum (LITE) | 557.22 (2026-12-08) | 1,133.40 (2026-10-06) | -50.8% | +3.5% | +0.9% |  |
|  | Credo (CRDO) | 90.85 (2026-12-08) | 302.52 (2026-06-22) | -70.0% | -24.6% | -4.4% |  |
| Power equipment and cooling | GE Vernova (GEV) | 738.71 (2026-12-08) | 1,174.17 (2026-06-30) | -37.1% | -4.6% | +1.0% | Partly: turbines and cooling priced; electrical gear (Eaton, Hubbell) less |
|  | Vertiv (VRT) | 178.82 (2026-12-08) | 375.86 (2026-05-14) | -52.4% | -2.2% | +2.3% |  |
|  | Eaton (ETN) | 329.00 (2026-12-08) | 458.55 (2026-08-12) | -28.3% | -3.4% | +0.2% |  |
|  | Hubbell (HUBB) | 433.14 (2026-12-08) | 552.52 (2026-04-23) | -21.6% | +1.2% | -1.0% |  |
|  | Siemens Energy (Frankfurt) (ENR.DE) | 126.48 (2026-12-08) | 187.62 (2026-04-24) | -32.6% | +1.9% | -0.1% |  |
| Power producers and utilities | Constellation (CEG) | 240.12 (2026-12-08) | 376.35 (2025-12-11) | -36.2% | -3.8% | -1.3% | Merchant producers partly priced; regulated utilities NOT |
|  | Vistra (VST) | 131.07 (2026-12-08) | 179.39 (2026-01-15) | -26.9% | +5.0% | +1.4% |  |
|  | Talen (TLN) | 365.52 (2026-12-08) | 438.12 (2026-06-22) | -16.6% | +7.9% | -0.9% |  |
|  | NRG (NRG) | 97.17 (2026-12-08) | 181.92 (2026-02-24) | -46.6% | +10.1% | -1.5% |  |
|  | XLU utilities fund (XLU) | 43.71 (2026-12-08) | 46.75 (2026-02-27) | -6.5% | +1.3% | -1.0% |  |
| Data-center landlords and builders | Equinix (EQIX) | 993.56 (2026-12-08) | 1,105.10 (2026-06-22) | -10.1% | -1.4% | -1.4% | Landlords and grid builder Quanta NOT; mechanical builders partly |
|  | Digital Realty (DLR) | 166.62 (2026-12-08) | 201.18 (2026-04-20) | -17.2% | -4.4% | +0.1% |  |
|  | Quanta (PWR) | 620.93 (2026-12-08) | 784.99 (2026-05-06) | -20.9% | +14.8% | -0.3% |  |
|  | EMCOR (EME) | 648.78 (2026-12-08) | 942.76 (2026-05-06) | -31.2% | +6.6% | -0.5% |  |
|  | Comfort Systems (FIX) | 1,136.89 (2026-12-08) | 2,063.66 (2026-06-22) | -44.9% | +11.8% | -0.2% |  |
| GPU-rental companies (borrowed to build) | CoreWeave (CRWV) | 44.87 (2026-12-08) | 137.98 (2026-05-06) | -67.5% | -3.3% | -0.8% | Priced, fully |
|  | Nebius (NBIS) | 92.54 (2026-12-08) | 286.69 (2026-06-18) | -67.7% | -28.5% | -1.2% |  |
|  | IREN (IREN) | 13.35 (2026-12-08) | 67.84 (2026-05-27) | -80.3% | -38.3% | +0.6% |  |
|  | Applied Digital (APLD) | 12.92 (2026-12-08) | 49.65 (2026-05-28) | -74.0% | -16.9% | -2.0% |  |
|  | Core Scientific (CORZ) | 11.13 (2026-12-08) | 29.16 (2026-06-18) | -61.8% | -5.4% | -0.8% |  |
| Benchmarks | SPY (S&P 500) (SPY) | 724.37 (2026-12-08) | 779.09 (2026-10-06) | -7.0% | -1.5% | +0.4% |  |
|  | QQQ (Nasdaq-100) (QQQ) | 649.73 (2026-12-08) | 759.66 (2026-10-06) | -14.5% | -1.0% | +0.9% |  |
|  | RSP (equal weight) (RSP) | 217.81 (2026-12-08) | 223.33 (2026-11-04) | -2.5% | +0.8% | +0.0% |  |

**Tiers ranked by how little they have moved against how exposed they are** (exposure is my judgment of the share of each tier's business that depends on AI building, not a measured figure):

| Rank | Tier | Median fall | Exposure | Read |
|---|---|---|---|---|
| 1 | Network switching (Arista, Cisco) | Arista −10.8%, Cisco −9.3% | HIGH for Arista (the large cloud builders are its biggest buyers); medium for Cisco | NOT priced; both up over one month (+13.2%, +24.7%) |
| 2 | Data-center landlords (Equinix, Digital Realty) | −10.1%, −17.2% | HIGH for Digital Realty (hyperscale leasing); medium for Equinix | NOT priced |
| 3 | Grid builders and electrical gear (Quanta, Hubbell, Eaton) | −20.9%, −21.6%, −28.3% | MEDIUM-HIGH (data centers plus utility grid spending) | Partly |
| 4 | Regulated utilities (XLU) | −6.5% | MEDIUM (load-growth plans sit in rate plans) | NOT priced |
| 5 | Merchant power producers (Talen, Vistra, Constellation, NRG) | −16.6% to −46.6%, median −36.2% of the four | MEDIUM-HIGH | Partly |
| 6 | Large spenders ex-Oracle (Amazon, Microsoft, Meta, Alphabet) | −8.7% to −29.2% | Mixed: a cut lifts their free cash but hits their cloud sales to AI labs | Not priced, but a cut is not plainly bad for them |
| 7 | Power equipment and cooling (GE Vernova, Vertiv, Siemens Energy) | −37.1%, −52.4%, −32.6% | HIGH | Largely |
| 8 | Servers and contract builders | median −41.8% | HIGH | Largely |
| 9 | Chips and chip equipment | median −40.6% (SOXX −40.0%, Nvidia −45.6%) | HIGH | Largely |
| 10 | Optics (Ciena, Coherent, Lumentum, Credo) | −46.0% to −70.0% | HIGH | Largely |
| 11 | Memory | median −56.9% | HIGH | Largely |
| 12 | GPU-rental companies | median −67.7% | HIGHEST | Fully |

⚠️ A big fall is not proof a tier has priced a spending cut. Most highs were set in June, before the November chip crash; the falls carry rate, valuation and positioning as well. And the unmoved names are not pure AI plays: Equinix is mostly retail colocation, Cisco is mostly enterprise, XLU is the whole utility sector.

## 2. Stock moves or actual cuts?

| Item | What it shows | Source, date | Grade |
|---|---|---|---|
| Spenders' guides | Q3 guides RAISED, no year-on-year cut; Amazon "meaningfully more" in 2027, Alphabet "increase significantly", Meta still budgeting | Company Q3 prints Oct 2026 [KB-335]; 2027 wording via search summaries | primary for Q3; secondary for 2027 wording |
| Microsoft | Trimmed its calendar-2026 plan to about $170B from about $175B because third-party capacity slipped into 2027; one source calls it partly an accounting change; shifting toward leased compute | search summaries 12/08; TrendForce 12/04 [KB-538] | secondary |
| Industry forecast | TrendForce: 2027 AI server growth cut 36% to about 30%; top-nine cloud capex 2027 about $1.46T (+55%); expects Oracle to cut "more substantially"; GPU financing tightened after Nvidia's executive turmoil | TrendForce release 12/04, read at source [KB-538] | primary (forecast, not a company act) |
| GPU-rental companies | Bloomberg Intelligence 2027-2030 neocloud capex forecast cut about 40% to $754.8B | titles 12/07 [KB-543] | secondary, an analyst forecast |
| Lease cancellations | Fermi's 10-Q: TensorWave's Project Matador lease terminated 11/10 under its terms, then a non-binding 600 MW hyperscaler letter of intent | search summary of the 10-Q at sec.gov | secondary (filing not read) |
| Delays | Nebius sites slipped to 1H27, contracts kept [KB-424]; Microsoft's third-party slips (above) | Nebius FAQ 11/12; search | primary / secondary |
| Order cancellations | none found at any equipment or server maker | searches 12/08; HPE FQ4 11/23: AI orders $4.5B vs $2.5B AI revenue, FY27 outlook raised | secondary |
| Lead times, backlog | Transformers about 128 weeks, switchgear about 44 weeks, both eased slightly in Q2; GE Vernova backlog plus slot reservations 116 GW at Q2, target at least 125 GW by year-end; Ciena backlog $8.5B at FQ3 | Wood Mackenzie and GE Vernova Q2 materials via search, mid-2026 vintage | secondary, dated |
| Memory prices | DDR5 spot $57.83 (−4.1% w/w), DDR4 $73.50 (−4.1%) at 12/04; NAND 4Q contract forecast cut to +8–13% QoQ, 1Q27 0 to −5%; DRAM forecast not shown cut | TrendForce spot 12/04 [KB-532]; TrendForce 11/19 [KB-536] | primary (my records) |
| GPU rental prices | On-demand list prices UP (4-vendor mean $5.415, +13.1%; CoreWeave node +31.1%), marketplace (Vast.ai $2.16, −4.7%) and OCPI index ($2.92, −8.5%) DOWN at 12/04 | GPU panel reading 13 [KB-533] | primary (my panel) |
| Financing | AI junk-bond market quiet about two months; Applied Digital launched $1.49B for a Meta-leased building 12/07 (8-K read) [KB-551]; ZanKore $3.1B GPU loan stalled [KB-522]; CoreWeave raised $3.0B of equity 12/07 [KB-541]; SpaceX's $51.3B Apollo GPU lease signed [KB-547]; SoftBank vehicle wrote off $2.9B of power-equipment advances (WATT KB209) | as cited | mixed |
| Relayed, not verified | "Applied Digital $3.5B bond paused (late Oct)" and "a $15B Nexus deal pushed to January" (Octus via LIQUID's memo) | LIQUID 12/08 memo | search grade; my two searches did not find the $3.5B deal |

**Plainly: no spender has actually cut.** The only real cuts are forecasts by outsiders, one small tenant's lease, delays, and money drying up for the weakest borrowers. This is still a repricing of stocks, with a financing squeeze at the edge.

## 3. Calendar to the end of January

| Date | Print | Tier it reads | Basis |
|---|---|---|---|
| Wed 12/09 by 17:30 ET | Nvidia 10-Q (DOCKET line 322) | chips; vendor financing | NT 10-Q 12/04 |
| **Wed 12/09 after close** | **Broadcom FQ4: AI revenue and the FQ1 AI guide, switch-chip commentary** | custom chips; switching (no Arista print until February) | Broadcom release 11/09 |
| Thu 12/10 before open | Ciena FQ4: cloud orders, backlog | optics | Ciena notice 11/12 |
| Thu 12/10 | TSMC November sales 6-K | chips | registered |
| Thu 12/10 | ERCOT Batch Zero report (WATT's) | power | WATT register |
| **Mon 12/14 after close** | **Oracle FQ2 results: capex plan, contract backlog, prepayments** | spender; landlords and builders of Oracle sites | Oracle's release 12/07 (PR Newswire, read via reprints); call 5:00 pm ET; no 8-K; third-party 12/10 superseded [KB-555] |
| about 12/11 | Applied Digital $1.49B notes price, or not | AI borrowers | 8-K 12/07; date estimated |
| Fri 12/11 | GPU panel reading 14; Mag-7 slot 14 | rentals; concentration | registered |
| about 12/15 | Oracle 10-Q: leases not yet commenced vs $288B, $3.3B guarantee | landlords | registered, estimated |
| Wed 12/16 before open | Jabil FQ1 | contract builders | Jabil release 12/02 |
| Thu 12/17 | Micron FQ1 and guide (pre-stated TURN test) | memory | Micron release 11/19 |
| Tue 12/22 | PJM 2029/30 capacity auction results (WATT grades) | utilities, power producers | WATT register |
| about 1/7 | Samsung Q4 preliminary | memory | estimated from habit |
| about 1/14 to 1/15 | TSMC Q4 and 2027 capex guide | chips, equipment | estimated |
| about 1/27 | GE Vernova Q4 | power equipment | registered, estimated |
| late January | Microsoft and Meta Q4 calls (2027 capex), Microsoft 10-Q leases vs $364.6B | spenders; landlords | estimated, not set by the issuers |
| about 2/5 | Alphabet and Amazon | spenders | estimated (EXIT_PROTOCOL §4c) |

**Which print comes first for the tiers that have not moved:** switching, Broadcom 12/09; landlords and builders, Oracle 12/14 (results) and about 12/15 (10-Q); utilities and power producers, PJM 12/22; grid builders and electrical gear, GE Vernova about 1/27 and the hyperscalers' late-January budgets. The unmoved tiers' own reports (Arista, Digital Realty, Equinix, Quanta, Eaton) all fall in February, after the spenders have spoken.

## 4. Power: the demand side

WATT owns power prices and grid response; these are its dated records, not re-graded (`AGENTS/WATT/STATUS.md`, record 2026-12-05): its data-center demand channel is held at 4; the contracted record was still growing at the last prints (AEP +15 GW signed in Q3, 84 GW contracted by 2031; CRA estimates about 11.5 GW of PJM's 2030 data-center demand cannot be served); no named November cancellation, utility forecast cut or queue-withdrawal wave found; the 11/20 to 11/25 fall in GE Vernova (−17.6%), Vertiv (−21.3%) and Vistra (−12.9%) against SPY −6.8% and XLU −0.6% was graded an equity repricing with no demand event under it [WATT KB225]. PJM's market monitor tracks 4,016.9 MW cancelled or delayed (not an adopted forecast). The 2029/30 auction runs 12/09 to 12/15 with results 12/22.

My side, how much of the build is contracted to named AI tenants: the named contracts I hold are with investment-grade spenders or carry a guarantor: Nvidia's own guarantee book is $118.0B at 10/25, of which $105.0B is SB Energy's power-and-compute build for OpenAI and $9.5B new "power and systems credit support" [KB-526]; SpaceX's $51.3B GPU lease [KB-547]; Applied Digital's Meta-leased buildings [KB-551]. I could not size the whole contracted share in this session (see gaps).

What a cut does: signed long-term contracts with the large spenders do not get cancelled first; they slip (energization dates move, sites are deferred: Nebius, Microsoft's third-party capacity). What reprices first is the UNCONTRACTED part: merchant power producers pricing in AI load (Vistra, NRG, Constellation's open fleet: already 28% to 47% off), utility load forecasts that sit in rate plans, and the queue requests that were never contracts. A cut would show first as a PJM clear below the cap, an ERCOT withdrawal-led shortfall, or a utility trimming its data-center load forecast, not as a broken contract.

## 5. The forward view

**Which tier next, and by what route.** If the spending cut is real, it moves along the money: Oracle and the borrowers first (they need outside money and the market is shutting), then the landlords and builders of their sites (Digital Realty and the grid builders), then the switch makers once the cash-rich four slow their own builds. The cash-rich four can keep spending from their own cash flow (combined free cash after capex about +$32.7B over twelve months, but Amazon −$46.9B and Oracle −$28.7B, HENRY's figures [KB-523]), which is why the core can hold while the edge breaks.

**Earlier build-outs compared.** Telecom and fibre, 2000 to 2002 (from memory, dates not re-checked this session): the weakest buyers (the new local phone companies) lost access to junk-bond money first, in 2000; the equipment makers' stocks peaked a few months after them (Nortel, Corning, JDS Uniphase in 2000); their ORDERS broke only in early 2001, when the big carriers cut budgets; the vendors had bridged customers with their own financing (Lucent and Nortel, n = 2, my row 322's base rate). The match is good at the edge: GPU-rental companies stand where the new phone companies stood, Nvidia's guarantees stand where vendor financing stood, and the chain's stocks peaked (June to October) at about the same time as or after the borrowers' (May to June). The match is poor at the core: in 2000 the big buyers were indebted phone companies that had to cut; today the four largest buyers pay mostly from cash. So the analogy says the edge-to-supplier step is already happening, and the order break, if it comes, is two to three quarters out (spring 2027 prints). Railways in the 1840s and the late-1990s data-center hosting bust (Exodus) are weaker comparisons and I lean on neither.

**Observations that would tell Will it has started (first one first):**

1. **Broadcom, Wed 12/09:** an FQ1 AI-revenue guide at or below FQ4's AI revenue (FQ4 expected about $21.7B, a preview's figure) would be the first sign the cash-rich spenders slowed their own chip programs. Source: Broadcom's 8-K. Odds it guides AI revenue up again: about 0.75.
2. **Applied Digital's $1.49B notes, about 12/11:** withdrawn, or priced 150 basis points or more over initial talk = my S5 red band; priced at talk = the money is still there for strong tenants. Source: Applied Digital's pricing 8-K. Odds it prices (not withdrawn) by 12/18: about 0.80; flexed 150 bp or more: about 0.10.
3. **Oracle, Mon 12/14 after the close (10-Q about 12/15):** a lower spending plan than its September figure, or a fall in its not-yet-started data-center leases from $288B (8/31). Source: Oracle's release and 10-Q. Odds of a lower spending plan: about 0.40.
4. **PJM auction, 12/22:** a clear well below the cap would be the first market sign that contracted AI load is doubted. Source: PJM results, WATT's grade.
5. **Late January:** any of Microsoft, Meta, Alphabet or Amazon guiding 2027 spending below 2026. That is my S1 letter (a capex cut year on year). Odds: about 0.07.

**Odds basis, and how thin it is.** All unscored (not registered: the registration rule asks for a resolver I can grade at a fixed date, and I chose not to add ledger rows in this bounded session). Basis: the spenders' own October wording and TrendForce's December forecast (both still growth); Oracle's position (stock −60%, free cash −$28.7B, TrendForce's named expectation); one historical sequence (2000 to 2001, n = 1 for the order break, n = 2 for vendor financing). These are judgments with very few cases behind them. A further one for the unmoved tiers as a group: about 0.25 that their median falls 10 points or more behind the S&P by 1/31, because the trigger most likely to move them (the four's January budgets) lands at the very end of that window.

## What I could not establish

- Oracle's current capex figure (not read this session). Its results date IS set: Mon 12/14 after the close (Oracle's 12/07 release, read via reprints; Oracle's IR news list did not render to my fetch; no 8-K; checked 15:50 ET) [KB-555].
- The share of the US power build contracted to named AI tenants as one number: not built; it needs utility filings by utility.
- Whether Microsoft's move to leased compute moves spending to the landlords (good for Digital Realty) or cuts it: in the capex lines a shift and a cut look the same until the lease notes are read (Microsoft's 10-Q, late January).
- The relayed Applied Digital $3.5B pause and the $15B Nexus deal: not found by me; they stay search grade.
- Fermi's 10-Q, HPE's backlog figure ($8.8B or $10.5B by source) and Ciena's FQ4 orders: search summaries only.
- Equipment order trends after mid-2026: no December data found.

## Inbox (drained, every sender)

Census before: top-level 1 · WALTER/ 2. After: 0 · 0.
- **WALTER SIG-W-20261208-015 (acted):** the Bloomberg headline that the US accuses a Chinese executive over Megaspeed is the DOJ superseding indictment I already read at justice.gov at midday (KB-544, Shao). Nothing new; no change to the Megaspeed record or to my 10-Q read order. The FT item on chips rerouted through Europe is logged as small news for my supply channel (ZHAO owns policy) [KB-550].
- **WALTER SIG-W-20261208-016 (info-only):** Citigroup's investment-banking guide; not my channel; logged with the link that Citi is one of the five banks on the stalled ZanKore GPU loan [KB-550].
- **CYPHER, NHN Cloud and the Nvidia driver flaw (consumed):** a tenant-isolation flaw in a shared GPU cloud is a cost and trust problem for GPU renters, not a demand or spending event; no channel moves; it would matter only if Nvidia issues an advisory forcing fleet-wide downtime or a provider names lost customers. CYPHER keeps the CVE and advisory watch [KB-549].

## Records

KB-VULCAN-549 to 555 (553 is the price table above); six dated prints registered in `docket/CATALYSTS.tsv` (Broadcom 12/09, Ciena 12/10, Applied Digital pricing about 12/11, Oracle results 12/14, Jabil 12/16, PJM results 12/22); STATUS header, S1 live read and bottom line updated; no score, band, letter or fired count moved (composite 16/25). Packet to TERRY: `AGENTS/TERRY/inbox/2026-12-08_from-VULCAN_forward-look-chain.md`.

## SKIPPED

- Pull and push: skipped per the launch message and the common brief.
- Prediction registration: views left unscored (above).
- THESIS rewrite (owed before 12/17): not this session's task; still owed.
- Software names' December dates other than Oracle (Adobe and others): not established; cut for depth on parts 1 and 2.
- Sizing the contracted power share (part 4): cut, named under gaps.

## COMPLETION — VULCAN — 2026-12-08
STATUS: ✅ DONE (forward look 3 of 4; row 322 still waits for the 10-Q)
CHANGED: AGENTS/VULCAN/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, LESSONS.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/KB_GENERAL.tsv, workbook/KB.tsv, archive/STATUS_EXCERPTS_2026-12-08.md, archive/SCRATCH_ARCHIVE_2026-12-08.md, 3 inbox moves}; AGENTS/TERRY/inbox/2026-12-08_from-VULCAN_forward-look-chain.md; this memo
RESULT: Chain table on 12/08 closes, 49 names in 9 tiers (KB-553): most tiers 40-70% off June highs (GPU renters median -67.7%); least moved against exposure: switching (Arista -10.8%), DC landlords (Equinix -10.1%, DLR -17.2%), grid builders and electrical gear (Quanta -20.9%), utilities (XLU -6.5%). No large spender has cut (KB-554). Oracle results set for Mon 12/14 after close (KB-555); six prints registered. Composite 16/25 unchanged.
GAPS: Nvidia 10-Q NOT filed at 15:30:54 or 16:03:18 ET 12/08 (row 322 waits; deadline 17:30 ET 12/09). Contracted share of the power build not sized; Oracle capex figure, Fermi 10-Q, HPE backlog read only via search; relayed APLD $3.5B pause not found.
WILL_NEEDS: None.
FOLLOW-UP: PROME re-dates DOCKET line 1075 (Oracle results 12/14; 10-Q still estimated about 12/15). Wake VULCAN at the Nvidia filing and for Broadcom 12/09 / Oracle 12/14 reads if wanted. Pushes for VULCAN commits are PROME's (push skipped).
