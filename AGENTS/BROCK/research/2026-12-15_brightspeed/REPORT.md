# Brightspeed (Connect Holding II LLC) Chapter 11: who holds it, Apollo's position, and the 12/15 tape

**BROCK, 2026-12-15 evening session (written 20:28 ET onward, from `date`), spawned by PROME prome-737 on Will's word ("Id like to look into this now", 20:16 ET).** KB-BRK-633 to KB-BRK-638. Evidence files in this folder: `nport_connect_holding_ii.tsv` and `nport_embarq.tsv` (every N-PORT position parsed), `tape1215_out.txt`, `exdiv_out.txt`; scripts `efts.py`, `nport.py`, `tape1215.py`, `exdiv.py`.

**Bottom line.** The filing is real and large ($11,987M funded debt, Docket 5), but the public money in it is in the TOP layer, and the market had priced the failure weeks before 12/15. Three Oaktree and Diameter credit funds (two of them BDCs, one listed: OCSL) and about 64 registered-fund filers hold first-out paper; each position is 2.1% or less of the holder's net assets. The four lower layers ($6,584M) are held by Apollo and a few named hedge funds and a bank (press), not by any BDC I could find. On 12/15 Apollo itself fell less than its peers, and part of the BDC fall was two ex-dividend dates. Brightspeed is a named candidate for the 12/15 fall; the comparisons I ran argue against it; none of them is a test.

## 1. Capital structure at the petition date (Docket 5, first-day declaration, filed 12/15, read at primary)

| Layer | Principal | Instrument | Under the first-out credit bid or equitization | Under an outside sale |
|---|---|---|---|---|
| First-out | $5,403M ($205M revolver + $2,973M delayed-draw term B loans + $2,225M 10.50% senior secured notes due 2031); $56M letters of credit outside the total | Alter Domus agent; notes trustee Wilmington Trust | take the company | paid first |
| Second-out | $2,905M | term B loans, Alter Domus agent | nothing | residual, in order |
| Third-out | $594M | delayed-draw term B loans; sole lender is CPC (Connect Parent Corporation, itself a debtor) | nothing | residual, in order |
| Fourth-out | $1,870M | term B loans (initial plus "sidecar") | nothing | residual, in order |
| Embarq notes | $1,215M | 7.995% unsecured notes due 2036; CHII's guarantee TERMINATED 12/1/2026 by notice | nothing | Embarq silo proceeds only, after the four secured layers and general unsecured claims |
| **Total** | **$11,987M** | | | |

Source: Docket 5 ¶¶47-63 and the RSA term sheet (Classes 7 and 8, pp. 172-173). The four lower layers sum to $6,584M, as CATO computed (RC15-11); I re-added them from ¶¶53, 56, 59, 63.

- **Support agreement (RSA), dated 12/14:** consenting creditors hold about 81.5% of first-out loans and 85.2% of first-out notes (about 83% combined, ¶13). Their signature pages are redacted ("on file with Company Parties"). Consenting Equity Holders: AP IX Connect Holdings, L.P., c/o Apollo Management, L.P., counsel Paul, Weiss.
- **DIP:** $2.5B multi-draw term loan, $600M on the interim order and $1.9B after the final order; backstopped by the steering committee of the First Out Ad Hoc Group (counsel Gibson Dunn), agent WSFS (¶¶102-103).
- **Interim approval:** the WSJ (via Yahoo, 12/15 20:10 ET) reports the judge approved the financing on Tuesday and that junior lenders' counsel objected that they were left out and that the loan is too expensive. The Kroll case page, read about 20:2x ET, lists no order. **UNVERIFIED at the docket.**
- **Liquidity at petition:** $116M unrestricted cash, $126M total liquidity; cash interest paid in the 12 months to 11/30: about $730M (¶¶66, 93).
- **Dates:** final hearing on first-day motions **1/11/2027, 1:00 pm Central** (Kroll case page); sale milestones per WALTER card 028: first indications 3/31/2027, bids 6/30, plan and sale order 7/15 (not re-read by me).

## 2. Who holds it

**Gross principal is not a loss at any named holder.** First-out holders own the layer that takes the company under the plan as proposed.

| Layer | Holder | Source and date | Position | Share of holder |
|---|---|---|---|---|
| First-out (RSA group, about 83%) | names redacted | Docket 5 RSA, 12/14 | not printed | UNKNOWN |
| First-out | Baupost Group, PGIM, Citadel named as "top of the capital structure" | WSJ via Yahoo, 12/15 20:10 ET (people familiar), C3 | not printed | UNKNOWN |
| First-out term loan (SOFR+4.25%, 4/3/2031) | **Oaktree Specialty Lending (OCSL, listed BDC)** | 10-K FY to 9/30/2026, 0001414932-26-000023, filed 11/17 | par $14,649K, cost $13,764K, fair value $11,902K (81.2% of par) | with the bond: FV $13,545K = **0.98%** of net assets $1,376.6M |
| First-out 10.50% notes | OCSL | same | par $1,995K, FV $1,643K (82.4) | (in the line above) |
| First-out term loan | **Oaktree Strategic Credit Fund (non-traded BDC)** | 10-Q at 6/30/2026, 0001872371-26-000013; its 9/30 10-K is not yet on EDGAR | par $38,265K, FV $36,027K (94.2) | with the bond: FV $42,325K = **0.99%** of net assets $4,277.6M |
| First-out 10.50% notes | Oaktree Strategic Credit Fund | same | par $6,282K, FV $6,298K (100.3) | |
| First-out delayed-draw term loan | **Diameter Credit Co (private BDC)** | 10-Q at 9/30/2026, 0001193125-26-460319 | par $36,457K, cost $33,870K, FV $31,866K (87.4) | **2.11%** of net assets $1,509.4M |
| First-out notes and loans | **about 64 registered-fund filers, 127 series-instrument lines** (N-PORT, periods 8/31 and 9/30/2026) | EDGAR full text "Connect Holding II", N-PORT-P filed 10/20-12/15, every primary_doc.xml parsed | notes par $558.6M (FV/par 85.4); loans par $198.8M (83.7); **total par $757.4M, about 14% of the $5,403M first-out** | largest single line 0.39% of a fund's net assets (PGIM High Yield) |
| | of which: Franklin Income Fund | N-PORT 9/30 | par $135.0M at 82.3 | 0.14% |
| | PGIM High Yield Fund | N-PORT 8/31 | notes $97.8M at 89.5; loan $52.9M at 85.2 | 0.39% and 0.20% |
| | American Funds Multi-Sector Income Fund | N-PORT 9/30 | loan $49.7M at 82.5; notes $37.6M at 82.3 | 0.19% and 0.14% |
| | iShares iBoxx $ High Yield Corporate Bond ETF | N-PORT 8/31 | notes $29.7M at 89.5 | 0.16% |
| | State Street SPDR Portfolio High Yield and Bloomberg High Yield ETFs | N-PORT 9/30 | $17.1M and $14.0M at 82.1 | 0.12% and 0.18% |
| Second-out ($2,905M) | Apollo affiliates: funded **$250M** of additional second-out in the 2024 deal | Docket 5 ¶78 (primary) | $250M at funding; current holding not stated | — |
| Second-out | Apollo, Arini Capital Management, Deutsche Bank, Hudson Bay Capital Management | WSJ via Yahoo 12/15 (people familiar), C3 | not printed | UNKNOWN |
| Second-out | a Second Out Ad Hoc Group (counsel Davis Polk) exists | Docket 5 ¶97; members not named | — | UNKNOWN |
| Third-out ($594M) | CPC, a debtor, the sole lender; funded with equity Apollo affiliates put in under the 8/13/2024 Investment Agreement ($500M commitment) | Docket 5 ¶¶55-56, fn 22 (primary) | $594M | intercompany; economically Apollo's equity money. The WSJ's "Apollo holds nearly $600M of third-priority loans" describes the same money |
| Fourth-out ($1,870M) | Apollo affiliates exchanged about **$882.2M** of initial fourth-out into the sidecar fourth-out (12/12/2025 agreement) | Docket 5 ¶58 (primary) | at least $882.2M at exchange; current not stated | — |
| Fourth-out, the rest (about $988M) | UNKNOWN | — | — | — |
| Embarq notes ($1,215M) | 19 registered-fund series | N-PORT, periods 8/31-10/31 | par $98.6M, FV $7.9M (8.0 of par); VanEck Fallen Angel High Yield ETF $60.2M at 4.9 [10/31]; JPMorgan High Yield $8.2M at 16.0 [8/31]; American Funds lines at 11.5 [9/30] | small |
| Equity | Apollo affiliates: 99.2% of common (about 879M shares), all Series B preferred (507,499 shares), 93.1% of Series C preferred (163,940 outstanding) | Docket 5 ¶64 (primary) | no dividends ever paid | — |

**Tranche identification (INFERRED, not printed by the holders):** every loan line I found carries SOFR+4.25% and a 4/3/2031 maturity. Docket 5 ¶48 calls the first-out term loans "delayed draw term B loans"; Diameter labels its line "Delayed Draw Term Loan"; 9fin (secondary) reports the second-out tranche matures October 2031. I read all of these lines as first-out. The 10.50% 2031 notes are the first-out notes (¶50).

**Searched and not found (SEARCH-NOT-FOUND, not proof of none):**
- No 10-Q or 10-K from any other BDC names "Brightspeed" or "Connect Holding" (EDGAR full text, 10/2025 to 12/15/2026). That includes Apollo's BDCs (Apollo Debt Solutions, MidCap Financial) and the large listed BDCs (ARCC, FSK, OBDC, BXSL).
- No registered-fund loan line has an October 2031 maturity, so no public fund showed a second-out line.
- Athene: nothing in the filings read; "certain affiliates of AGM" is not broken down by fund or insurer. **UNKNOWN whether any Apollo credit fund or Athene holds the second-out or fourth-out.**
- CLOs: broadly syndicated term B loans normally sit in CLOs, but no CLO holder is established; trustee reports are not public.
- Insurers' general accounts (Schedule D): not read.

## 3. Apollo's own position (filings only, then press)

- **From the filings:** about 99.2% of common and all or most of both preferred series; $250M of second-out funded in 2024; at least $882.2M of fourth-out moved to the sidecar; the $500M Investment Agreement equity that funds the $594M third-out; and equity contributions that repaid the about $2.03B HoldCo loan in full (¶78). Under the credit bid or equitization, all of it receives nothing (term sheet, Classes 5-8 and equity).
- **No total is printed in the filing.** Press: about $4B of debt and equity (WSJ, people familiar); "Apollo faces $3 billion loss" (Bloomberg headline, 12/15; page not read, Bloomberg is a fleet stop).
- **What it means for APO the listed manager:** most of this is fund money (AP IX is a fund vehicle), so the hit to APO's own earnings is carried interest and any balance-sheet co-invest, both UNKNOWN. My 12/03 read (KB-BRK-561) that the fee-side effect is small stands, still unquantified.

## 4. Did this filing cause part of the 12/15 fall? A candidate, and the comparisons weigh against it

**Timing.**
- The petition date is 12/15 (Docket 5 header; Kroll case page). The docket time of the petition is not public to me; PACER is ask-first.
- Docket 5's PDF was last modified at **2026-12-15 07:57:25 Central = 08:57 ET** (PDF metadata, court-stamp tool). That puts the declaration on the court record before the 09:30 open. **INFERRED**: this is the stamp time, not the docket entry time.
- First-day hearing: 12/15, 1:00 pm Central (financialmarkets.com, secondary).
- Newswire: Bloomberg's story is dated 12/15 (URL; page not read). The newswire minute is **UNKNOWN**; the company's release carries no time stamp.

**Already expected.**
- WSJ in early November: a possible December filing (relayed by Light Reading and TNW).
- 11/6 (Bloomberg via TNW): "one $2.5B loan was quoted at about 17 cents"; tranche not named, size fits the second-out.
- Registered funds marked the **first-out notes at 89.5-90 on 8/31 and about 82 on 9/30** (N-PORT).
- Embarq notes were marked at 11.5 on 9/30 and 4.9 on 10/31 (N-PORT).
- Missed junior coupon due 12/1 (reported, KB-BRK-561).
- CHII terminated its Embarq guarantee on 12/1 (Docket 5 ¶63, primary).

The default was priced weeks before the petition.

**The tape** (vendor closes 12/15, `fetch.py`; 5-minute path `tape1215_out.txt`):

| Name | 12/15 close change | Note |
|---|---|---|
| **APO (sponsor, about $3-4B at stake)** | **-0.53%** ($105.93) | +1.39% at 09:35 and +0.89% at noon, AFTER the 08:57 ET stamp; slid into the close with the market |
| ARES | -1.40% | |
| KKR, BX, OWL | -2.42%, -1.85%, -2.20% (15:55 bars, not closes) | |
| SPY | -1.28% (15:55 bar) | |
| HYG, JNK | -0.04%, -0.01% (15:55 bars) | both hold first-out notes through their indexes; no move |
| ARCC | -5.07% price; **ex-dividend $0.48** (record date 12/15, ARCC 8-K 10/27; T+1 makes ex-date = record date) | about **-2.5%** after the dividend |
| OCSL (a named holder) | -4.74% price; **ex-dividend $0.32** (record 12/15, OCSL 8-K 11/17) | about **-2.0%** after the dividend, in line with peers |
| OBDC, FSK, BXSL, BIZD | -2.77%, -2.09%, -2.11%, -1.93% | |

⚠️ The vendor's dividend table shows neither ARCC's nor OCSL's 12/15 dividend; the issuers' 8-Ks do. PROME's relay "the lending funds fell too" holds, but by less than the raw prices show.

**Read (Will's 12/12 standard).** Brightspeed is a **named candidate cause, not an explanation**. Four comparisons argue against it:
1. The sponsor with the most at stake fell least among the managers.
2. APO traded up for hours after the filing was on the record.
3. The high-yield ETFs that hold the paper did not move.
4. The one listed BDC holder moved with its peers once its dividend is counted.

These are comparisons, not a test: no event window, no beta model, and the newswire minute is unknown. A sector-wide fall with SPY at -1.28% fits market beta better. Nothing here excludes a sentiment channel ("another Apollo deal blows up"); it is not measured.

## 5. What it changes in my gauges

| Surface | Effect | Basis |
|---|---|---|
| VX-BRK-008 (private-credit default gauge) | **none.** Brightspeed is a broadly syndicated, rated borrower: its default belongs in leveraged-loan and high-yield default rates, not in Fitch's private-credit default rate (INFERRED; Fitch's own inclusion rule not read) | WQ-916 A is ruled and NOT encoded tonight: PROME's ruling packet schedules it for my Wed 12/16 wake (D:L1176). The packet stays in my inbox, deferred |
| Default rates vector (🔴 4) | no rescore; its next-level line (>7% at a non-CDLI top-tier name, or CDLI NA >1%) is not touched | matrix |
| GATE-BRK-R2 | untouched. The gate reads redemption proration at non-traded vehicles; Oaktree Strategic Credit Fund, a non-traded holder, has about 1% of net assets in the senior layer | register |
| Wrappers-lead-managers read | no registered test graded. On 12/15 listed BDCs fell about 2.0-2.8% after dividends, against managers at -0.5% to -2.4%: one day, and the opposite of 12/14 | KB-BRK-631, -637 |
| Athene / insurance (🟠 3) | no rescore: no insurer is established as a lower-layer holder | above |
| Apollo $100 line (charter signal to ALL) | not crossed: $105.93 is 5.6% above | fetch.py 12/15 close |
| BRK-35 (KBRA middle-market monitor) | none: Brightspeed is not a middle-market borrower (INFERRED) | — |
| Convergence | **58/70, unchanged** | — |

## 6. Forward view (unscored; no registered row)

- **Expect, by 7/15/2027:**
  - the first-out group's credit bid or equitization wins: about 70%;
  - an outside buyer wins and pays something to the second-out: about 20%;
  - other paths (delay, a settlement that tips value to juniors, conversion of the case): about 10%.
- **Why:** 83% of the senior layer has signed and funds the DIP. Two outreach rounds to the largest carriers (2024, and late 2025 into early 2026) produced nothing actionable (Docket 5 ¶98), and Octus called a sale "a hard sell". The senior notes were already at about 82 on 9/30, which says the market sees the seniors as the owners.
- **Holders:** the BDC marks at 12/31 should fall from 9/30. Illustratively, a 20-point cut on OCSL's $16.6M par is about $3.3M, roughly $0.04 a share, or 0.24% of NAV. That is a rounding error for each named holder, not a private-credit event.
- **Next document that changes this read:** the Rule 2019 statements of the first-out and second-out groups (Gibson Dunn, Davis Polk), which name members and holdings, probably within weeks; then the final DIP hearing on 1/11/2027, where the juniors' objection is heard.
- **What would change my mind:**
  - a 2019 statement or a later 10-Q showing BDCs, Apollo credit vehicles or Athene in the second-out or fourth-out;
  - a CLO-heavy holder list in the lower layers;
  - a second Apollo-sponsored default within weeks (a sponsor pattern rather than one bad deal);
  - the final DIP order denied.

## 7. Trade-assessment handoff (for TERRY via PROME)

In my reading this evidence **supports no investment implication** over the next one to three months. The loss falls on Apollo's fund equity and on lower layers held by a few named hedge funds, a bank and Apollo. Public credit funds hold the senior layer at 2.1% of net assets or less, and the market priced the default weeks ago (senior notes about 82 on 9/30, Embarq notes about 5 on 10/31). The 12/15 tape does not single out Apollo or the named BDC holder. **What would invalidate this reading:** lower-layer holdings found at BDCs, Apollo credit funds or Athene, or a cluster of further sponsor defaults. **Still unknown:** the redacted RSA holders, the fourth-out remainder (about $988M), any CLO exposure, and APO's own balance-sheet stake.

## 8. Stops and limits (root Data Hygiene)

| Site or request | Result | Action |
|---|---|---|
| Kroll `DocketNo_5.pdf` | 200 under the browser-style client name, 4.35 MB | read |
| Kroll `DocketNo_1.pdf` (guessed file name) | S3 "AccessDenied" XML. The same host served Docket 5 under the same name, so I read it as a missing object, not a refusal of this box | not retried |
| bloomberg.com, investing.com, Bloomberg Law | fleet stops or Bloomberg-owned | not fetched; search titles only |
| PACER | ask-first | not used |
| SEC (EFTS, Archives) | contact string from `sec_contact.py` (local setting) | about 140 requests, no refusals |
