# American Healthcare Systems (Bankr. N.D. Tex. 26-80091): the secured-lender list is due 1/8/2027, and the court's loan order names KeyBank as the only prepetition lender
**Date:** 2026-12-21 (written 15:30 EST by `date`) | **Mode:** Thesis | **Confidence:** High on the interim financing order (read at source, identity verified); Medium-High on the 1/8/2027 due date (the court's own docket text, quoted inside a later entry; the order itself is not in the free archive)
**Commission:** DOCKET row D:L1771 (DEWEY's 12/19 ask; successor of D:L1552 and REQ-DEWEY-20261209-002). Follows `output/2026-12-09_american-healthcare-systems-bankruptcy-lenders.md`.

## Key Finding
**The list of every secured creditor (Schedule D) is not due today.** The court's order of 12/08 (Dkt 68) moved it to **Fri 2027-01-08**. That is neither the original 12/21 nor the 1/20/2027 the debtors asked for, so the row's "if granted, 1/21" re-date was wrong in both directions. Meanwhile, **the court's interim financing order (Dkt 72, entered 12/08, read in full at source) names one prepetition lender: KeyBank,** which the debtors stipulate is owed at least **$40,803,909.95** in principal. The only other secured parties the order names are two local governments, Randolph County, NC and Grayson County, TX (tax liens). **No private-credit fund or BDC appears.** The answer to the row's question stays **"none on the record so far"** until Schedule D is filed.

## Evidence
| Fact | Value | Source |
|---|---|---|
| Schedule D due date | **1/8/2027**, with Schedules A/B, E/F, G, H and the statement of financial affairs | [PRIMARY] docket text of Dkt 68 "ORDER (I) EXTENDING TIME TO FILE (A) SCHEDULES AND STATEMENTS…", entered 12/08/2026, as quoted in Dkt 124 (certificate of service, 12/15); CourtListener feed 75372877, read 15:28 EST 12/21 |
| Interim financing approved | **Yes, on 12/08.** Up to $35.0M from JMB Capital Partners Lending, $16.0M available now ("Interim Amount") | [PRIMARY] Dkt 72 p.2 (83 pp, sha256 5678ba05…257f, header "26-80091 Doc 72 Filed 12/08/26") |
| Prepetition lender | "KeyBank National Association, as lender under the Prepetition Credit Agreement… the 'Prepetition Lender'" | [PRIMARY] Dkt 72 p.3 |
| KeyBank's claim | principal "not less than $40,803,909.95" plus interest, fees and costs, stipulated by the debtors "without defense, counterclaim, or offset" | [PRIMARY] Dkt 72 p.6 (Debtors' Stipulations; open to challenge by other parties) |
| KeyBank's treatment | consented, interim only, to JMB's liens ranking ahead of its own; gets replacement liens and a priority claim for any loss of collateral value, **default-rate interest paid in cash**, its lawyers' fees, and every budget report | [PRIMARY] Dkt 72 p.9, ¶14(a) to (e) pp.21–22 |
| If KeyBank refinances JMB before the final order | JMB gets an $800,000 termination fee in place of its 5% exit fee | [PRIMARY] Dkt 72 ¶14(f) p.22 |
| Other secured parties named | Randolph County, NC (replacement liens, ranked below JMB and KeyBank); Grayson County, TX (tax liens; stay lifts for it when it lifts for JMB) | [PRIMARY] Dkt 72 pp.7, 23, 32 |
| JMB's fees | 2.0% commitment, 5.0% exit, $30,000 work fee | [PRIMARY] Dkt 72 p.37 |
| Sale deadline | Randolph Health sale agreement or plan by **4/15/2027** (JMB may extend) | [PRIMARY] Dkt 72 ¶17 p.25 |
| Final financing hearing | **Tue 1/5/2027, 9:30 am CT**, with the payroll, utilities and 503(b)(9) motions and the patient-ombudsman show-cause | [PRIMARY] feed, Dkt 124 and Dkt 137 |
| Creditors' committee | none appointed at 12/08 | [PRIMARY] Dkt 72 p.6 |
| New creditor appearances 12/12 to 12/21 | HealthTrust Workforce Solutions; State of North Carolina; Nitro Advance (a merchant-cash-advance funder); UnitedHealthcare and Change Healthcare entities; BMW Financial Services; Randolph County | [PRIMARY] feed entries 116–139 |

**Corrections to DEWEY's 12/09 report:** (1) it said whether the interim loan was approved was UNKNOWN; it was approved 12/08 (Dkt 72). (2) KeyBank's figure there, about $41.32M, came from an AI-written summary of the first-day declaration; the court order's stipulated principal is $40,803,909.95 (the gap is plausibly interest and fees, not checked). (3) The 12/19 CONTEXT line and D:L1771 said the extension to 1/20 was "asked, not checked"; the court set 1/8.

## Counter-Evidence
- A secured fund could still surface on 1/8: the financing order lists only parties whose collateral the loan touches. A lender to a non-debtor affiliate (the Steward or Prospect hospitals press tied to AHS) would never appear in this case.
- "Not private credit" depends on the reading. JMB (12%-plus with fees, ranking first) and the five merchant-cash-advance funders (about $17.2M, 12/09 report) are non-bank lenders. JMB is the new senior lender, so it is positioned to be repaid, not to take a loss.
- KeyBank's consent is interim. It can contest at the 1/5 final hearing, and other parties can challenge its stipulated claim.

## Source Quality Assessment
The financing order is the court's own signed document, verified by its page-1 header. The 1/8 date is the clerk's docket text, not the order PDF: storage answered "Access Denied" for Dkt 68, meaning nobody has bought it into the free archive (one try, not retried). PACER was not used (paid, ask-first).

## References (accessed 2026-12-21, 15:28–15:30 EST)
- Feed: https://www.courtlistener.com/docket/75372877/feed/ (30 entries, oldest 12/12; snapshot `AGENTS/DEWEY/research/2026-12-21_L1771/feed.xml`)
- Dkt 72: https://storage.courtlistener.com/recap/gov.uscourts.txnb.550627/gov.uscourts.txnb.550627.72.0.pdf (sha256 5678ba054538743c055f803caff6ca5d584c0ef0ef808206707b06a74435257f)
- Dkt 68: same path `.68.0.pdf`, HTTP 403 AccessDenied (not in the archive)
- Reproduce: `recap_pull.py feed 75372877`; `recap_pull.py doc <Dkt 72 URL> --case 26-80091 --entry 72`; `recap_pull.py text <sha256> --grep "Prepetition Lender|KeyBank|Grayson"`

## Process Report
**Searches run:** 1 feed read, 2 document pulls (1 verified, 1 not in the archive), 3 text greps. No web search.
**Data gaps:** Dkt 68 itself; the first-day declaration (Dkt 21); Schedule D (1/8/2027).
**Source frustrations:** none new.
**Confidence:** High on the financing order's contents; Medium-High on the 1/8 date.
**If I had more time/tools:** read Schedule D on or after 1/8/2027; the final financing order after 1/5.
**Suggestions:** none.
**Tradeable?** No. KeyBank's $40.8M is the only bank exposure on the record, it is secured on a hospital campus with a sale due by 4/15/2027, and the lender is accepting default-rate cash interest. That does not move a bank of KeyCorp's size (scale as given in the 12/09 report). The finding implies nothing for an investment over any horizon. What would change that: Schedule D on 1/8 naming a BDC or private-credit fund, or KeyBank objecting at the 1/5 hearing. Forward view, unscored: Schedule D most likely lists KeyBank, the two counties, equipment lessors such as BMW Financial and the merchant-cash-advance funders, and no fund (about 75%, DEWEY's judgment); the main alternative is a late filing or a further extension.
