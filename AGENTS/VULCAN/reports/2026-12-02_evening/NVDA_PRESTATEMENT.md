# Nvidia as a single point of failure — PRE-STATEMENT (written before the Q3 FY27 10-Q)

**Written:** 2026-12-02, 17:51 to 17:52 ET (`date`), VULCAN, on PROME's assignment item 2 (`inbox/2026-12-02_from-PROME_deeper-work-assignment.md`, af6b182c2a; Will's word 17:42 ET).
**Before the data:** Nvidia's 10-Q for the quarter ended 2026-10-25 was NOT on EDGAR at 22:51:40Z (17:51:40 ET) 12/02 (`tools/edgar_watch.py`, newest NVDA filings the 8-Ks of 11/17 and 11/23). **first public (the 10-Q): none found after search.** Deadline 12/04, or 12/09 with a Form 12b-25 (my arithmetic, KB-473).
**Scope:** a written READING inside the existing S1 (concentration) and S4 (export controls) areas. **It adds no trigger, threshold, gate, score rule or recurring report.** If a trigger ever seems needed, that is a separate decision for Will. Graded at the filing (assignment item 4) against this file, in a dated section appended below, never by editing the text above it.

## Why this exists

STATUS carries a known blind spot: **"S1 red cannot see a supplier-led break."** S1 fires only on (Mag-7 ≥40% AND breadth RSP−SPY 63d ≤ −7.5pp) OR a hyperscaler capex cut. Nvidia is 5.8245% of SPY (holdings 11/25, slot 12 [KB-485]) and now carries legal and political risk on top of China revenue risk [KB-513]. A break that starts at the chip supplier would hurt the index without tripping either S1 branch.

## (a) What I will pull from the 10-Q, and from where

Amounts in US$ millions as first published; any percentage I compute is labelled mine.

| # | Figure | Where in the 10-Q | Comparison already on record |
|---|---|---|---|
| A1 | Revenue by geographic area, customer HEADQUARTERS basis: China incl. Hong Kong, United States, each other line shown; total | Segment Information note (geographic revenue table) | Q2 FY27: China incl. HK $7,880M of $96,221M (8.2%); a year earlier $3,985M; non-US HQ 38% [KB-435] |
| A2 | Any BILLING-location table or Singapore line | Same note and MD&A | Last shown Q2 FY26 (Singapore $10,156M, 22% of that quarter); dropped from the Q3 FY26 10-Q onward [KB-435]. Expected ABSENT; presence is recorded as a change |
| A3 | Direct customers at or above 10% of revenue: count and each share; any indirect-customer concentration statement | Concentration of revenue (segment note or MD&A) | Record as first read; no VULCAN baseline yet |
| A4 | China export-licence revenue (H20, H200), any China-related inventory or purchase-obligation charge | MD&A (revenue by end market; gross margin discussion) and inventory note | No 2026 charge on record; the 2025 H20 charge is the precedent type |
| A5 | Government matters: any SEC inquiry, DOJ subpoena (Megaspeed, Super Micro), 'investigations and inquiries' wording, any accrual or estimate of reasonably possible loss | Commitments and Contingencies note (Litigation) and Part II Item 1 Legal Proceedings | 11/23 8-K says only 'ongoing government investigations and inquiries' [KB-474]; DOJ witness subpoenas reported 12/2 (ABC, unnamed sources) [KB-513] |
| A6 | Export-control and diversion risk-factor changes (new or changed paragraphs) | Part II Item 1A | Record what is new versus the Q2 FY27 10-Q |
| A7 | Subsequent events (to the filing date): any licence revocation, settlement, customer termination | Subsequent events note | None on record |

The rest of this filing's registered reads (VULCAN-17 guarantee line re-read, DOCKET L322 T-tests, DSO, purchase commitments) stay in the CATALYSTS 12/04 row and are not part of this piece.

**Expected (unscored, VULCAN 12/02):** A1 China incl. HK between 5% and 12% of revenue, about 0.70 (the period ends 10/25, before the 11/19 remote-access rule); A2 absent, about 0.90; A5 names the DOJ subpoenas or Megaspeed specifically about 0.30, generic 'investigations and inquiries' wording only about 0.60, nothing about 0.10; A4 a new China-related charge about 0.15.

## (b) What a supplier-led break looks like in my existing readings

**Reference days (vendor daily closes via yfinance, pulled 12/02 ~17:51 ET; close-to-close %):**

| Day | NVDA | SMH | MU | Payer mean (MSFT, GOOGL, AMZN, META, AAPL) | SMH minus payer mean | SPY | RSP | RSP minus SPY | HYG |
|---|---|---|---|---|---|---|---|---|---|
| 11/20 | −14.01 | −10.60 | −13.89 | −3.48 | −7.12 pp | −3.64 | −1.98 | +1.66 pp | −0.26 |
| 11/24 | −5.86 | −7.26 | −11.01 | −0.28 | −6.98 pp | −0.49 | +0.54 | +1.03 pp | −0.12 |
| 11/25 | −3.91 | −1.01 | −4.53 | −0.53 | −0.48 pp | −0.29 | +0.83 | +1.12 pp | +0.12 |
| 12/02 (today, for comparison) | −3.16 | −2.51 | −1.65 | −0.58 | −1.93 pp | −0.03 | +0.47 | +0.50 pp | +0.12 |

Payer means are my arithmetic. 11/25 at the close is far milder than its 09:32 ET open (NVDA −8.37%, SMH −6.26% intraday [KB-479]); the close is the reference. 11/23 (+31.48% NVDA on the reinstatement 8-K) sits between 11/20 and 11/24.

**The signature, read off those days:**

1. **The supplier tier falls far more than the payers.** On the two full-strength days the gap was about −7 pp.
2. **Equal weight beats cap weight** (RSP minus SPY positive every day). Concentration FALLS and the breadth leg moves AWAY from S1 red. **So S1 red is structurally unable to fire on this kind of break:** both of its legs improve as it happens.
3. **The capex branch is silent:** payers are not cutting; their stocks fall modestly.
4. **Credit is quiet:** HYG within ±0.3% each day.
5. Where it does show in my instruments: the Mag-7 weight drop concentrated in NVDA (slot-to-slot, `mag7.py`); the layer leg's supplier-tier contribution to the SPY move; the S2 memory equity drawdown (a thermometer, no band); and nothing in S4 unless a control is ENACTED.

**When it stops being contained (a reading, not a trigger):** a supplier-led break becomes my systemic problem only when it reaches (i) the payers' capex (S1's existing capex-cut branch), or (ii) neocloud and developer financing (S5's existing letters: a +150bp flex, a PULLED deal, or failed collateral), or (iii) credit broadly (LIQUID's spread tells). Until one of those moves, a supplier-led break is an index-weight event that the S1 bands correctly ignore and the cross-domain brief should name. That is the reason no new trigger is proposed: the three escalation paths already have owners and letters.

**What would change this reading:** a supplier-led day on which RSP LOSES to SPY (the break dragging the broad market, not just the leaders), or HYG at or below −0.5% on the same day. Either would mean the 11/20 pattern no longer describes how the break transmits.

## Clarification 2026-12-02 22:55:54Z (17:55 ET), still BEFORE the 10-Q (not on EDGAR at that time), on PROME's wording note

The text above stands as committed (027cc67f4d); this note narrows how it is read and is binding at the Friday grade.

- **Signature item 1 (supplier tier falls far more than payers) held on TWO of the three reference days, not three:** 11/20 (−7.12 pp) and 11/24 (−6.98 pp). At the 11/25 CLOSE the gap was only −0.48 pp; 11/25 met item 1 at the OPEN only (SMH −6.26% vs payers −2.3% to −5.5% at 09:32 ET [KB-479]) and recovered through the day. My memo to PROME of this evening said "11/20, 11/24 and 11/25" for item 1; that was wrong.
- **Signature item 2 (equal weight beats cap weight) held on all three closes** (+1.66, +1.03, +1.12 pp); item 4 (HYG within ±0.3%) also held on all three.
- **So the reference pattern is: items 1 to 4 together on 11/20 and 11/24; 11/25 is a faded case (items 2 to 4 at the close, item 1 only intraday).** Friday's sizing is graded against that, not against a three-day item 1.

## Addendum 2026-12-03 21:00:23Z (2026-12-03 16:00:23 ET), still BEFORE the 10-Q and before any Form 12b-25: how a LATE filing is read (gap named by PROME 12/03)

The text above stands; this adds a reading the pre-statement lacked (it gave the deadlines, 12/04 or 12/09 with a 12b-25, but said nothing on how lateness is read). **A reading, not a trigger: it moves no score, band or letter.**

**Facts at the record, VERIFIED (EDGAR submissions, pulled at the time of this addendum):** no 10-Q and no NT 10-Q for the quarter ended 2026-10-25 on EDGAR; Nvidia's newest filings are the 8-Ks of 11/12, 11/17, 11/23 and Forms 3, 4 and 144. **No NT filing of any kind from 2020-09-18 to date** (the recent-filings window; older not checked). **Nvidia's past six 10-Qs were filed 24 to 31 days after quarter end, on or about earnings day** (e.g. 8/26/2026 for 7/26; 11/19/2025 for 10/26/2025). This quarter's earnings 8-K was 11/17, and its CFO commentary said "We plan to file our 10-Q in the coming weeks." So **the filing is already about 39 days out, the latest in the six-quarter record, before any 12b-25** (INFERRED as a departure from pattern; the cause is not stated).

| Outcome by 12/09 | How I read it | Odds (unscored) |
|---|---|---|
| 10-Q filed by 12/04, clean | The lateness was process (new CEO transition, committee review). Graded at the 10-Q as planned | about 0.65 |
| 10-Q filed by 12/04 with new legal, control or subsequent-event language beyond A5's generic expectation | Read under A5 (worse case): the delay was for disclosure, not process | about 0.15 |
| **Form 12b-25 filed** | **Information in itself, read under S1's blind spot (a supplier-led break) and A5, not S4.** The reason in Part III matters: naming the independent committee's investigation, the audit, the auditor or internal control = **governance-led delay, the adverse reading**; an administrative reason only = mild. **Part IV(3) answered YES (a significant change in results from the prior-year period will be reported) = the most adverse form, because it would mean the 11/17 numbers may move.** | about 0.20 |
| No 10-Q by 12/09 after a 12b-25 | A missed extended deadline: Nasdaq notice territory; the strongest supplier-led signal this file can see. Not a trigger; I report it to PROME and TERRY the same session | about 0.03 (inside the 0.20) |

**What I would check on a 12b-25, in order:** Part III's stated reason (verbatim); Part IV(3); any auditor letter attached (Rule 12b-25(c)); same-day NVDA price vs SMH and SPY (supplier-led signature items 1 and 2 above); HYG.
**What would change this reading:** a stated administrative cause with Part IV(3) NO and the 10-Q inside five days reads as process, not governance, whatever the market does that day.

## Addendum 2026-12-04T15:30:21Z (10:30 ET), BEFORE the 12/04 close and before any 10-Q or NT 10-Q: how today's grade reads items 3 and 4 (RED ML-RED-349)

The text above stands as committed; this narrows how the close is graded, and the narrowing is binding on that grade (KB-529).
- **Item 3 (payer capex silent)** cannot fail on a non-earnings day, so it is reported but carries no weight in a one-day grade.
- **Item 4 and the "what would change this reading" HYG line:** on a rates-rally day a raw HYG price hides spread widening. The test is now **duration-adjusted HYG = HYG return minus (SHY + 0.21 × (IEF − SHY))** (HYG duration about 3, an ASSUMPTION). The line is crossed at **−0.5% or below** (about 17bp of HY widening), **or at LIQUID's HY OAS +15bp or more on the day**. The raw "HYG at or below −0.5%" line is withdrawn for rally days. RSP losing to SPY stays as written.
- **Label:** today's fall sorts by OpenAI exposure in both the payer tier and the chip tier (KB-529). A break of that shape is tenant-weighted, not purely supplier-led. It sits closer to the S1 capex branch and the S5 financing letters than the reference days did, and the grade will say so.

## Graded 2026-12-09 17:11:50 EST (after the 10-Q; text above unchanged)

**Filing:** 10-Q acc 0001045810-26-000101, accepted 16:41:29 ET 12/09, read whole at sec.gov through scripts/sec_contact.py [KB-561..565].

| Item | Read at the 10-Q | Against the 12/02 expectation (unscored) |
|---|---|---|
| A1 | China incl. HK $11,050M of $115,844M = 9.54% (my arithmetic); US $72,899M, Taiwan $30,295M, Other $1,600M; non-US 37% | inside 5-12% (0.70): occurred |
| A2 | no billing-location table; Other (incl. Singapore) under 1% | absent (0.90): occurred |
| A3 | three direct customers 14%, 11%, 11%; indirect 'one AI research and deployment company' unquantified | first read, no baseline |
| A4 | no new China charge (the $0.4B H200 charge is the first-half one); Hopper China revenue $2.4B in the quarter (2.07%) | new charge (0.15): did not occur |
| A5 | grand jury subpoena (N.D. Cal., Dec 2025) on Megaspeed; SEC, DOJ, Commerce and states investigating incl. Nvidia's controls, board decisions and public disclosures; export fines 'reasonably possible and could be material', not estimable | specific naming (0.30): occurred |
| A6 | new risk factors: CEO resignation and reinstatement; material weaknesses; neoclouds 'have experienced ... delays or changes in planned capital raising' | recorded |
| A7 | $11B new investments 10/26-12/07; derivative suits to 12/08; no licence revocation, settlement or customer termination | none expected: none |

**Late-filing addendum:** the outcome was the 12b-25 branch with the 10-Q filed inside the extension (12/09), with new legal, control and contingency language: the governance-led reading stands; Part IV(3)'s fear (the 11/17 numbers moving) did NOT happen: receivables $81,033M and revenue $115,844M match the 8-K, and Nvidia states no misstatement.

**Market test:** the filing came after the 12/09 close (NVDA +2.28%, SMH +3.04%, RSP beat SPY by 0.17 pp, HYG +0.17%: no break signature). The 12/10 session is the first close that contains it; grade it on items 1 to 4 and the duration-adjusted HYG line above.
