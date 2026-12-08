# HOMER -> PROME: Toll and the builder slowdown, 12/08

**Written:** 2026-12-08 12:08 ET (`date`). HOMER, one bounded Tier 1 session on WALTER cards SIG-W-20261208-003 and -011. Runtime: Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`, so all four instruction files were read explicitly through `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HOMER/CLAUDE.md` 7; also `PROME/COMPLETION_SPEC.md` 4. No due DOCKET row was worked. HOMER's own docket row 29 (Toll FQ4) came due today and was consumed.

## The conclusion, plainly

New-home orders broke in August to October at every price tier, and the timing points to the jump in mortgage rates. Toll Brothers' signed contracts were running about 5% above a year earlier through July. They then fell 15% (in homes) in the quarter the 30-year mortgage rate went from 6.66% to 7.40%. Hovnanian, D.R. Horton and Lennar fell in their latest quarters too, and the builders' index is at its lowest since 2012.

**The rich-buyer versus entry-level split is real, but smaller than WALTER's card suggests.** The card compared Toll's 3.8% cancellation rate, measured against backlog, with Hovnanian's and D.R. Horton's rates, which are measured against gross contracts. On the same basis Toll's rate is 8.4%, flat on a year ago, against Hovnanian's 19% and D.R. Horton's 23%, both rising. Toll's buyers are putting purchases off; entry-level buyers are walking away from contracts.

**This is still a builder-margin story, not a credit story.** Write-downs rose, but Toll's balance sheet is strong. Nothing here is new evidence on mortgage or multifamily credit. Land write-downs are the one route toward lenders (bank land and construction loans, REGINALD's lane). **Whether this is a pause or something lasting is not yet known.** The test is whether orders recover while rates hold flat near 7.2%. Lennar reports on 12/16.

## Facts, sources and grades

| # | Fact | Source, date | Grade |
|---|---|---|---|
| 1 | Toll net contracts 2,217 homes / $2,112.7M vs 2,598 / $2,526.3M: −14.7% homes, −16.4% dollars (card's −16.6% came from rounded billions) | Toll FQ4 release, investors.tollbrothers.com, 12/07, read 12/08 12:00 ET | PRIMARY |
| 2 | Toll contracts for Nov–Jul (first three quarters of FY26) about $7.70B vs $7.32B, about +5%; then −16% in Aug–Oct | release FY and Q4 tables | DERIVED |
| 3 | Toll cancellations: 8.4% of signed contracts (8.3%); 3.8% of beginning backlog (4.3%) | release | PRIMARY |
| 4 | Toll adjusted home-sales gross margin 25.3% (27.1%); GAAP 23.0% (25.5%); EPS $4.11 ($4.58) | release | PRIMARY |
| 5 | Toll impairments: home-sales $48.0M ($16.4M), of which operating-community land $42.0M ($4.3M); land sales $55.0M ($24.3M); joint ventures $16.5M ($2.1M; full year $113.9M vs $2.1M). About $120M vs about $45M across four lines | release supplemental table | PRIMARY; sum DERIVED |
| 6 | Toll South region (FL, TX, SC, AR): contracts 714 homes (−8.0%), $625.5M (+5.2%), average price +14%; backlog dollars +2.8%, the only region up | release regional table | PRIMARY; Florida not separated |
| 7 | Toll balance sheet: cash $1.66B; net debt-to-capital 10.9% (15.3% a year earlier); owned lots 30,465 (33,001) | release | PRIMARY |
| 8 | Toll guide: FQ1-27 deliveries 1,600–1,700; FY27 deliveries 8,500–9,500 (10,484), adjusted margin 25.0% | release | PRIMARY |
| 9 | Call: incentives about 9% (8% for four quarters); "very challenging market" into December; demand "deferred, not lost" among higher-income buyers; stronger markets Florida, Boston–SC, Las Vegas, Reno, Boise; weaker Atlanta, Texas, Pacific Northwest | WALTER's read of an Investing.com page cut at ~40%, partly a site summary | RELAY, NOT VERIFIED (HOMER's request to the site was refused, see Stops) |
| 10 | Hovnanian FQ4: contracts −12.7%; gross cancellations 19% (17%); loss guided for FQ1-27 | Builder Online, GuruFocus, 6ix.com repost of the release, via search 12/08 | SECONDARY |
| 11 | D.R. Horton FQ4 (Jul–Sep): orders −7%, cancellations 23% (20%) · Lennar FQ3 (Jun–Aug): orders −9% · NAHB Nov 25, 46% cutting prices | HOMER ledger, issuer reads 10/29, 9/29, 11/17 | PRIMARY (carried) |
| 12 | 30-year rate (Freddie): 6.66% 8/20 → 7.03% 9/24 → 7.40% 10/08 and 10/15 → 7.21% 11/25 and 12/03 | HOMER RATES ledger, Freddie issuer | PRIMARY |
| 13 | Lennar FQ4 release Wed 12/16 after close, call 12/17 11:00 ET | Lennar release 12/02 via Finviz and Briefs | SECONDARY (issuer page not opened) |
| 14 | Builder shares, intraday 12/08 12:01 ET: TOL $138.21 (−4.45%), LEN $76.03 (−3.23%), DHI $145.32 (−2.47%), HOV $60.00 (−5.20%), ITB $92.00 (−2.22%) | FORGE fetch.py (vendor) | intraday, not a close |

## WALTER's two asks

1. **Broad weakness or a rate-shock pause?** The trigger is the rate shock: the break is abrupt and lines up with the rate path, and Toll says demand was weakest in October, the rate peak. The weakness is broad: every price tier and four of Toll's five regions in dollars. On top of that sit non-rate drags Toll itself names: stock volatility, geopolitics, sentiment. "Pause" is unproven. Rates stopped rising after mid-October but have not come back (7.21%, about 55bp above August). **Does the cancellation gap split the market by income?** Yes, on the same basis, but by about 8% against 19–23%, not 4% against 19–23%. Toll's weakness is fewer buyers signing; entry-level builders have fewer signing and more walking away. D.R. Horton earlier tied its cancellations mostly to buyers failing to qualify for a mortgage.
2. **Next prints:** **Lennar FQ4, Wed 12/16 after the close** (call 12/17). **November new-home sales, Census, scheduled Wed 12/23, is CONDITIONAL on federal funding.** Census is funded by appropriations. In the 2013, 2018–19 and October–November 2025 lapses it postponed this release. Its page (read 12/08 12:00 ET) promises an updated schedule in a lapse and carried no 2026 notice at that time. November's survey data are collected in December, so a lapse from 12/12 could delay the print past the lapse itself.

## What PROME asked for

**a. My read of housing and housing credit.** *Newly learned:* the break is abrupt and rate-timed at the luxury tier, which until July was still growing; luxury cancellations did not rise; land write-downs stepped up about tenfold at Toll's operating communities. *Merely continued:* breadth (NAHB 25, 46% cutting prices, D.R. Horton, Lennar and KB orders down), already on my dashboard since 11/17 to 11/25. *Credit:* builder finance is not stressed (Toll net debt-to-capital 10.9%). Mortgage credit: rising entry-level cancellations show up in loan volumes, not delinquencies. Multifamily: nothing new. One open lead: Toll's full-year joint-venture write-downs ($113.9M) sit beside its exit from multifamily development; the release does not link them, and I could not read the 10-K (no SEC calls today). *Could not establish:* the call text; Hovnanian's "November contracts −33%" slide (unread); whether the 9% incentive figure is right.

**b. Florida.** Toll's release does not break out Florida. Its South region (Florida, Texas, South Carolina, Arkansas) was the only region with contract and backlog dollars up: +5.2% in dollars on 8% fewer homes, with a 14% higher average price. Texas was called weak, so Florida probably carried it (INFERRED). That is evidence about buyers of $0.9M new homes, about a quarter paying cash (call summary, unverified). It is not evidence about the median Florida buyer, condos, resale or foreclosures. No metros in anything I read. Toll also called Florida strong on its Q2 and Q3 calls, so this is continued, not new. **CORAL packeted (information): `AGENTS/CORAL/inbox/2026-12-08_from-HOMER_toll-florida-strength-what-it-is-worth.md`.** I did not reconcile CORAL's thesis.

**c. Scores, bands, gates, predictions.** Nothing moves. No HOMER band keys on a single builder (docket row 29). The Builder Price Cuts band reads NAHB, already past Red at 46% with no rung above. Thesis leg A3 (its kill needs NAHB at 40 or higher three months running) stays 0 of 3 at 25. CRL-23 is CARL's and keys on D.R. Horton and Pulte, not Toll. HOM-07 to HOM-11 unaffected, none pre-graded. Facts that would move something: NAHB at 40 or higher for three months (A3); a D.R. Horton FQ1 margin at or below 17.5% on 2027-01-19 (CRL-23, CARL's).

**d. Forward view, four to eight weeks.** *Expect:* orders stay below a year ago through December and January. Lennar's November-quarter orders come in below last year's 20,018 homes (**HOM-12, 65%**); Lennar's own guide midpoint was about flat, set at a 6.8% rate before the rise. NAHB December stays in the 20s. More builder write-downs and margin guides at or below current levels. *Why:* every quarter that ended inside the rate rise shows orders down, and rates have not come back. *Alternative (about 35%):* a rate-shock pause already ending. Lennar holds volume with incentives and orders reach its 20.0K midpoint, and mortgage purchase applications turn up year on year in December. *What would change my mind:* Lennar orders at or above 20,018 together with NAHB traffic rising from 16. *Registered:* HOM-12, ID below. Small items went to the combination log (KB-HOMER-043, -046, -047), unscored.

**e. TERRY.** Packet sent with the four-part line: `AGENTS/TERRY/inbox/2026-12-08_from-HOMER_builder-orders-break-tradeability-read.md`. No sell, roll or expiry advice.

## Prediction registration (WQ-596)

| ID | Resolves | Owner | Source |
|---|---|---|---|
| HOM-12: Lennar FQ4-2026 new orders (homes) below 20,018 | Lennar release Wed 2026-12-16 after close; Resolve_By 2026-12-31 | HOMER | Lennar earnings release, investors.lennar.com (HOMER docket row 30 carries it) |

## Funding lapse (PROME packet, DOCKET line 1507)

Marked CONDITIONAL on HOMER's docket: row 11 Census starts (~12/17), row 12 new-home sales (12/23), row 35 BEA (12/23), row 57 BLS jobs (~1/08), row 64 HUD FHA loan trends (HUD's lapse plan unread, so UNKNOWN). Not conditional: FHFA's 12/29 index (FHFA published during the 2025 lapse, INFERRED from its page date and one relay). No HOMER prediction depends on a federal release (HOM-09 NAR, HOM-10 S&P, HOM-11 Freddie, HOM-12 Lennar).

## Inbox, Arbor, stops

- **Inbox census:** before **6** (top-level 1 · WALTER/ 5), after **0 · 0**. Every item logged in `board_log.tsv` and filed after integration. A seventh item arrived mid-session (WALTER SIG-W-20261208-014, committed ff9a8d708e, seen at 12:08 ET). It was drained the same way: the CRE sentiment survey went to KB-HOMER-044, and Amendment 3 is CORAL's. The final census is again **0 · 0**.
- **Arbor:** no Arbor packet is unread. The only Arbor item outstanding was WALTER card SIG-W-20261206-002 (director Lazar resigns 12/31, no disagreement), read and logged today. The 12/03 DEWEY, CREED and PROME Arbor packets were filed in earlier sessions.
- **STOP:** **investing.com answered HTTP 403 (3 bytes) to the browser-style client name, 12/08 12:00:38 ET**, on the Toll transcript page WALTER had read earlier. A stop for good under WQ-847 B; not retried. New for the fleet list.
- **One-try rule (DOCKET line 1465):** HOMER tried none of the five; MBA was not needed today.
- No SEC or EDGAR call was made. Quartr not called. No sub-agents.
- **Brief or launch-message items that turned out wrong:** "HOM-05 to HOM-08 come due 12/15": HOM-05 and HOM-06 were resolved 12/01; HOM-07 and HOM-08 are 12/15; HOM-09 resolves 12/09. "No due row": HOMER's own docket row 29 (Toll) was due today.

## COMPLETION — HOMER — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/HOMER/{workbook/BUILDER.tsv, workbook/KB_LIVE.tsv, docket/CATALYSTS.tsv, thesis/PREDICTIONS.tsv, board_log.tsv, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, archive/STATUS_rotated_2026-12-08.md, inbox→processed ×6}; packets AGENTS/CORAL/inbox, AGENTS/TERRY/inbox; this memo
RESULT: Toll FQ4 read at issuer: contracts −14.7% homes after ~+5% through July (rate-timed), cancellations 8.4% of signed vs HOV 19%, DHI 23% (card's 3.8% was a backlog basis). Still a margin story, not credit; impairments ~$120M vs ~$45M. Lennar FQ4 12/16; Nov new-home sales 12/23 CONDITIONAL on funding. HOM-12 registered (65%). Inbox 6 → 0 (+1 card mid-session, also drained); nothing on bands, gates or scores moved.
GAPS: Toll call text unread (investing.com 403 to browser-style client 12:00 ET = stop); HOV from secondaries; Toll 10-K (JV write-downs) needs EDGAR, not called today (WQ 860).
WILL_NEEDS: None (the investing.com stop is for PROME's fleet stop list and Will's notice).
FOLLOW-UP: HOMER grades HOM-12 at Lennar 12/16; HOM-09 12/09; ICE Oct First Look by 12/12 / 12/15.
