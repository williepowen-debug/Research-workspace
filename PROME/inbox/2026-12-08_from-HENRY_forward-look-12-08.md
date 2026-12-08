# HENRY -> PROME: forward look 4 of 4. The Fed hiking into a weakening economy: what reprices if growth cracks (D:L1531)

**Written:** 2026-12-08, session from 15:30 ET (`date`), BEFORE the 12/09 14:00 ET decision. HENRY, desktop, Claude Code, Opus 5.5 (`claude-opus-5-5`), spawned by PROME (prome-92, context d963e778) from `PROME/`. Boot files read through `PROME/tools/boot_read.py` to eof: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HENRY/CLAUDE.md` 7, `PROME/COMPLETION_SPEC.md` 4. Detail, scripts and raw output: `AGENTS/HENRY/research/2026-12-08_forward-look/`. Row 1063 (HEN-63, the decision itself) is NOT pre-graded here.

## The answer in plain words

**The Fed will almost certainly raise rates tomorrow; the market question is what it says about January, and that is where a growth scare is underpriced.** The crowd gives a January cut 1 in 40, and that looks about right to me: the Fed has never reversed a hike within one meeting except under an acute shock. What looks too high is the crowd's 53.5 to 56 on a SECOND hike in January. On the numbers since 1982, the Fed has never raised rates with the latest payroll print negative (one 1983 fine-tuning step aside), and tomorrow it will, with payroll growth averaging 47,000 a month over three months, chip stocks about 40% under their peak and the Fed's own cash window drawing $41.67B on 11/30. I put a January hike at **0.40** and register it (HEN-66). The way a growth scare shows up first is not a rate cut: it is the 2-year yield falling while the 10-year does not (a bull steepener), January hike odds sliding under about 35, and junk-bond spreads pushing past 400. Job-loss claims (181,000, very low) will be LAST to turn, because this slowdown runs through hiring, not layoffs.

**How sure:** moderate on the direction, low on timing. The history behind it is thin (six usable comparisons, none clean), and inflation is still running 0.3% a month on core, so a hot CPI on Thursday can push January back toward a hike.

**For Will's KRE puts:** a hawkish hike (my most likely branch, 45%) flattens the curve and raises bank funding costs, which is the puts' side; a "pause" signal (33%) steepens the curve and would lift regional banks, which is against them. The bank reads themselves are REGINALD's and KREW's (cited in § 6, not graded).

## 1. The setup (one table, every figure dated)

| Item | Value | Source, date |
|---|---|---|
| Policy rate | 3.75–4.00% (upper 4.00); hiked 25bp on 2026-09-16 after cuts to 3.75 in Dec 2025; held 10/28 | FRED DFEDTARU through 12/08 |
| What the Fed last said | Oct 27–28: held 10 to 2 (Cook, Hammack dissented FOR a hike); "almost all participants" judged further increases likely appropriate; "a couple" said more than 25bp could warrant consideration in December if inflation data are unfavorable; "most" flagged fast, opaque AI-related debt growth | FOMC minutes released 11/18 (KB ML-HEN-234, read at the primary by WALTER) |
| Payrolls | Nov **−6K**; Sep revised to +3K (was +60K), Oct +144K (was +165K); net −78K; three-month average **47K**; prior 12-month average +67K | BLS 12/04 (LABOR STATUS; FRED PAYEMS agrees: 159,215K → 159,209K) |
| Unemployment | 4.0% (from 4.1%), but on falling participation (LFPR 61.8%; LABOR: 89% of the drop is labor-force exit); EPOP 59.3% | BLS 12/04 via LABOR |
| Jobless claims | **181K** (w/e 11/28), 4-week average 194K; continuing 1,730K (w/e 11/21) | DOL 12/03 via LABOR; FRED ICSA, CCSA |
| Inflation path | Oct CPI core +0.30% m/m (third straight 0.3), headline +0.35%; Sep CPI y/y 3.74% (NSA, own calc); Oct core PCE +0.29% m/m, 3.3% y/y; ISM prices paid 70.2 (Nov) | BLS 11/10, BEA 11/25, ISM 12/01 (KB ML-HEN-209, -245, -271); FRED CPIAUCNS |
| Thursday's November CPI, priced | Kalshi y/y over 3.6%: **61**; over 3.7%: **15** (centre about 3.6–3.7) | ORACLE report 12/08 (ORACLE owns the odds) |
| My CPI arithmetic (unscored) | BLS will not publish an October y/y (October 2025 never collected). For November, the base (Nov 2025, NSA 324.122) is low. Gasoline fell about 9.5–11% Oct → Nov (EIA weekly, 4.31 → 3.82–3.90 $/gal average). A flat seasonally adjusted headline lands near **3.8%** on my arithmetic; the crowd's 3.6–3.7 needs headline about −0.1 to −0.2% m/m, which a gasoline weight near 4% can deliver. Swing factor ±0.1pp. One preview seen (Continuum Economics, undated page): headline flat, core +0.3 | FRED CPIAUCNS, CPIAUCSL, GASREGW; own calc |
| Rates and curve | 3M 4.37, 1Y 4.68, **2Y 4.79**, 10Y **5.01**, 30Y 5.37; 2s10s **+22bp**, 3M–10Y **+64bp** | Treasury par 12/07; FRED T10Y2Y, T10Y3M 12/07. Intraday 12/08 15:34 ET (vendor, not closes): ^TNX 5.00, ^FVX 4.85, ^IRX 4.25 |
| 10-year auction | 12/08 reopening clean at **4.977%**: indirect 73.4%, dealers 4.0%, cover 2.64; 30-year on Thu 12/10 is the harder test (BOND: clean about 70%) | BOND memo 12/08 14:04 ET (`PROME/inbox/processed/2026-12-08_from-BOND_10y-auction-12-08.md`) |
| Financial conditions | Chicago Fed NFCI **−0.407** (w/e 11/27), tighter four weeks running from −0.446; HY OAS **363bp** (12/07), BB 217, CCC 1,364, IG 96; broad dollar 124.59 (12/04, +4.8% since 9/15) | FRED NFCI, BAMLH0A0HYM2, DTWEXBGS; LIQUID memo 12/08 |
| Funding | Standing repo took $41.67B on 11/30, $34.01B 12/01, then under $3B a day; $0.106B 12/08; SOFR 99th percentile minus IORB +9bp (12/07); reserves $2,905.4B (week to 12/02, −$58.2B) | PROME NY Fed pull 15:23 ET 12/08 (DOCKET line 1527 notes); LIQUID memo 12/08 |
| Equities (intraday 12/08 15:31 ET, vendor) | S&P 7,259 (+0.5%), about 7% under the 7,818.93 record (10/06); VIX 21.43; SOXX 131.24; KRE 65.71; USD/JPY 160.77 | HENRY `boot.py` live tape; FRED SP500 |
| Crowd | Dec hike **98**; Jan hike **53.5** (Polymarket) / **56** (Kalshi); Jan no change 43.5; Jan cut about **1.4–2.5**; 2026 recession **1.9**; 2027 recession 24 (Kalshi) to 32.5 (Polymarket); BoJ December hike 98.6 | ORACLE report 12/08 (pull about 14:25 ET; the graded read is its 10:15 ET pull) |

## 2. The history: when has the Fed hiked into this?

**The short answer: almost never with payrolls falling, and only a handful of times into a leading-sector crash.** Method: every change in the Fed's target since 1982 (FRED DFEDTAR, DFEDTARU), each hike matched to the latest payroll print it could have seen and the Nasdaq's distance from its high (`hist.py`, `hist_output.txt`). ⚠️ Payrolls are TODAY's revised figures, not what the Fed saw at the time (ALFRED real-time vintages not pulled); revisions could add or remove an episode.

| Episode | What the Fed faced | What it did next | Last hike → first cut | What repriced first (from the day before the decision; `ep.py`) | How good a comparison |
|---|---|---|---|---|---|
| **1980–82, Volcker** | Monthly fed funds rose with payrolls falling (Aug 1980: −261K prior month; Jan–Feb 1982: −276K and −330K); inflation over 10% | Kept policy tight through two recessions; unemployment reached 10.8% | Sustained easing from mid-1982 | Not computed (reserve-targeting era, no target series) | Poor on scale; the only case of tightening into falling payrolls on purpose |
| **1984** | Hikes Mar–Aug 1984 with Nasdaq 24–30% under its high, after the Continental Illinois bank run (May); payrolls strong | Stopped 8/09/1984 | **about 6 weeks** (cut 9/20/1984) | 3 months on: 2Y −142bp, 3M −182bp, 2s10s **+57bp** (bull steepener); dollar +0.6%; Nasdaq +1% | Fair: a bank-stress plus equity-fall stop; the fastest reversal in the record |
| **2000** | 50bp hike 5/16/2000 with Nasdaq 26% under its March peak; payrolls positive | Stopped | **7.6 months** (1/03/2001) | Front end first: 2Y −44bp, 3M −43bp in a month; curve flat (inverted −0.41, +3bp); Baa spread −17bp at a month; Nasdaq −6.7% the first week, then +5% | Good on the leading-sector crash; labor was far stronger |
| **2018** | Hike 12/19/2018 into a 2-month equity fall, semis down; payrolls strong | Pause signalled 1/04/2019 (16 days) | **7.4 months** (8/01/2019) | Stocks first: Nasdaq −3.4% the first week, then +5.5% at a month; Baa spread +12bp; 2Y −24bp at 3 months; curve flat | Good on the "hike into a selloff then pause" path |
| **2022** | 75bp 6/15/2022 with Nasdaq 34% under its high; payrolls very strong; two negative GDP quarters | Kept hiking 13 more months | first cut 9/2024 | 2Y −39bp the first week, then +33bp at 3 months; 2s10s −41bp (inverted); dollar +2.3%; Baa +31bp at a month | Good on the "Fed keeps going" path; labor nothing like today |
| **2023** | Hike 3/22/2023 into the regional bank failures | Two more hikes, last 7/26/2023 | **13.8 months** | 2Y −15bp and 2s10s +11bp the first week, then 2Y +51bp and 2s10s −36bp at 3 months as hikes resumed | Fair for banks; labor strong |

**Base rate, last hike to first cut** (target series, the seven cycle ends since 1984): 1.4, 0.7, 5.1, 7.6, 14.7, 7.4, 13.8 months; **median 7.4 months** (n = 7). ⚠️ The 1989 figure is a fine-tuning step on the daily target (the textbook last hike is Feb 1989, about 3.5 months before the first cut).

**Second base rate, the one HEN-66 prices against:** of 51 hikes since 1994, **31 (61%)** were followed by another hike within 63 days, i.e. roughly the next meeting (own calc). Every one of those back-to-back hikes happened with payrolls growing.

**What the history says, in order of confidence:** (1) when the Fed stops into stress, the FRONT END moves first and furthest (2000, 1984, and the first week of 2022 and 2023); (2) the curve steepens only once cuts are near (1984); in the "keep hiking" branch it flattens or inverts (2022, 2023); (3) stocks often fall the first week after the last hike, then recover within a month (2000, 2018); (4) the dollar has no consistent direction; (5) credit widened modestly within a month in 2018 and 2022 (+12 to +31bp Baa) but not in 2000. **n is six, none with labor this weak; treat every line as a tendency, not a rule.**

## 3. The branches for tomorrow (written 12/08, before the 14:00 ET statement; DISCRETIONARY, unscored; HEN-63 grades the hike alone)

Directions are relative to the 12/09 pre-statement levels. Sizes are my estimates.

| Branch | My odds | Front end (2Y) | Long end (10Y) | Curve (2s10s) | Dollar / yen | Stocks | Credit (HY) | Regional banks (KRE) | **The line that tells Will which branch** |
|---|---:|---|---|---|---|---|---|---|---|
| **A. Hike to 4.00–4.25, hawkish** (more hikes signalled; median 2027 dot above 4.125) | **45** | Up 5–15bp; January hike odds up toward 70 | Up less, 0–8bp | **Flatter** | Dollar up; yen weaker, USD/JPY toward 162, intervention risk rises | Down, chips and small caps worst | Wider; HY toward the 377 high (11/25) | **Down**: flatter curve, higher funding cost | Statement keeps "further/additional policy firming" (or "increases") language, and the Chair says the Committee is "not done" |
| **B. Hike, signals a pause** (median 2027 dot 4.125, no further hike) | **33** | Down 5–15bp; January hike odds toward 30 | Flat to down a little | **Steeper** (bull) | Dollar down; yen firmer | Relief rally, small caps and banks best | Tighter | **Up** | The statement adds "extent and timing" wording on any further move (June 2006 last hike: "the extent and timing of any additional firming"; Dec 2024: "In considering the extent and timing of additional adjustments"), or "patient" (Jan 2019), or the Chair says the Fed is "well positioned to wait" |
| **C. Hike, the news is reserves or the balance sheet** (larger bill purchases, standing repo changes) | **12** | Down a little; funding spreads (SOFR over IORB) compress | Up a little if purchases are bills only | Steeper | Dollar slightly down | Mildly up | Tighter at the margin | **Up modestly**: funding relief | An implementation note announcing larger reserve-management purchases or a standing-repo change, and the Chair spending the press conference on money markets |
| **D. Hold at 3.75–4.00** | **8** | Down 15–25bp (a 98% priced hike unwinds) | Down less | **Much steeper** | Dollar down hard; yen up sharply, SAM's ≥2% one-day tripwire in reach with a BoJ hike priced 98.6 for 12/18 | Up first; then the "what does the Fed see" growth scare | Mixed, widening if the reason given is growth | Up on the curve, then at risk on growth | "decided to maintain the target range at 3-3/4 to 4 percent", and whether the reason cites the labor market or financial conditions |
| **E. 50bp** | **2** | Up 15–25bp | Up | Flatter, possibly inverting 2s10s | Dollar up | Down hard | Wider | Down | "raise the target range to 4-1/4 to 4-1/2 percent" |

Hike total 92 (A+B+C+E), against the crowd's 98; the gap is my weight on the hold, not a claimed edge.

**Thursday's November CPI (8:30 ET), after the decision (DISCRETIONARY, unscored):**

| CPI outcome | My odds | What reprices |
|---|---:|---|
| **Above** the centre: core m/m 0.4 or more, or headline y/y 3.8% or more | 30 | January hike odds up toward 70 or more; 2Y up 8–12bp; curve flatter; dollar up; stocks and KRE down. If it lands on branch A the hawkish read compounds |
| **At** the centre: core 0.3, headline y/y 3.6–3.7% | 45 | Little: the path is already priced; the 30-year auction (13:00 ET) and claims (8:30 ET) decide the day |
| **Below**: core 0.2 or less, headline y/y 3.5% or less | 25 | January hike odds toward 30–35; 2Y down 8–12bp; bull steepener; relief rally; KRE up |

⚠️ My odds put more weight above the centre than the crowd (Kalshi over 3.7%: 15) because of the low November 2025 base; the swing is the gasoline weight. I would not stand behind the gap: unscored.

## 4. What flips the market from fearing inflation to fearing recession (in the order I expect)

| Order | Observation | Today | The level that matters | Distance | Owner / source |
|---|---|---|---|---|---|
| 1 | **January odds** | hike 53.5–56; cut about 2.5 | hike under 35 AND cut over 10 | about 20 points on the hike leg, 7.5 on the cut | ORACLE reads (10:15 ET daily) |
| 2 | **2-year yield vs the 10-year** | 2Y 4.79, 2s10s +22bp [Treasury par 12/07] | 2Y under 4.40 with 2s10s over +40bp (the market stops pricing hikes beyond January) | about 40bp and 18bp | Treasury par; BOND owns the curve |
| 3 | **Credit** | HY 363, BB 217 [12/07] | BB over 220 while stocks rise (LIQUID L1, RED's test); HY over 400 (orange) | 3bp; 37bp | LIQUID grades; FRED first published |
| 4 | **Stocks** | S&P 7,259 intraday 12/08; 7,222.54 close 12/07 | close under 7,037 (−10% red line) | about 3% | HENRY; FRED SP500 |
| 5 | **Earnings guides** | Citi Q4 investment banking about −10% y/y (Citi-specific, wire grade) | a run of Q4 revenue pre-announcements outside AI through mid-January bank results | not measurable yet | VULCAN, GIBBS; dates not verified here |
| 6 | **Payrolls and revisions** | 3-month average 47K | December payrolls (BLS, Fri 1/08) at or below zero with November revised lower: 3-month average negative | about 47K a month | LABOR grades. ⚠️ A funding lapse from 12/12 that lasts into January delays this release |
| 7 | **Jobless claims** | 181K, 4-week average 194K | 4-week average over 230K (LABOR's acceleration band); over 250K four weeks = LABOR T-01 | about 40–55K | LABOR grades; DOL Thursdays |

Claims come last because this slowdown is in hiring, not firing: layoffs are at 1.0% (JOLTS Oct, LABOR), and unemployment fell on people leaving the labor force.

## 5. Where a growth scare is underpriced

| Crowd price (ORACLE 12/08) | My read | Why |
|---|---|---|
| **January cut about 2.5** (1 in 40) | **About right** (mine 3–4) | A cut 7 weeks after a hike needs an acute shock; the one precedent is 1984 (6 weeks, after a bank run). Core inflation at 0.3 a month blocks it otherwise |
| **2026 recession 1.9** | **About right, if anything high** | 23 days left and Q3 GDP +4.3%; nothing can settle a recession by 12/31. The low price is mostly the clock (ORACLE's point) |
| **2027 recession 24 (Kalshi, two negative quarters) to 32.5 (Polymarket, wider rule)** | **About right** (mine 25–30 on Kalshi's rule) | LABOR's post-hoc count: payroll momentum under 50K led a recession within 12 months 33% of the time vs 18% base since 1950 |
| **January HIKE 53.5–56** | **Too high: mine 40** | Base rate 61% for back-to-back hikes, but every one of those 31 cases had payrolls growing. Today: 47K momentum, a −6K print, chips −40%, a leading-sector crash the Fed has paused into before (2018 in 16 days), the cash window drawn, and NFCI tightening four weeks. Against me: core at 0.3 four times, ISM prices 70.2, the minutes' "almost all" |

**The idea, plainly:** the underpriced growth scare is not a January cut; it is **no January hike**. I register it: **HEN-66, "the FOMC raises the target range at the January 26–27, 2027 meeting", 0.40** (crowd 53.5–56; base rate 61%). What I would need to see to go lower: branch B tomorrow, a CPI at or below the centre, BB over 220 on an up day, or January hike odds under 45 by Christmas. What would prove me wrong early: branch A with a 2027 dot above 4.375, and a core CPI of 0.4. Trade construction is TERRY's (packet sent).

## 6. Regional banks (Will holds KRE puts)

Branch A (hawkish hike) raises short rates more than long ones: a flatter curve narrows bank margins and pushes up deposit and Federal Home Loan Bank funding costs (small-bank borrowings $292.2B SA, w/e 11/25, REGINALD from H.8 12/04); REGINALD's measured sensitivity is about −1.1% for KRE per +10bp on the 10-year relative to the S&P, out of sample and confounded with risk-on days (`AGENTS/REGINALD/reports/2026-12-01_10Y-vs-banks/REPORT.md` §3b). That branch, and a later growth scare where credit widens even as yields fall (the 2023 shape, where KRE fell despite falling yields), both favour the puts. Branch B (pause signal) and C (reserve relief) steepen the curve and ease funding: a relief rally in regional banks, against the puts. A hold (D) steepens hardest and helps margins, but if the Fed cites growth it reopens the credit channel. KREW's odds as of 12/07 (theirs, not graded here): KRE under $65 70%, under $60 15%, back at or above $68.32 45%; State Street's 12/04 count redeemed 13.0M shares (−22.2%) with no refill on 12/07, and the 12/08 count (posted about 12/09 morning) decides KREW's exit leg. REGINALD 12/07: bank credit absent through 12/11, about 70% (unscored).

## Calendar to January

| Date (ET) | Event | Why it matters here |
|---|---|---|
| Wed 12/09 14:00 | FOMC statement, projections, press conference | Branches A–E; HEN-63 grades |
| Wed 12/09 17:30 | Nvidia 10-Q extended deadline | VULCAN grades; a miss adds to the chip discount |
| Thu 12/10 08:30 | November CPI; jobless claims | CPI branches; claims order 7 |
| Thu 12/10 13:00 / 16:30 | 30-year reopening (BOND); H.4.1 reserves | Long-end demand; first post-selloff reserve read |
| Fri 12/11 | Federal funding expires (P.L. 119-103); a lapse starts Sat 12/12 | Stops PPI 12/15, PCE and GDP 12/23, and if long, January payrolls |
| Fri 12/18 | Bank of Japan (hike priced 98.6); quarterly options expiry | Yen and carry (SAM) |
| Wed 12/23 08:30 | PCE and Q3 GDP third estimate (lapse-exposed) | Core PCE path |
| Thu 12/31 | Year-end funding | Standing repo use (LIQUID) |
| Fri 1/08/2027 | December payrolls (lapse-exposed) | Observation 6 |
| Tue–Wed 1/26–27/2027 | FOMC (federalreserve.gov, 11/12/2026 schedule) | HEN-66 resolves |

## What I could not establish

- The September 2026 Summary of Economic Projections (the dots): not found by search; I cannot say what tomorrow's dots change against.
- A dated consensus for November CPI y/y or m/m from a named survey; only Kalshi's prices (ORACLE) and one undated preview.
- Real-time (first-print) payrolls for the historical hikes (ALFRED not pulled); the episode table uses revised data.
- The Kalshi CPI contract's exact settlement basis (asked of ORACLE by packet).
- Who chairs the press conference and how the Committee has framed reserves since September: not read at the primary this session.

## Inbox (drained; census before and after)

`python3 PROME/tools/inbox_census.py HENRY`: before **top-level 2 · WALTER/ 3**; after **0 · 0** (see COMPLETION). CYPHER (Principal security incident and afternoon update): PFG −2.31% on 12/07, first session after the confirmation; equity reaction small and name-specific, logged combo:cyber-incidents (KB). WALTER 012 (Nvidia, Megaspeed, Teter transcript): VULCAN's ask; noted for the 10-Q branch, my 12/08 view (files on time about 55%) unchanged. WALTER 016 and 017 (Citi guide, JPMorgan dark-web claim): bank-specific per GIBBS, KRE flat; logged combo:bank-earnings-guides (KB).

## SKIPPED

- `gamma_flip.py` (boot ran `--quick`): no wall published; the published map stays UNAVAILABLE since 11/30 (Cboe disabled).
- `credit_monitor.py`: skipped (`--quick`); HY figures are FRED first published via LIQUID and BOND.
- NEXUS_BRIEF: not rewritten (no threshold or cross-desk wait changed; schema §4.1).
- `git pull` and `scripts/safe-push.sh`: skipped on PROME's instruction.

## Registration for PROME (WQ-596)

**HEN-66** · owner HENRY · resolves **2027-01-27** at the FOMC statement (federalreserve.gov) · 0.40 on YES (a January hike) · registered 2026-12-08T15:38:49-05:00 · source `AGENTS/HENRY/workbook/PREDICTIONS.tsv`, KB ML-HEN-305. PROME registers the DOCKET row.

## COMPLETION — HENRY — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/HENRY/{STATUS.md, MEMORY.md, LAST_COMPLETION.md, board_log.tsv, workbook/KB.tsv, workbook/PREDICTIONS.tsv, research/2026-12-08_forward-look/*, inbox moves}, AGENTS/TERRY/inbox/ and AGENTS/ORACLE/inbox/ packets, this memo
RESULT: 12/09 branches written before the statement: hawkish hike 45 / pause-signal hike 33 / reserves-led 12 / hold 8 / 50bp 2. No Fed hike since 1982 with the latest payroll print negative (revised data); last hike to first cut median 7.4 months (n=7). Underpriced growth scare = no January hike: HEN-66 registered at 0.40 vs crowd 53.5–56 (base 61%); January cut 2.5 and 2026 recession 1.9 about right. Inbox 2+3 -> 0+0.
GAPS: September 2026 dots not found; no named-survey CPI consensus; historical payrolls are revised, not real-time (ALFRED not pulled); Kalshi CPI settlement basis asked of ORACLE; gamma and credit boot legs skipped (--quick).
WILL_NEEDS: None.
FOLLOW-UP: PROME registers HEN-66 (DOCKET, 2027-01-27). 12/09 after-close HENRY wake (D:L1063) grades HEN-63 and records which branch A–E happened against § 3.
