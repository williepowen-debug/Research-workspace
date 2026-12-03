# Fact-check: "US stocks trade 23 hours a day from December 6"

**Checked:** 2026-12-02 23:05 EST (stamp from `date`), by a QUBE-spawned checker. Not committed.
**Claim** (social-media post by @NoLimitGains, 2026-11-28, from Will's bookmarks; unverified at source): "BREAKING: Starting December 6, US stocks will trade 23 hours a day, 5 days a week. Nasdaq and NYSE Arca open at 9 PM ET on Sunday and stay open until 8 PM ET on Friday. The only break is one hour each night, from 8 to 9 PM."
**Basis:** every quote below was read at the primary document named. SEC PDFs were fetched with the repository's compliant SEC client string and text-extracted. Federal Register text came from govinfo.gov. Secondary search results were used only to find documents and are not quoted.

## Verdict: PARTLY CONFIRMED

| Part of the claim | Finding |
|---|---|
| Nasdaq and NYSE Arca: 9 PM ET Sunday to 8 PM ET Friday, with a one-hour pause from 8 to 9 PM | **CONFIRMED** for both venues, from the rule texts and the venues' own notices |
| "Starting December 6" | **CONFIRMED for NYSE Arca**: its regulatory memo of 2026-11-10 says "Beginning Sunday, December 6, 2026". **For Nasdaq it is the stated target, not yet confirmed as final.** Nasdaq's filings say the Exchange "expects to commence on December 6, 2026" (filing of 2026-12-02), and Nasdaq's own data notice says "subject to DTCC and SIP readiness". Under Nasdaq's approved rule, the Night Session cannot start until Nasdaq files a separate readiness rule change (the "Night Session Proposed Rule Change"). **I did not find that filing** among the SEC's published Nasdaq notices up to 2026-12-02 (see the list of what was checked). |
| "US stocks will trade 23 hours" | **OVERSTATED.** Two exchanges are extending their hours. The NYSE Arca memo, footnote 2: "Trading sessions on NYSE, NYSE American, NYSE National and NYSE Texas will continue to operate within their current trading hours." The NYSE itself is not extending. All NMS stocks (all exchange-listed stocks and funds) are *eligible* to trade overnight on these two venues. |
| "The only break is one hour each night" | **CONFIRMED.** Pause is 8 to 9 PM ET, Monday to Thursday. The weekend runs from Friday 8 PM to Sunday 9 PM. On Nasdaq all resting orders are cancelled at 4:00 AM, when the Night Session hands over to the Day Session; no trading gap is stated at that point. Holidays change the schedule (see below). |

**Calendar check:** 2026-12-06 is a Sunday (`date -d 2026-12-06 +%A` returned "Sunday"; 12-07 is a Monday). The first overnight session opens **Sun 12/06 at 9:00 PM ET**. Its trades carry **trade date Mon 12/07**.

## (1) What each primary source says

| Source (date) | URL | What it says (brief quote) |
|---|---|---|
| SEC approval order, Rel. 34-105199, SR-Nasdaq-2025-109 (order 2026-04-10; FR 2026-04-15, 91 FR 20222) | https://www.govinfo.gov/content/pkg/FR-2026-04-15/html/2026-07259.htm | "Order Granting Accelerated Approval … To Extend the Exchange's Trading Hours to 23 Hours a Day, Five Days a Week". Day Session "4:00 a.m. ET … 8:00 p.m. ET", Night Session "9:00 p.m. ET … 4:00 a.m. ET the next calendar day". "the trading week will commence with a Night Session on Sunday nights at 9:00 p.m. ET … The trading week will end at the conclusion of the Day Session on Friday." "All NMS Stocks would be eligible to trade during the proposed Night Session." Launch is "upon the availability of the Securities Information Processor". The Exchange "shall not commence operation of the Night Session unless the Equity Data Plans … have provided the Exchange with notification that they are prepared …", and before starting it "will file a proposed rule change … (`Night Session Proposed Rule Change`)". |
| Same order, on the close | same | Nasdaq "had not proposed to modify the time for the Closing Cross and … the time would remain unchanged at 4:00 p.m. ET." The Day Session "will continue to feature both the Nasdaq Opening Cross and the Nasdaq Closing Cross." |
| Same order, on funds (ETPs) | same | "Nasdaq may designate the following for trading during the Night Session: Exchange Traded Fund Shares, Portfolio Depositary Receipts listed pursuant to Rules 5705(a)(4) and (5), and Index Fund Shares." |
| SEC notice of filing, Rel. 34-104563, SR-NASDAQ-2025-109 (2026-01-08) | https://www.sec.gov/files/rules/sro/nasdaq/2026/34-104563.pdf | "Trades occurring at or after the commencement of a Night Session and before midnight will be assigned a trade date of the following day." Also: "a trade submitted to the Exchange at or after 9:00 PM ET on a given weekday will have a trade date of the following calendar day." |
| SEC notice, Rel. 34-104886 (2026-02-25) | https://www.sec.gov/files/rules/sro/nasdaq/2026/34-104886.pdf | Extended the period for Commission action on SR-Nasdaq-2025-109. This is procedural only. |
| SEC notice, Rel. 34-106968, SR-NASDAQ-2026-102 (2026-11-23) | https://www.sec.gov/files/rules/sro/nasdaq/2026/34-106968.pdf | "23/5 Trading … scheduled to commence on December 6, 2026". Overnight price bands (LULD Plan Amendment 27, approved 2026-08-05) "are expected to commence on December 6, 2026." |
| SEC notice, Rel. 34-107023, SR-NASDAQ-2026-103 (2026-12-01) | https://www.sec.gov/files/rules/sro/nasdaq/2026/34-107023.pdf | "The Exchange stated that the expected launch of 23-5 Trading, including the Night Session, is expected to be on December 6, 2026". |
| SEC notice, Rel. 34-107040, SR-NASDAQ-2026-107 (2026-12-02) | https://www.sec.gov/files/rules/sro/nasdaq/2026/34-107040.pdf | Repeats the readiness-filing condition, then "… which the Exchange expects to commence on December 6, 2026." |
| Nasdaq Data News #2026-8 (2026-09-24) | https://www.nasdaqtrader.com/TraderNews.aspx?id=DN2026-8 | Nasdaq "will begin operating a new trading session from 9:00 PM ET to 4:00 AM ET beginning December 6, 2026". The existing 4:00 AM–8:00 PM session will "remain exactly as is in all capacities." |
| Nasdaq Data News #2026-3, updated 2026-11-12 | https://www.nasdaqtrader.com/TraderNews.aspx?id=DN2026-3 | 23-hour day "expected December 6, 2026, subject to DTCC and SIP readiness"; "(9:00 PM EST – 8:00 PM EST)". |
| Nasdaq Equity Trader Alert #2026-56 (2026-09-28) | https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-56 | "launch of nearly continuous 23-hour, 5-day trading on the Nasdaq Stock Market beginning December 6, 2026". Pre-production testing uses "Test symbols only". |
| Nasdaq Equity Trader Alert #2026-73 (2026-11-23) | https://www.nasdaqtrader.com/TraderNews.aspx?id=ETA2026-73 | "Pending SEC approval, the following [pricing] amendments will be operative Sunday, December 6, 2026 on Nasdaq". |
| UTP Vendor Alert #2026-20 (2026-07-06) and #2026-24 (2026-08-12) | https://www.nasdaqtrader.com/TraderNews.aspx?id=UTP2026-20 · https://www.nasdaqtrader.com/TraderNews.aspx?id=UTP2026-24 | "Beginning December 6, 2026, the UTP SIP will operate 23 hours a day, five days a week". "Sunday at 9:00 p.m. ET through Friday at 8:00 p.m. ET". The UTP SIP is the consolidated feed for Nasdaq-listed securities, QQQ among them. |
| CTA Extended Trading Hours FAQ v1.3 (last updated 2026-11-20) | https://www.ctaplan.com/publicdocs/ctaplan/CTA_Extended_Trading_Hours_FAQ.pdf | "The implementation date is December 6, 2026, dependent on Listing Exchange readiness and regulatory approvals." "The entire 9:00 PM – 8:00 PM window is one trading day. Trades and Quotes reported between 9:00 PM and 12:00 AM are counted under the next calendar date for all statistical calculations (e.g., volume …)". "Trades executed outside Regular Trading Hours (9:30 AM – 4:00 PM) will continue to use the 'T' sale condition and are not Last Sale eligible." "Trades executed during ETH are included in consolidated volume totals". The CTA is the consolidated feed for NYSE- and Arca-listed securities. |
| NYSE Arca Regulatory Memo RM-26-08 (2026-11-10) | https://www.nyse.com/publicdocs/nyse/markets/nyse-arca/rule-interpretations/2026/Extended_Hours_Trading_(Arca_Equities)_(11.10.2026).pdf | "Beginning Sunday, December 6, 2026, NYSE Arca … will operate 23 hours a day, five days a week". "All National Market System (`NMS`) securities will be eligible to trade, including … exchange-traded products (`ETPs`)." Overnight 9:00 PM–4:00 AM, Early 4:00–9:30 AM, Core 9:30 AM–4:00 PM, Late 4:00–8:00 PM. "one-hour trading pause from 8:00 p.m. until 9:00 p.m. Mondays through Thursdays". "Trading begins at 9:00 p.m. on a continuous basis, with no opening auction." It cites the SEC approval Rel. 34-102400 (Feb 2025) and the session filing Rel. 34-105532. |
| DTCC press release (2026-06-29) | https://www.dtcc.com/news/2026/june/29/nscc-now-live-with-clearing-hours-extended | NSCC "has extended its clearing hours to 24x5 availability, from Sundays at 8:00 PM ET to Fridays at 8:00 PM ET." Clearing hours do not stand in the way of the date. Nasdaq's DN2026-3 still lists "DTCC … readiness" as a condition. |
| QQQ summary prospectus, 497K (dated 2025-12-22, filed 2025-12-19) | https://www.sec.gov/Archives/edgar/data/1067839/000110465925123275/tm2529177d5_497k.htm | Cover: "QQQ Invesco QQQ Trust SM, Series 1 The Nasdaq Stock Market LLC". QQQ's listing exchange is Nasdaq. |

## (2) Effective date(s) and phasing

- **NYSE Arca:** Sunday 2026-12-06, stated without condition in the 2026-11-10 memo. Rule 7.34-E(T) "will replace the current version of Rule 7.34-E effective December 6, 2026."
- **Nasdaq:** expected Sunday 2026-12-06. It is conditional on SIP readiness and on Nasdaq filing its Night Session readiness rule change, and Nasdaq's data notice adds "DTCC and SIP readiness". **Open item:** the readiness filing was not among the SEC's published Nasdaq notices through 2026-12-02. That list covered SR-NASDAQ-2026-094 to -107; -104 and -105 were not shown, and a filing can precede its SEC notice by days. So: not found, not shown to be absent. Under the approved rule, the Night Session lapses if that filing is not made within 18 months of 2026-04-10.
- **Feeds:** the UTP SIP and the CTA SIP both go live on 2026-12-06. The CTA's date is "dependent on Listing Exchange readiness and regulatory approvals".
- **Phasing by security list:** **none found.** Nasdaq's pre-production ran on test symbols only, and CTA's pre-launch (Nov 8 to Dec 5) used "test symbols only". No production phase-in list was found at any primary source. LULD overnight price bands are themselves "Phase 1" of a two-phase plan (Amendment 27). That phasing covers the price protections, not which securities may trade.
- **Holidays:** the session that would start on the eve of a holiday does not run; trading resumes at 9 PM on the holiday itself (Arca memo; the Nasdaq order has matching text).

## (3) Does it cover QQQ, and on which venue(s)?

- QQQ is listed on **The Nasdaq Stock Market LLC** (prospectus cover). It is an NMS security reported on the UTP SIP.
- **NYSE Arca:** yes. "All National Market System (NMS) securities will be eligible … including … ETPs" (memo, 2026-11-10). QQQ would trade there under unlisted trading privileges, the right of an exchange to trade a security listed elsewhere.
- **Nasdaq:** eligible in principle. The order says "All NMS Stocks would be eligible to trade during the proposed Night Session", but it also says Nasdaq "may designate" its listed fund types (ETF Shares, Portfolio Depositary Receipts, Index Fund Shares) for the Night Session. **I found no primary Nasdaq document naming QQQ** or listing the symbols designated for the first night. Treat QQQ on Nasdaq as **likely but unverified at symbol level**.
- Not checked: 24X, Cboe and other venues; Nasdaq Texas and PSX hours. Secondary sources say Nasdaq Texas and PSX keep their current hours; that is unverified here.

## (4) Trading-date convention

- **Nasdaq:** trades from 9:00 PM to before midnight get **the following day's trade date**. Trades from midnight to 4:00 AM fall on that same calendar day, which is also the next business day. Example from the filing: a trade at 9:30 PM ET on Mon Oct 10 gets trade date Oct 11 and settles T+1 (34-104563).
- **NYSE Arca:** same rule. Trades 9:00 PM–11:59 PM on 12/7/2026 have trade date and clearing date 12/8/2026 and settle 12/9/2026. Trades 12:00–4:00 AM on 12/8 have trade date 12/8 (memo § II.E, table).
- **CTA SIP:** "The entire 9:00 PM – 8:00 PM window is one trading day." Trades from 9 PM to midnight count under the next calendar date for statistics, volume included. The UTP SIP's statistical convention was not found in the UTP alerts read.
- **The trade date for the session opening Sun 12/06 at 9 PM is Mon 12/07.** That trade date runs from Sun 9 PM to Mon 8 PM ET.

## (5) Verdict, and everything checked

**PARTLY CONFIRMED.**
- The schedule (Sun 9 PM to Fri 8 PM ET, 8–9 PM pause), the two venues (Nasdaq and NYSE Arca) and the 12/06 date are confirmed. The date is firm for NYSE Arca and the stated expectation for Nasdaq.
- The Nasdaq Night Session still needs a readiness filing under its own rule, and that filing was not located.
- "US stocks will trade 23 hours" overstates it. Two exchanges extend their hours; the NYSE, NYSE American, NYSE National and NYSE Texas keep their current hours.

**Checked:** govinfo FR 2026-07259 (approval order); SEC PDFs 34-104563, 34-104886, 34-106865, 34-106968, 34-107023, 34-107040; the SEC listing of Nasdaq rule notices (page 1, through 2026-12-02); Nasdaq Trader DN2026-8, DN2026-3, ETA2026-56, ETA2026-73, UTP2026-20, UTP2026-24; CTA ETH FAQ v1.3; NYSE Arca RM-26-08; DTCC release of 2026-06-29; QQQ 497K on EDGAR and the EDGAR submissions index; the Invesco QQQ home page (shows no listing venue and no hours statement; "as of 9/30/2026").

**Blocked or unreachable:**
- listingcenter.nasdaq.com/rulebook/nasdaq/rulefilings returned **HTTP 403**. It was skipped, so Nasdaq's own filing index (which may show a readiness filing before the SEC notice) was not read.
- nasdaq.com/23-5-trading (Nasdaq's 23/5 hub) **timed out twice** with no data.
- I did not try to get past either. The SEC filings were not read for NYSE Arca's approval order (34-102400) or its session filing (34-105532); the Arca memo that cites them was read instead.

## (6) What it changes for a desk that measures QQQ's daily close

- **The official close is unchanged.** Nasdaq's Closing Cross stays at **4:00 PM ET** (approval order, citing Nasdaq's letter), and the official closing price is still set by that cross. Under the CTA convention, trades outside 9:30 AM–4:00 PM carry the "T" condition and are **not last-sale eligible**. The same treatment on the UTP feed is expected but was not confirmed at a primary document. A regular-session close series is therefore not disturbed by the change itself.
- **A vendor's "daily bar" may change shape.** From trade date Mon 12/07, a bar can cover Sun 9 PM to Mon 8 PM ET. Consolidated **volume will include overnight trades** (CTA Q12; counted under the next date). A vendor's open, high and low may come from the 9 PM print rather than 9:30 AM, depending on that vendor's own convention, which was not checked. Before trusting a vendor's OHLCV across 12/06, confirm it still builds the bar from the regular session, or split the series at that date.
