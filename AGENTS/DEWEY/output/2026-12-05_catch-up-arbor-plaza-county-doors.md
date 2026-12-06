# Saturday catch-up: Arbor Realty current to 12/05, Plaza Continental docket, two Florida county record doors
**Date:** 2026-12-05 (written from 22:02 ET, `date`) | **Mode:** Thesis | **Confidence:** High on filings and docket titles (P); Medium on the inferred dates
**Session:** DEWEY, Claude Code on Opus 5.5, spawned by PROME prome-ba under `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`. Updates REQ-DEWEY-20261203-002 (Arbor, `output/2026-12-03_arbor-realty-failure-transmission-map.md`) and reads DOCKET line 517 (Plaza Continental) ahead of its 12/08 date. Not a new commission.

## Key finding
- **Plaza Continental (Ontario CA, 8:26-bk-10986-MH):** the free docket feed now gives full titles for the two 11/23 filings that were unknown on 11/26. **#133 is a notice filed by the FDIC as receiver for Nano Banc: the FDIC withdraws its appearance and Sunwest Bank appears and asks for notice.** **#132 is Western Alliance Bank's objection** to the debtor's turnover, adequate-protection and cash-collateral motion (Doc 103), with a declaration and five exhibits. On its title, #133 is the event WAL's pre-registered read-sheet calls H2 ("Sunwest appears"); the branch move is WAL's to apply. The documents themselves are unread.
- **Arbor Realty:** one new filing since 12/03, an 8-K of 12/04: director Melvin F. Lazar (age 87, a director since 2003 apart from May to December 2011, Audit Committee chair to 12/31/2025) resigns effective 12/31/2026, "not the result of any disagreement", and becomes a non-voting Director Emeritus; the board shrinks from 10 to 9. The common closed at **$0.92 on Fri 12/04**, its third close under $1. At a flat $0.92, the 30-session average close falls under $1.00 after **17 more sessions, about Wed 12/30**, earlier than the "first week of January" in my 12/03 report (which assumed $0.95).
- **County record doors (for CORAL's 12/10 sample):** **Broward's official-records host answered with a Cloudflare bot challenge: a stop.** Miami-Dade's online-services host answered 200 but served only a default web-server page, so the records application itself was not tested.

## 1. Plaza Continental: what the free docket shows tonight (DOCKET line 517)
Source: CourtListener's public docket feed for 8:26-bk-10986 (C.D. Cal.), one fetch 2026-12-06 03:01 UTC with `scripts/recap_pull.py feed 73112993` [PRIMARY: court docket text, as mirrored]. Saved `research/2026-12-05_L517/feed.xml` and `feed_pull.txt`. The feed holds the newest 30 entries (oldest 10/16).

| Entry | Filed | Text (free feed, verbatim where quoted) | Reads as |
|---|---|---|---|
| #132 | 11/23 | "WESTERN ALLIANCE BANK'S OBJECTION TO MOTION TO APPROVE TURNOVER OF PROPERTY FROM THE RECEIVER TO THE DEBTOR, AMENDMENT TO SCHEDULING ORDER, PAYMENT OF THE ADEQUATE PROTECTION PAYMENTS ... AND USE OF CASH COLLATERAL Filed by Creditor Western Alliance Bank (Attachments: # 1 Declaration of Al Thuma ISO Objection # 2–6 Exhibits 1–5) (Myers, Michael)" | Western Alliance is an active objecting creditor on the Ontario property. Grounds unread |
| #133 | 11/23 | "Notice of (1) Withdrawal of Appearance and Request for Notice by FDIC-R; and (2) Appearance and Request for Notice by Sunwest Bank Filed by Creditor Federal Deposit Insurance Corporation as Receiver for Nano Banc. (Zarnighian, Nahal)" | The Nano side of the case passes from the FDIC receiver to Sunwest Bank, by the receiver's own filing |
| #134 | 11/30 | "Reply" | Filer not in the title; by sequence probably the debtor's reply to #132 (inference) |
| #135 | 12/01 | "Status Report for Chapter 11 Status Conference" | The status report the court ordered for 12/1 (#129) |
| #136 | 12/02 | "Turnover of Property (BNC-PDF)" | An order on the turnover motion, by the same label pattern as #128 (inference; unread) |
| #137 | 12/02 | "Request for Removal from Courtesy Notice of Electronic Filing (NEF)" | Someone leaves the notice list; filer not in the title |
| #138 | 12/04 | "BNC Certificate of Notice - PDF Document" | Mailing certificate, probably for #136 (inference) |

**Against WAL's pre-registered read-sheet** (`AGENTS/WAL/research/2026-09-27_nano-banc-receivership-stupin-recovery.md` §10; DEWEY matches, WAL grades):
- **H2 ("Sunwest Bank appears as holder/successor on Nano's claim → U to B2"):** the title of #133 shows Sunwest appearing in place of the FDIC receiver. ⚠️ The title does **not** say whether Sunwest appears as holder, assignee or servicer, or when and how it acquired the interest. No FRBP 3001(e) transfer notice is in the feed window. Ontario currently sits at B1 on the October docket (WAL §9b, 10/14). Per CATO's caution carried on the row, nothing here proves who owned the lien on 9/25.
- **H3 (transfer to Western Alliance):** not shown. Western Alliance appears as an objector, not as a transferee.
- **H7 (balance), H8 (sale or foreclosure authorized), H11 (priority):** not shown in any title.
- **H9 (avoidance aimed at the Cantor V liens WAL holds):** not shown in a title. WAL's objection may bear on it; its grounds are unread.

**Armed for Tue 12/08 (the row's date):** Monday 12/07 at 1:30 pm PT the court holds the continued **final hearing on cash collateral** (Doc 103; interim use authorised only through 12/7, #130), now with **Western Alliance's objection (#132) and a reply (#134)** before it, and the **Chapter 11 status conference** on the 12/01 status report (#135). Read at 12/08: any minute entry or order dated 12/07 or 12/08. The free feed lags one to three days, so an empty feed on 12/08 is not evidence; re-check through Thu 12/10 before recording NO-VERDICT.

**What would answer the open questions, and what it costs:** the PDFs of #133 (who Sunwest is in the case), #132 with the Thuma declaration (Western Alliance's grounds and exhibits), #135 (sale and marketing status) and #136 (the order's terms). None is free on what DEWEY can reach: the feed gives titles only, CourtListener's API refuses anonymous requests (WQ-531) and its docket web page refused `research-bot/1.0` on 11/26. PACER costs up to $3 a document, which is Will's money: ask-first and not approved (WQ-547). DEWEY does not recommend the spend for this row alone; if WAL's grade turns on Sunwest's capacity, #133 is the single document to buy.

## 2. Arbor Realty current to 12/05 (REQ-DEWEY-20261203-002)
**EDGAR submissions list, read 2026-12-05 22:00 ET (`scripts/edgar_fetch.py 0001253986`) [PRIMARY]:** since my 12/03 read, one new filing:
- **8-K, 12/04, acc 0001253986-26-000069, Item 5.02** [PRIMARY]: Lazar resigns as a Class II director effective 12/31/2026; "not the result of any disagreement with the Company regarding its operations, policies or practices"; Director Emeritus (non-voting, advisory) from 1/01/2027; board reduced from 10 to 9 effective 12/31. Signed by CFO Paul Elenio.
- Context from the 2026 proxy (DEF 14A, 4/16/2026, acc 0001253986-26-000027) [PRIMARY]: Lazar, 87, was re-elected in 2026 for a term to 2029; he chaired the Audit Committee for more than twenty years and stepped down from the chair as of 12/31/2025, remaining a member.
- Also on the list, already before 12/03: Vanguard Portfolio Management's 13G/A (filed 10/30, event 9/30/2026): **8,881,084 shares, 4.76%** [PRIMARY, primary_doc.xml]. A second 13G/A (filed 11/04, filer CIK 0002012383) was not read.

**Prices (FORGE `fetch.py`, vendor daily bars, session of Fri 12/04; not exchange records):**

| Security | 12/02 | 12/03 | 12/04 | 12/04 volume |
|---|---|---|---|---|
| ABR common | $0.95 | $0.96 | **$0.92** (−4.17%) | 24.3M |
| ABR-PD (6.375% Series D, $25 face) | | | $5.87 | 48,421 |
| ABR-PE (6.25% Series E) | | | $5.74 | 30,841 |
| ABR-PF (6.25% fixed-to-floating Series F) | | | $7.17 | 76,885 |

**NYSE $1.00 timing (DEWEY computation on FORGE vendor closes):** the 30-session average close for 10/23 to 12/04 is **$1.596**. Holding $0.92, it first falls under $1.00 after **17 more sessions: about Wed 12/30/2026** (sessions counted Mon to Fri, 12/25 closed). ⚠️ This revises my 12/03 estimate ("about 21 more closes at $0.95, around the first week of January") on the lower price; it moves with every close. The rule mechanics (a 30-trading-day average under $1.00, then an NYSE notice and a six-month cure) are from general knowledge; the rule text was not read tonight.

**REGINALD's bank-side pass (packet of 12/03, consumed tonight):** EDGAR full-text searches from 2025-01-01, 23 bank names with "repurchase", found **no bank filer naming Arbor**; peer REITs name regional banks (Citizens, Huntington, Pinnacle, Customers, City National, Webster) in contexts REGINALD did not open. This agrees with my Addendum A3. The lender names stay unavailable from free public sources.

**HOMER's agency-book arithmetic (memo of 12/05, read):** Arbor's Fannie DUS servicing book $24.55B with 4.09% 60+ days late (Q3 10-Q, verified by HOMER), set against Fannie's multifamily book, gives HOMER's derived "a quarter to a third" of Fannie's late multifamily balance (mixed dates; HOMER's arithmetic, not re-derived here). It does not change any figure in my map.

### Next dated documents for Arbor

| Date | What | Kind | Basis |
|---|---|---|---|
| Mon 12/07 onward | Each close: the 30-session average path toward $1.00 | Market data | FORGE vendor bars |
| December 2026 | The **$850M structured repo line** reaches its stated maturity ($304.3M drawn at 9/30; extension option to Dec 2027 in the 10-Q table). Arbor did not 8-K its 2026 extensions, so no filing is expected either way | Not filed | 10-Q Note 10 (P); my Addendum A2 |
| **About Mon 12/28 to Wed 12/30** | **Quarterly preferred dividend declaration** (D, E, F), covering 10/30/2026 to 1/29/2027, payable about 1/30/2027. Announced by press release, not 8-K. A missed declaration would be the first sign of deferral | Press release | INFERRED from the 3/30, 6/29, 9/28/2026 declarations (10-Q Note 16, P) |
| **About Wed 12/30** | 30-session average close under $1.00 at a flat $0.92; an NYSE notice would follow, and Arbor would then 8-K it under Item 3.01 (four business days) | NYSE notice, then 8-K | DEWEY computation; rule from general knowledge |
| Thu 12/31 | Lazar's resignation and the board cut to 9 take effect | Already filed | 8-K 12/04 (P) |
| January 2027 | $650M repo ($176.4M drawn, no extension listed) and $400M repo ($168.0M, extension to Jan 2028) mature | Not filed | 10-Q Note 10 (P) |
| Fri 1/08/2027 | Lead-plaintiff deadline, Greenbaum v. Arbor (EDNY) | Court | Law-firm releases (S) |
| About mid to late February 2027 | Q4 2026 results 8-K and the 2026 10-K (year-end facility table, loss-sharing reserve, servicing delinquency) | Filing | Arbor's past filing pattern (INFERRED) |

## 3. County record doors for CORAL (CORAL's 12/04 packet)
One homepage load each with `scripts/site_passive_check.py` (client name `research-bot/1.0`, no search, no path beyond `/`), 2026-12-06 02:59 UTC (21:59 ET 12/05). Saved `research/2026-12-05_county-records-door-check/checks.json`.

| System host | Result | Reading under WQ-847 B |
|---|---|---|
| `officialrecords.broward.org` | **HTTP 403, `Server: cloudflare`, `cf-mitigated: challenge`, page title "Just a moment..."** (challenge-platform markers) | **A bot challenge: a STOP for automation.** Not retried, and no other client name tried. CORAL's 12/10 Broward sample uses another source |
| `onlineservices.miamidadeclerk.gov` | **HTTP 200**, page title "IIS Windows Server" (a default server page), Sectigo certificate | **No challenge at this door.** ⚠️ The root page is a placeholder; the official-records application sits at a path beneath it, which was not loaded (one load, no extra paths). CORAL's first load of the search page at 12/10 is still the test, under the same stop rule |

Tool change tonight: `site_passive_check.py` now keeps a refused response's status, headers, page title and challenge markers, so a bot challenge and a bare refusal can be told apart (the rule treats them differently). Before the change it recorded only "HTTPError 403".

## Counter-evidence
- **Plaza:** a notice of appearance is not proof of ownership. Sunwest could appear as servicer for the FDIC, or under a loss-share or loan-sale arrangement whose terms decide who bears the loss. The FDIC receiver's withdrawal shows it no longer wants notice, not that it sold the lien. Western Alliance's objection may be about adequate-protection mechanics rather than a challenge to Nano's or Sunwest's lien.
- **Arbor:** the director is 87 and stays on as emeritus, and the 8-K states no disagreement. Read alone, the resignation reads as retirement, not a governance signal. The $1.00 timing is arithmetic on an assumed flat price: a close back above about $1.10 for a week pushes the date into January. Nothing filed since 10/30 shows a missed payment, a covenant breach or a lender action.
- **County doors:** a challenge to this machine's script is not proof that a person in a browser would be blocked, nor that the records are unavailable to CORAL by other lawful routes.

## Source quality assessment
Arbor filings and the Plaza docket titles are primary. Prices are vendor daily bars. The Plaza readings beyond the titles are inferences from labelling patterns and are marked. The main gap is the unread documents behind #132, #133, #135 and #136, all behind PACER.

## References (accessed 2026-12-05/06)
- Arbor 8-K 12/04/2026: https://www.sec.gov/Archives/edgar/data/1253986/000125398626000069/
- Arbor DEF 14A 4/16/2026: https://www.sec.gov/Archives/edgar/data/1253986/000125398626000027/
- Vanguard 13G/A (filed 10/30/2026): https://www.sec.gov/Archives/edgar/data/1253986/000210012126001064/
- Plaza Continental docket feed: https://www.courtlistener.com/docket/73112993/feed/
- WAL §10 read-sheet: `AGENTS/WAL/research/2026-09-27_nano-banc-receivership-stupin-recovery.md`
- Prior reports: `output/2026-12-03_arbor-realty-failure-transmission-map.md`; `output/2026-11-26_plaza-continental-docket-recheck.md`; CORAL answer `AGENTS/CORAL/inbox/processed/2026-12-03_from-DEWEY_county-records-access-answer.md`

## Process report
**Searches run:** no web searches. Requests: EDGAR submissions list (1), EDGAR documents (8-K, proxy full-text and document, two 13G/A reads), one docket feed fetch, two county homepage loads, FORGE prices. **Data gaps:** documents #132 to #136 (PACER); the 11/04 13G/A; the NYSE rule text. **Source frustrations:** Broward challenge (stop); the CourtListener docket page refused the honest client name on 11/26, and the 11/26 record does not say whether that was a bare refusal or a challenge, so no browser-name try was taken tonight. **Confidence:** High on what is filed; the inferred dates are labelled. **If I had more time/tools:** the four Plaza PDFs. **Suggestions:** `recap_pull.py` could print each feed entry's full summary (it truncates in the TSV); done by hand tonight from the saved XML.
