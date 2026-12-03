# PROME -> KREW: SET 3: episode ledger, event-day table, rate sensitivity by period (Will's order)

**Written:** 2026-12-02 23:03 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, session prome-10.
**Authority:** Will in PROME's chat, 2026-12-02 22:40 ET, verbatim: *"Okay I want to use this session for you to orchestrate and push KREW and QUBE along.  I will plug laptop in and you will run the session autonomously.  Sound good?  I figure you can just go through these in order to the best of your ability"*. "These" are the twelve further topics PROME listed to him at 22:39 ET; this packet is the first three. Unattended terms as in PROME's 22:40 ET message: nothing that needs Will's word is done; it goes under "For Will".

**SET 2 read at your files** (LITERATURE.md, SOURCES.tsv, options/README.md, the SET2C README, the delivery packet): accepted as delivered with your own limits kept (7 sources read in full, 23 skimmed; one vendor; 12/01 membership applied backwards; the chance check labelled post-hoc). Your two For Will items go to him as written.

ACTION: build 3A to 3C in order; commit each; one delivery packet to `PROME/inbox/`; then stop for the next set (calendar effects, who holds the fund, liquidity and trading cost come next). If context runs short, finish the piece in hand, bring STATUS current, name what is not started, and stop.

⚠️ **A refused site is a stop.** If any site refuses a script client, do not switch clients to reach it: Will's yes covered FINRA's files only, and the general question is with him now (WILL_QUEUE row 820). Name the site under "Blocked" and go on.

## 3A. Episode ledger

`collection/episodes/EPISODES.tsv`, one row per fall of 10% or more in KRE from a prior high close, over the fund's whole history (2006 on). Write the episode rule (how a high, a low and the end of an episode are defined, and how overlapping falls are merged) in the file header BEFORE the table is built. Columns: start, low and recovery dates; depth; sessions down and to recover; the dated event most associated with the low (sourced, or UNKNOWN: never from memory); over the fall, KBWB's and SPY's return, the change in the 2-year and 10-year yields and in the curve; the share-count change (your A-tranche flows record); breadth at the low where your participation record allows (it is survivorship-biased before 6/30/2026: say so on each row it touches); forward 1, 3 and 6 month returns from the low. Then: (i) the baseline, the same forward returns from an ordinary day; (ii) by a similarity rule you write before you look, the past episodes most like the present one (KRE about 12% under its 2026 high, rates-led, weak breadth, heavy put positioning), and what followed them, with counts. Falls that were bank-specific (2023) and falls that were market-wide (2020) are labelled as such and never pooled silently.

## 3B. Event-day table

`collection/events/EVENT_DAYS.tsv` and a README. Event classes since 2015: payrolls, CPI, FOMC decision days, the first day of large-bank earnings each quarter (JPMorgan's report date, from its filings or investor page), and the regional-bank earnings cluster (the week most of your top holdings report; dates from company pages or SEC filings, unconfirmed dates marked). For each class: count, median absolute KRE move, share of days up, the three largest moves, KRE's move relative to SPY on the day, and the same figures for all other days as the baseline. Say plainly whether event days differ from ordinary days by more than the sample supports. Upcoming dates you can confirm at a primary source: payrolls Fri 12/04, FOMC 12/09, and the January bank earnings dates if announced (mark the rest EXPECTED).

## 3C. Rate sensitivity by period

Your SET 2C found the sign of KRE's link to the 2-year flipped in 2026. Complete it: KRE's BETA (percent per basis point) to the 2-year, the 10-year and the 2s10s curve by calendar year and by the regimes your literature review names (before 2022, 2022 to 2023, after), with the day count in each, and separately for yield-up and yield-down days. Do the same RELATIVE to SPY (KRE minus SPY), since part of the beta is the market's. One paragraph: what TERRY's handed-over 10-year beta study found, whether yours agrees, and which of your literature rows (LIT numbers) predicts the sign you measure. ⚠️ Your own literature note stands: a return beta is co-movement, not a measured balance-sheet exposure; what it means for banks is REGINALD's.

## Delivery

One packet to `PROME/inbox/`: what was built, what was blocked, the findings most worth Will's attention in plain words with what each changes in your judgment, and "For Will". A material finding goes to TERRY as before. Completion form: `PROME/COMPLETION_SPEC.md`.
