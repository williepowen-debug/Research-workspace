# Principal's first 8-K, the new commercial paper program, and the life-insurer down day (Fri 2026-12-11, evening)

**Session:** SHADE, PROME prome-5ea in-session spawn, Fri 2026-12-11 from 19:41 ET (`date`). Claude Code, Opus 5.5. Trigger: WALTER SIG-W-20261211-014 (PRIORITY, ACTION SHADE and CYPHER). Tier 1 follow-up to my 12/10 and 12/11 Principal sessions. No trade, no sizing, no spend, no threshold, score, grade or registered-prediction move. SEC reads with the declared contact through `scripts/sec_contact.py` (value never written). Prices: FORGE `fetch.py` 19:43 to 19:46 ET 12/11 (vendor daily bars, complete, no missing sessions). Web: WebSearch summaries only; no new site contacted directly, no new stop.

## 1. The whole story, plainly

Principal has now said, under its own signature, that it found "suspicious activity" on 12/2, believes it "successfully contained" it, has "certain systems already being restored", and does not expect a material financial impact. That is the company's belief, filed as an ordinary event (Item 8.01), not as a material cyber incident (Item 1.05); it gives no restore date and does not say whether customer data was taken. Twenty-five minutes later it filed a second 8-K: the bank credit line it refinanced in September was amended on 12/9 so that the holding companies can borrow under half of it, and that half now backs a **new** $450M commercial paper program at the intermediate holding company, documented 12/11, nothing issued. Principal Life already runs a commercial paper program (it had $149.6M out at 9/30), so this is a second, holding-company program, not a first. It looks like capital-structure work that also happens to give the holding company short-term cash access without asking the insurer for a dividend; the filings do not let me say whether it was planned before 12/2. **My insurer read is unchanged: capital, liquidity and ratings are not under pressure.** The life-insurer slide is mostly not Principal: the sector has been falling since 12/1, much harder than the market, with Brighthouse, cut to junk at the holding company by Moody's (reported 12/9 to 12/10), down another 15.9% on 12/11. F&G's "bonds down, stock up" is mostly a timing artefact: its exchange-listed note fell with the stock on 12/10 and was flat on 12/11 while the stock bounced.

## 2. The incident 8-K (Q1)

**Primary:** Principal Financial Group 8-K, Item 8.01, accession 0001104659-26-136587, Date of Report 12/2/2026, accepted 2026-12-11 16:56:38 ET (EDGAR index, read 00:44Z 12/12), signed by Humphrey Lee, VP Investor Relations & FP&A. Read whole at sec.gov.

| Sentence (verbatim) | What it establishes | What it does not |
|---|---|---|
| "identified suspicious activity in the Company's technology environment" on 12/2 | Detection date 12/2, in the company's words | Intrusion vector, actor, start date of the intrusion (detection ≠ entry) |
| "proactively taking certain systems offline in order to protect customer information" | The outage was a defensive shutdown by Principal's own decision | That customer information was or was not reached |
| "believes that its rapid response efforts successfully contained the suspicious activity" | A belief, at 12/11 | A forensic conclusion; containment is not eradication or restoration |
| "certain systems already being restored" | Partial restoration under way | Which systems; whether participant transactions (the 401(k) blackout trigger) are back; any date |
| "does not believe the incident has had, or is reasonably likely to have, a material impact on the Company's financial condition or results of operations" | Management's materiality judgement, "based on information currently available"; consistent with filing under 8.01, not 1.05 | Cost estimate; make-whole, litigation (Culp, S.D. Iowa), notification or attrition costs; a 1.05 filing can still follow if the judgement changes |
| "will provide notifications to affected parties and applicable regulators as appropriate and in accordance with applicable law" | The data question is open in the company's own words | That notifications will be needed |

**Insurer read (capital, liquidity, ratings): unchanged from 11:31 ET.** Basis: the filing confirms the incident is operational, with the company's own non-materiality judgement; nothing in it touches Principal Life's statutory capital (C&S $4,802.3M, my 12/10 record, PRIMARY), the holding company's $1.5B excess and available capital (Q3 2026 release, 8-K 10/26, Ex. 99, read 12/11), or ratings (all four agencies stable as of the Q3 10-Q table: PFG senior A-/Baa1/A-/a; Principal Life IFS AA-/A1/A+/A+; CP AMB-1+/P-1/A-1+). It is still not a private-equity insurer or wrapper event. **What would change the insurer read:** an Item 1.05 filing; a confirmed data theft at scale; a rating outlook change; a capital contribution from the holding company into Principal Life or a statutory dividend cut.

**Sequencing fact (INFERRED meaning):** both 8-Ks carry the same filing-agent job number (tm2631756): the credit-facility 8-K is document d1 and the incident 8-K d2. The two were prepared in the same job; d1 numbering suggests the facility filing was opened first. This says nothing reliable about when the facility decision was taken.

## 3. The facility amendment and the commercial paper program (Q2)

**Primary:** 8-K Item 8.01, accession 0001104659-26-136606, Date of Report 12/9/2026, accepted 2026-12-11 17:21:02 ET; 8-K Items 1.01/2.03, accession 0001104659-26-106416 (9/10/2026); 10-K FY2025 (0001104659-26-017031) and 10-Q Q3 2026 (0001104659-26-120103) short-term debt tables and liquidity text; 8-K 6/1/2026 (0001104659-26-068908). All read at sec.gov 12/11 evening.

| Date | Facility / program | Source |
|---|---|---|
| 10/18/2022 | $800M five-year revolver, Principal Life sole borrower, maturity Oct 2027, sixteen banks; "provides 100% back-stop support for our commercial paper program"; CP outstanding **$0** at 12/31/2024 and 12/31/2025 | 10-K FY2025 Note 13 and liquidity section |
| 6/1/2026 | PFG issues $400M 5.300% senior notes due 2037 (guaranteed by PFSI) | 8-K 6/1 |
| 9/9/2026 | Amended and Restated Five-Year Credit Facility: **$900M**, to 9/9/2031 (+ two 1-year extensions), accordion to $1.3B; Principal Life borrower, PFG and PFSI guarantors; covenants: Principal Life statutory surplus ≥ $2,885,208,297; PFG debt/capital ≤ 35%; no borrowings | 8-K 9/10 |
| 9/30/2026 | Facility $900M, thirteen banks, $0 drawn; **Principal Life commercial paper $149.6M outstanding**; $350.0M 3.1% notes due Nov 2026 still outstanding | 10-Q Q3 Note 12 and liquidity section |
| Nov 2026 | $350M 3.1% notes mature ("next maturity occurring in November 2026"); repayment itself not read (INFERRED repaid, pre-funded by the June issue) | 10-Q Q3 |
| 12/9/2026 | **First Amendment:** PFG and PFSI added as borrowers; $900M split into **Tranche A $450M (Principal Life only)** and **Tranche B $450M (any of the three)**; "Tranche B Commitments are intended to provide back-stop support for the newly established CP Program" of PFSI; Tranche A priced on Principal Life's financial strength ratings, Tranche B on PFG's senior unsecured ratings | 8-K 12/11 |
| 12/11/2026 | PFSI enters definitive documentation for a **$450M** 4(a)(2) CP program, maturities ≤ 397 days, "general corporate purposes"; **"PFSI has not issued any Notes"** | 8-K 12/11 |

**Judgement: housekeeping in form, with a liquidity-optionality effect; not distress.**
- Not a first CP program: Principal Life's program exists and was in use at 9/30 ($149.6M). The new program is a **second issuer, at the holding-company level**, priced off the holding company's weaker senior ratings (A-/Baa1), so it will cost more than Principal Life's A-1+/P-1 paper (INFERRED from the pricing grid language; the PFSI CP rating is not yet public to me).
- What it buys: direct short-term borrowing at the holding company without upstreaming a dividend from Principal Life, which Iowa law limits (Q3 10-Q risk factor 10). Uses the holding company already has: dividends, buybacks (a $1.5B authorisation from Feb 2025, open), debt service; plausibly, outage costs (make-whole, litigation) funded above the insurer. That last use is **INFERRED and not stated**; the filing says "general corporate purposes".
- Size: $450M is 30% of the $1.5B excess and available capital (9/30), 10% of the $4,358.5M long-term debt principal (9/30), about 2.4% of the 12/11 equity value ($19.07B at $89.64 × 212.77M shares at 9/30). The Principal Life CP backstop falls from up to $900M to a dedicated $450M plus a shared $450M.
- Timing: the 9/9 refinancing did not include it, so the decision fell between 9/9 and 12/9; the amendment was signed seven days after detection. A syndicated amendment usually takes weeks of bank consents (INFERRED, general practice), which leans toward a pre-12/2 start, but nothing on the record dates the request.

**Not established:** when the PFSI program was first planned; whether PFSI CP has been rated (and when the rating was requested); whether any PFSI CP is issued by 12/31; whether the November $350M was repaid from cash or CP; Principal Life's CP balance after 9/30. **Resolvers:** a PFSI CP rating release (date of request); 10-K FY2026 (~mid-Feb 2027) short-term debt table at 12/31 by issuer; Q4 statutory statement of Principal Life (~2027-03-01) for dividends to the parent.

My unscored split: about 55% ordinary capital-structure work planned before 12/2, 45% accelerated or motivated by the outage. Either way it is not a sign of a funding squeeze: nothing is drawn, the facility is unchanged in size, and the holding company has $1.5B of excess capital by its own 9/30 count.

## 4. The life-insurer down day (Q3)

**FORGE closes (vendor bars, complete), 12/11 and windows:**

| Window | PFG | Life basket (PRU MET LNC VOYA EQH CRBG, equal weight) | PFG minus basket | BHF | FG | AFL | GL | KIE | SPY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12/10 → 12/11 | -8.63% | -3.32% | **-5.31 pts** | -15.92% | +5.69% | -2.29% | -0.32% | -2.17% | +0.25% |
| 12/09 → 12/10 | -8.71% | -7.58% | -1.13 pts | -11.85% | -8.52% | -3.82% | -4.31% | -3.12% | -2.93% |
| 12/02 → 12/10 | -10.02% | -11.34% | +1.33 pts | -27.00% | -19.21% | -4.15% | -3.27% | -4.98% | -4.79% |
| 12/01 → 12/11 | -17.80% | -14.53% | -3.27 pts | -39.95% | -15.69% | -6.08% | -2.74% | -6.64% | -4.57% |

Individual 12/11: LNC -4.84%, VOYA -3.46%, MET -3.10%, PRU -2.88%, JXN -2.86%, CRBG -2.84%, EQH -2.82%, UNM -2.99%, APO -1.24%, KKR +2.41%, FNF -1.88%. Ten-year Treasury yield 4.93% → 4.88% (^TNX). HYG +0.22%, LQD +0.04%: no broad credit sell-off on 12/11.

**Read: mostly a separate sector cause; Principal's own extra is the ~5.3 points on 12/11.**
- The sector move predates and dwarfs Principal: life basket -14.5% from 12/1 against the S&P -4.6%; PFG was *ahead* of the basket through the 12/10 close (+1.33 pts since 12/2). Principal cannot explain a 14% sector drawdown in which it outperformed for seven sessions.
- 12/10 was a market-wide sell-off (SPY -2.93%) in which all large US life insurers fell 5% to 8% (GazeWire and GuruFocus, secondary, read as search summaries; they cite the November CPI print and rate-hike worry; cause not verified at a primary).
- 12/11 with the market flat: the hardest hit are spread, annuity and private-credit-heavy names (BHF -15.9%, LNC -4.8%, VOYA -3.5%) and the least hit protection-heavy names (GL -0.3%, AFL -2.3%). That pattern fits a credit/capital repricing of annuity writers better than a 401(k)-recordkeeping spillover, though LNC and VOYA are also recordkeepers, so the two explanations overlap on those names and I cannot separate them.
- **Brighthouse is the one dated company-specific event on the record:** Moody's cut Brighthouse Financial's senior unsecured debt to **Ba1 from Baa3** (below investment grade) and a Brighthouse Life Insurance long-term rating to **Baa1 from A3** (cbonds wording), review for downgrade maintained, citing capital erosion (total adjusted capital $4.8B at 9/30 vs $5.3B at YE2025), a $757M June 2027 debt maturity and an April 2027 revolver expiry (cbonds listing dated 12/9; GuruFocus and Seeking Alpha reporting 12/10; **all secondary, read as search summaries, Moody's own release not read**). BHF's preferred BHFAP fell 11.64 → 9.99 (-14.2%) and the BHFAL note 15.03 → 14.09 (-6.3%) on 12/11 (FORGE), i.e. the whole Brighthouse capital stack, not just the equity.
- A Tickeron piece (machine-written, low grade) speaks of life insurers "with heavy private-credit exposure being sold together" and "commentary from large alternative managers about stress among private-equity-backed insurers"; no named speaker or source; **not evidence**, logged only.
- Voya: an activist (TOMS Capital, ~4.6% economic interest) filed a DFAN14A on 12/11 after Voya's 12/10 by-law change (8-K Items 3.03/5.03, read); a governance story, no capital content.

**Not established:** the 12/11 cause at a primary source. No life insurer other than Voya filed an 8-K 12/7 to 12/11 (EDGAR submissions read for BHF, Brighthouse Life, FG, FNF, LNC, MET, PRU, CRBG, VOYA, EQH, APO; FNF's 12/11 8-K is its Principal 5.04 blackout notice).

## 5. F&G: bonds down, stock up (Q4)

| Item | Read | Grade |
|---|---|---|
| WALTER's chart (6¼% notes due 10/4/2034): yield 7.71% (11/12) → 8.22%, price 88.806 at 16:06 12/11 | My own arithmetic: 88.806 for a 6.25% note maturing 10/4/2034, settled 12/14, gives a yield of ≈ 8.22%, so the chart's price and yield agree with each other | One chart image, vendor unknown; internally consistent only |
| F&G 7.95% senior notes due 2053, exchange-listed (FGN), FORGE closes | 12/09 20.06 → 12/10 19.39 (**-3.34%**) → 12/11 19.41 (**+0.10%**); 12/02 20.40 → 12/11 -4.85% | Vendor bars, independent market data |
| FG common | 12/09 20.18 → 12/10 18.46 (-8.52%) → 12/11 19.51 (+5.69%) | Vendor bars |
| Rating context | Moody's affirmed F&G with a **negative** outlook after FNF cut its stake, reviewing the one-notch FNF support (Q3 call, early Nov); AM Best A, S&P A-, Fitch A- all stable (F&G investor presentation) | Secondary summaries of a primary deck; not re-read |
| F&G filings | No FG 8-K since 12/1 (EDGAR submissions, read 12/11 evening) | Primary, absence at the issuer's EDGAR list |

**Read:** on the bond F&G lists on an exchange, the sell-off came on **12/10, with the stock**, and the note was flat on 12/11 while the stock bounced. Over 12/9 → 12/11 the stock (-3.3%) and the listed note (-3.2%) moved together. The "yield up about 50bp over 12/10 to 12/11" in the chart is consistent with that: most of the move can sit on 12/10. **The divergence is not established**; the most likely reading is a two-day bond move set against a one-day stock bounce. Cause of the 12/11 FG bounce: **not found on the record** (no filing, no rating action found; a +5.7% bounce after -8.5% and -19% in seven sessions needs no news). F&G trades at about 0.38× its own book value ex-AOCI ($51.37 per share at 9/30, Q3 release per search summary). **How far the chart carries:** one image, unknown vendor, no volume; the 6¼% 2034's intraday prints on 12/11 (the "high 8.25% at 12:30") cannot be checked without TRACE, which I did not reach. Treat it as a single unverified quote, now partly contradicted on timing by the listed note.

## 6. Forward view (Q5), UNSCORED unless stated

| Call | Odds | Basis / what would change it |
|---|---:|---|
| PFG beats the life basket from the 12/11 close to the 12/14 close | 60% | The after-close 8-K answers the worst fear (material, uncontained) with the company's own "contained, not material, restoring"; the 12/11 discount (-5.3 pts) priced the unknown. Against: no restore date, data open, sector momentum. Wrong if a data-theft or ransom claim appears over the weekend. |
| Participant transactions restored by 12/31 | **65%** (was 60%) | "certain systems already being restored" in the 8-K. Down if no restore by 12/18, or a second wave of 5.04 blackout 8-Ks. |
| Principal 8-K by 12/31 | Resolved YES 12/11 (my 45% view, unscored) | — |
| Item 1.05 filing or 8-K saying material, by 3/31/2027 | 10% | Would need cost or data facts not yet visible. |
| Personal data confirmed taken, by 1/31/2027 | 35% (unchanged) | "notifications ... as appropriate" keeps it open; state breach-notice filings (e.g. Maine, Iowa AG) would settle it. |
| Any rating outlook change on PFG or Principal Life by 3/31/2027 | **5%** (was 7%) | The company's non-materiality judgement and $1.5B excess capital. |
| PFSI CP outstanding at 12/31/2026 (10-K FY2026) | 40% | Unknowable now; a balance would show the holding company used the new line in the quarter of the outage. |
| Life basket lower at 12/24 close than 12/11 close | 45% | Sector moved on macro and Brighthouse; mean reversion after -14.5% in eight sessions is as likely as follow-through. Changes on HY OAS, BDC and alt-manager tape (BROCK, LIQUID), and on Brighthouse rating actions. |
| SHD-04 (AM Best cuts Brighthouse Life below A by 3/31/2027) | Registered 20%, **unchanged**; my unscored current view ~30% | Moody's two-notch move citing capital erosion is new contrary evidence to my "review lifted, A affirmed" expectation; AM Best's own review was about the deal (now dead). I do not move a registered confidence. |

## 7. Tradeability (Q6)

Packet to TERRY: `AGENTS/TERRY/inbox/2026-12-11_from-SHADE_principal-8k-cp-insurer-day.md`. SHADE's read: **no card from SHADE's thesis** (no insurer capital, liquidity or wrapper event). Facts TERRY may weigh for a NOT-FIRED, worth-a-look idea of its own: PFG's 12/11 one-day relative discount (-5.31 pts) against an after-close 8-K that answers the feared case; Brighthouse's capital stack repricing on a holding-company junk rating. Construction, sizing and whether either is a card are TERRY's.

## 8. Inbox and corrections

- WALTER SIG-W-20261211-014: acted (this record). SIG-W-20261211-009: noted (the correction credits my own 12/11 read; nothing in SHADE carried the withdrawn inference). Both logged in `board_log.tsv` and moved to `inbox/WALTER/processed/` with `git mv`.
- COR-20261211-09 receipted NO-OP (`registry/corrections_receipts.tsv`).
- Top-level inbox: 0. WALTER lane: 2 → 0.

## 9. Gaps

Moody's Brighthouse release not read at the source (three secondary relays agree, which shares a frame); the 12/11 sector cause has no primary; TRACE prints for F&G's 6¼% 2034 not reached; PFSI CP rating and planning date not found; November $350M repayment not read; `T-SHADE-01` read on the latest close still not run (carried).
