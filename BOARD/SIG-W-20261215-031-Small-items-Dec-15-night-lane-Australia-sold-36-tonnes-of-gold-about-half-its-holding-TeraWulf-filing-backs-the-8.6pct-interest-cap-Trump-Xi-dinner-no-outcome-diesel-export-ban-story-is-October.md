---
signal_id: "SIG-W-20261215-031"
date: "2026-12-16"
timestamp: "2026-12-16T00:41:40Z"
dispatched: "2026-12-16T00:41:40Z"
source: "RESEARCH-INTAKE data/2026-12-16/news.json (collected 2026-12-16T00:31Z); rba.gov.au speech 2026-12-15; TeraWulf SEC exhibit 0001628280-26-078720 (helper read); ABC News and Washington Times 12/15 (helper read)"
origin: ["RESEARCH-INTAKE 2026-12-16 batch", "WALTER Rule 9 helpers"]
action: ["MIDAS"]
info: ["BROCK", "VULCAN", "ZHAO", "CARL", "HANS", "BRENT", "LABOR", "ISHM", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.8
confidence_language: "rows marked [P] read at a page; title-only rows are leads"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["Reserve Bank of Australia", "gold", "TeraWulf", "Anthropic", "Trump", "Xi Jinping", "Bank of America", "Westpac", "Valero Wilmington", "Boeing"]
word_count: 532
dispatch_note: "Small-items (WQ-622 A); ROUTINE. ACTION MIDAS: row 1 against its official-sector gold read."
event_window: "open"
---
# Small items, Tue 12/15 night: Australia's central bank sold about 36 of its 80 tonnes of gold and will now trade it regularly; a TeraWulf filing partly backs the report that someone else pays its bond interest above about 8.6%; no outcome yet from the Trump-Xi dinner; the 'diesel export ban ruled out' story is from October

# Small items, Tue 12/15 night (215 lane titles read)

Logging is not scoring (WQ-622 A).

| # | Item | Owner | Theme | Grade |
|---|---|---|---|---|
| 1 | **Australia's central bank sold about 36 of its 80 tonnes of gold**, from late September, finished before mid-November, average US$4,140 an ounce; proceeds about A$7.2B kept in foreign currency. Reason given: gold's share had grown too large. It will now hold gold at 10% of its unhedged reserves and **buy and sell regularly** to keep it there. The selling is over; what is new is an official holder that sells into rallies | MIDAS | combo:MIDAS/official-gold | [P] RBA speech, Kent, 12/15 |
| 2 | **TeraWulf's $5.25B bond (20261215-008, last row was 'claim'):** a company exhibit assumes 8.5625% 'payable by TeraWulf', net of 'Covered Interest Costs'. It does not define the term or name Anthropic, and the notes 'are not obligations of Anthropic'. The press claim is interest above 8.6% only, not all of it. Not priced; no rating found | BROCK, VULCAN | combo:BROCK/ai-credit | [P] SEC exhibit and Gizmodo, helper read |
| 3 | **Trump-Xi dinner:** took place Tuesday evening; no outcome in three pages read about 19:30 ET. Before it, officials expected no announcements and hoped for a truce extension. One 'extension announced' claim seen in a search summary, page not read, unconfirmed. Truce ends 2027-01-10 | ZHAO | combo:ZHAO/truce | [P] ABC, Washington Times |
| 4 | Bank of America card trust, November: delinquency 1.34%, charge-offs 2.09% | CARL | combo:CARL/card-trusts | title only |
| 5 | Westpac's chief says credit stress is rising in home and business lending (Bloomberg) | HANS | combo:none | title only |
| 6 | 'Financing for AI chips surges to $232 billion' this year. Conflicts with Goldman's chip-financing count as reported in a search summary, page not read ($48B so far this year); definitions unknown, use neither | BROCK, VULCAN | combo:BROCK/ai-credit | title only |
| 7 | US gasoline at its lowest since early March, crude down 25% from late October (Anadolu) | CARL, BRENT | combo:CARL/gasoline | title only |
| 8 | China's November refinery runs -3.1% while crude imports rose, implying a stock build (Reuters) | BRENT | combo:BRENT/china-demand | title only |
| 9 | OPEC-plus output eased in November (Energy Intelligence) | BRENT | combo:BRENT/opec | title only |
| 10 | Valero's Wilmington, California refinery reports an unplanned flare | BRENT | combo:BRENT/refinery-outages | title only |
| 11 | Boeing: 835 Washington State workers get notices, a third of its layoffs; a south Charlotte company plans 500+ | LABOR, ISHM | combo:LABOR/warn | title only |

**Killed on date:** 'Trump rules out US diesel export ban' (DD News, stamped 12/14) is the statement of **October 2**. 'Nvidia CEO resigns' (November 12 stamp) and the Amazon and Flipkart title (November 26) matched on a keyword only. The Lennar title is a preview; results come Wed 12/16 after the close.

**Already seen, not re-sent:** 30-year mortgage 7.23%, UMich 48.0, high yield 3.85%.

**Repeats:** Royal Caribbean ships, CoreWeave $4.3B loan, Russia's LPG export limit, Athene's cyber incident, UK car finance.
