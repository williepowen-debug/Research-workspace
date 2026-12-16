# Plaza Continental (D:L517): the 12/07 hearing result, read 12/10
**Date:** 2026-12-10 22:55 ET (`date`) | **Mode:** Thesis | **Confidence:** High on what the docket titles say; nothing here is read from a document body
**Run on:** PROME request 2026-12-10 16:42 ET (DOCKET physical line 517, case 8:26-bk-10986-MH, C.D. Cal.); woken by PROME prome-59. WAL grades against its §10 read-sheet; DEWEY matches.
**Corrected 2026-12-16 (DEWEY):** the first version said the 12/07 minute entry gave no new status-conference date. It does: 1/19/2027 at 3:00 pm PT. The date was in the feed file saved that night; DEWEY read a copy its tool had cut to 140 characters. The text below is corrected; the NO-VERDICT is unchanged.

## Key Finding
**NO-VERDICT on the Nano Banc lien. Next date: Mon 12/14/2026.** The final cash-collateral hearing (Doc 103) was held on 12/07. The docket entry reads "Motion Granted Through 12/14/26. Order by Attorney." The debtor may keep using cash collateral only to 12/14, so another order or hearing must come by then. That order has not been entered yet; the debtor's lawyer is to lodge it. The status conference was continued again, **to Tue 1/19/2027 at 3:00 pm PT** (12/07 minute entry). A third minute entry dated 12/08 says "Hearing Held (Motion)" and does not say which motion. **None of the titles says anything about who holds Nano's lien, its balance or its priority.**

## Evidence
Source: CourtListener's public docket feed for docket id 73112993, one fetch at 22:55 ET 12/10 with `scripts/recap_pull.py feed 73112993` [PRIMARY: court docket text, as mirrored]. Saved `research/2026-12-10_L517/feed.xml` (sha256 starts `196d7d2e003e7ed8`). The feed holds 30 entries back to 10/20.

| Entry | Filed | Text (free feed, verbatim) | Reads as |
|---|---|---|---|
| #139 | 12/07 (entered 12/08) | "Hearing Held (RE: related document(s)103 Final Hearing on the Use of Cash Collateral Sought in Motion to Approve Turnover of Property from the Receiver to the Debtor, Amendment to Scheduling Order, Payment of the Adequate Protection Payments Contemplated by 11 U.S.C. § 362(d)(3), and Use of Cash Collateral filed by Debtor Plaza Continental Group LLC) Motion Granted Through 12/14/26. Order by Attorney. (JL) (Entered: 12/08/2026)" | **New.** Cash-collateral use granted to 12/14 only; the order is to be lodged by counsel and is not yet on the docket |
| Minute entry 488272847 | 12/07 | "Hearing Rescheduled/Continued (Other) (BK Case - BNC Option) (RE: related document(s) 1 VOLUNTARY PETITION (CHAPTER 11) filed by Plaza Continental Group LLC) Status Hearing to be held on 01/19/2027 at 03:00 PM Ronald Reagan Federal Bldg411 W Fourth StCrtrm 6CSanta Ana, CA 92701 for 1, (JL)" | **New.** The status conference, continued to Tue 1/19/2027 3:00 pm PT. This settles the 12/08 inference: the "(Other)" continuance was the status conference |
| Minute entry 488225689 | 12/07 | "Hearing Rescheduled/Continued (Other) (BK Case - BNC Option)" | Seen 12/08; probably the same continuance recorded twice (INFERRED) |
| Minute entry 488384336 | 12/08 | "Hearing Held (Motion)" | **New.** Which motion is not stated; it may be the same 12/07 hearing recorded on entry (INFERRED) |

**Against WAL's read-sheet** (`AGENTS/WAL/research/2026-09-27_nano-banc-receivership-stupin-recovery.md` §10; DEWEY matches, WAL grades):

| Rule | Shown? | Note |
|---|---|---|
| H1 FDIC-R appears on Nano's claim | no | FDIC-R withdrew on 11/23 (#133) |
| H2 Sunwest as holder or successor | title only, as on 12/05 | nothing new; capacity and date still unread |
| H3 3001(e) transfer to Western Alliance | no | Western Alliance appears as the objecting creditor on the cash-collateral motion (#132), not as transferee |
| H4 third-party transfer | no | |
| H5, H6 | H6-like | a hearing held with the motion granted for one more week; no appearance by name shows on Nano's side |
| H7 current Nano balance | no | |
| H8 stay relief, sale or foreclosure on Ontario | no | the 12/07 order is cash collateral only |
| H9 avoidance aimed at the Cantor V liens | no | |
| H10 FDIC-R stay request | no | |
| H11 priority statement | no | |

**What the filed documents prove about the Nano lien on this loan:** nothing beyond the 11/23 title, which shows Sunwest Bank appearing in place of the FDIC as receiver on the notice list. **What they do not prove:** whether Nano retained or sold the loan before failure, who owned it at 9/25, its balance, or its rank. A generic appearance or a non-appearance does not settle any of these. The order lodged after 12/07 may set adequate-protection payments by lienholder, and that would be the first document able to name a payee. That is a possibility, not a finding.

## Counter-Evidence
- The order, once entered, could carry terms the title does not (payees, amounts). Its absence on 12/10 says nothing about its content.
- "Hearing Held (Motion)" on 12/08 may be a different motion. The feed does not say.

## Source Quality Assessment
Docket titles are primary but thin. The minute text, the lodged order and the PDFs are not in the free feed. PACER (up to $3 a document) is Will's money; not used. CourtListener's docket web page refused the plain client name on 11/26; the one logged browser-style try stays PROME's to run (WQ-847 row, unchanged); not attempted.

## References
- https://www.courtlistener.com/docket/73112993/feed/ (fetched 2026-12-10 22:55 ET)
- Prior: `output/2026-12-08_plaza-continental-12-07-hearing-recheck.md`; `output/2026-12-05_catch-up-arbor-plaza-county-doors.md` §1

## Process Report
**Searches run:** one feed fetch. **Data gaps:** order text, and who appeared or what was argued on 12/07. **Next read:** after Mon 12/14 (the date the cash-collateral grant runs out), for the lodged order on #139 and any further order. Read by Wed 12/16 to allow the one-to-three-day feed lag. **Confidence:** High on titles, Low on courtroom content.
