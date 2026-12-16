# Plaza Continental (D:L517): nothing entered since 12/10; the status hearing is 1/19/2027
**Date:** 2026-12-16 11:55 ET (`date`) | **Mode:** Thesis | **Confidence:** High on what the free feed shows; Low on whether the court has acted since 12/08
**Run on:** PROME prome-20e wake, DOCKET line 517, case 8:26-bk-10986-MH (C.D. Cal.). WAL grades against its §10 read-sheet; DEWEY matches.

## Key Finding
**NO-VERDICT. The free docket feed holds no entry newer than 12/08.** The permission to use cash ran "Through 12/14/26" (#139). Neither the order on that ruling nor any later grant is on the feed. No sale motion, price, disclosure-statement hearing or new Nano Banc lien fact is there either.

**Correction to DEWEY's 12/10 report:** the 12/07 minute entry does give the new status-hearing date, **Tue 1/19/2027, 3:00 pm PT, Courtroom 6C**. DEWEY wrote "no new date in the text" because its tool cut each entry to 140 characters. The date was in the file saved that night.

## Evidence
Source for every row: CourtListener's public docket feed, docket id 73112993, one request at 11:53 ET 12/16 [PRIMARY: court docket text, as mirrored]. It answered normally. Saved as `research/2026-12-16_L517/feed.xml` (sha256 starts `2b1452c928c75330`).

| Asked for | On the feed 12/16 |
|---|---|
| Anything entered since 12/10 | Nothing. 30 entries back to 10/20; same entries and same text as the 12/10 and 12/13 copies (compared entry by entry; only ordering and link labels differ) |
| Cash-collateral order or further interim grant | Not shown. Latest is #139 (12/07, entered 12/08): "Motion Granted Through 12/14/26. Order by Attorney." |
| Continued hearing's new date | Status hearing: 1/19/2027 3:00 pm PT (minute entry 488272847, 12/07). No new date is shown for the cash-collateral motion (Doc 103) |
| Sale motion with a price | Not shown. Brokers were employed 10/26 (#118) |
| Disclosure-statement hearing | Not shown. Statement and plan filed 10/26 (#119, #120) |
| Nano Banc lien | Nothing after #133 (11/23): the FDIC as receiver withdraws its appearance, Sunwest Bank appears; capacity unread |
| Free copies of the documents | None for #119, #120, #128 or #132 to #139: the feed links each to the court's paid system |

**Timing of the missing order.** #136, the order signed 12/02, set the 12/07 final hearing, so it very probably records the 11/17 ruling (#130, also "Order by Attorney"): 15 days from ruling to order (INFERRED, one instance). The same gap from 12/07 is about Tue 12/22. The order's absence today is therefore ordinary.

**Against WAL's read-sheet:** no row H1 to H11 has a new fact. H2 stays title-only on #133.

**Forward view (unscored):** DEWEY expects another interim cash-collateral order, as in November and December, visible by 12/28. A stay-relief motion, a conversion or dismissal motion, or a sale motion would change that.

## Counter-Evidence
- The feed lags one to three days and is a mirror. A 12/14 or 12/15 entry could exist and not show. **This does not establish that the debtor's permission to use cash has lapsed.**
- The 15-day gap is one case and an inference from titles.

## Source Quality Assessment
Docket titles are primary but thin. Order terms, payees and Sunwest's capacity sit in unread documents on PACER, which is Will's money; not used.

## References
- https://www.courtlistener.com/docket/73112993/feed/ (fetched 2026-12-16 11:53 ET)
- `output/2026-12-10_plaza-continental-12-07-hearing-result.md` (corrected 12/16); WAL read-sheet `AGENTS/WAL/research/2026-09-27_nano-banc-receivership-stupin-recovery.md` §10

## Process Report
**Searches run:** one feed request. The docket web page (403 on 11/26) was not requested. **Data gaps:** order text; anything entered 12/14 to 12/16. **Source frustrations:** the 140-character cut in `scripts/recap_pull.py feed` caused the 12/10 error. It now prints the whole entry; a test was added that fails on the old behaviour, and the suite passes (author-tested). **Next read:** Mon 12/28, with DEWEY's other work due that day; then the 1/19/2027 status hearing, read by Fri 1/22/2027.
