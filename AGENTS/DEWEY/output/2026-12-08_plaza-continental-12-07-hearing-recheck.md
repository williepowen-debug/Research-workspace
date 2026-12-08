# Plaza Continental (D:L517): the 12/07 hearings, first read on 12/08
**Date:** 2026-12-08 09:21 ET (`date`) | **Mode:** Thesis | **Confidence:** High on what the docket titles say; nothing here is read from a document body
**Run on:** PROME prome-92's message of 12/08 (the row is DEWEY's; WAL grades, CREED is informed). Will gave no other work first.

## Key Finding
**NO-VERDICT, early read.** The only new docket item since 12/05 is one court minute entry, dated 12/07, saying a hearing was **"Rescheduled/Continued (Other)"**. No new date shows in the free feed. No order or minute entry for the **cash-collateral final hearing** has appeared yet, and nothing concerns the Nano lien. The free feed runs one to three days behind, so the 12/05 plan stands: **check again by Thu 12/10 before recording a final NO-VERDICT for 12/07.**

## Evidence
Source: CourtListener's public docket feed for 8:26-bk-10986-MH (C.D. Cal.), docket id 73112993, one fetch at 09:21 ET 12/08 with `scripts/recap_pull.py feed 73112993` [PRIMARY: court docket text, as mirrored]. Saved `research/2026-12-08_L517/feed.xml` (sha256 starts `26859b633f5feb55`). The feed holds 30 entries back to 10/16.

| Entry | Filed | Text (free feed, verbatim) | Reads as |
|---|---|---|---|
| Minute entry 488225689 | 12/07 | "Hearing Rescheduled/Continued (Other) (BK Case - BNC Option)" | **New.** One hearing continued; the new date and the hearing it belongs to are not in the text |
| #138 | 12/04 | "BNC Certificate of Notice - PDF Document. (RE: related document(s)136 Order on Motion for Turnover of Property (BNC-PDF)) ..." | Mailing certificate for #136 (already known 12/05; now confirmed from the title) |
| #136 | 12/02 | "Order Granting in Part Motion to Approve Turnover of Property From the Receiver to the Debtor, Amendment to Scheduling Order, Payment of the Adequate Protection Payments Contemplated by 11 U.S.C. § 362(d)(3) and Interim Use of Cash Collateral - A Final Hearing will be Held on December 7, 2026 at 1:30 PM (BNC-PDF) (Related Doc # 103) Signed on 12/2/2026" | **Upgrade.** On 12/05 this was an inference from a short label; the full title now shows it as the second interim cash-collateral order, setting the final hearing for 12/7 at 1:30 pm |

**Which hearing was continued (inference, labelled):** on 11/19 the court recorded two continuances the same day, one "(Other)" and one "(Motion)". Those match #129 (the status conference, filed under the petition) and #130 (the cash-collateral final hearing on Doc 103). On that pattern, the single 12/07 "(Other)" entry is probably the **status conference**, and a minute entry or order on the **cash-collateral motion** has not yet reached the feed. This is pattern-matching on labels, not a read of the minutes.

**Against WAL's read-sheet** (`AGENTS/WAL/research/2026-09-27_nano-banc-receivership-stupin-recovery.md` §10; DEWEY matches, WAL grades): H2 (Sunwest as holder or successor on Nano's claim): nothing beyond the 11/23 #133 title. H3, H7, H8, H9, H11: nothing shown. **No Nano-lien fact is readable.**

## Counter-Evidence
- The cash-collateral hearing may have been continued or decided in an entry the feed has not mirrored yet, or recorded inside the same minute entry. An absence on 12/08 is not evidence about what happened on 12/07.
- "(Other)" for the status conference is inferred from the 11/19 pair. The 12/07 entry could cover a different matter.

## Source Quality Assessment
Docket titles are primary but thin: who appeared, what was argued and the new dates are in the minute text and the PDFs, which the feed does not carry. CourtListener's docket web page refused `research-bot/1.0` on 11/26. Under WQ-847 B that refusal qualifies for **one logged try** under a browser-style name. That pass is PROME's to run and is marked NOT YET RUN on WILL_QUEUE row 847, so DEWEY did not attempt it. PACER (up to $3 a document) is Will's money (WQ-547): ask first; not used, and not recommended for this row alone.

## References
- https://www.courtlistener.com/docket/73112993/feed/ (fetched 2026-12-08 09:21 ET)
- Prior: `output/2026-12-05_catch-up-arbor-plaza-county-doors.md` §1; `output/2026-11-26_plaza-continental-docket-recheck.md`

## Process Report
**Searches run:** one feed fetch for this case. A first fetch used docket id 71483359, copied from `recap_pull.py`'s usage example; that is First Brands' docket. The tool's printed case name showed the mistake, and nothing from it is used here. **Data gaps:** minute text, new hearing dates, all PDFs. **Source frustrations:** the docket page refuses the plain client name; the feed lags. **Confidence:** High on titles, Low on what happened in the courtroom. **Suggestion:** have `recap_pull.py feed` print the case name in its header line, so a wrong id is caught before the rows are read (noted, not built; Will's rule is fewer checkers).
