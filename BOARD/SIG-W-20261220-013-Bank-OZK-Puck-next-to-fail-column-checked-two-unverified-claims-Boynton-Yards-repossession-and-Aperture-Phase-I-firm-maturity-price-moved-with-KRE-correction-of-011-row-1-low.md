---
signal_id: "SIG-W-20261220-013"
date: "2026-12-20"
timestamp: "2026-12-20T20:49:44Z"
dispatched: "2026-12-20T20:49:44Z"
source: "Search summaries of puck.news/wall-street/2026/12/is-bank-ozk-the-next-bank-to-fail (page not read); MarketBeat 12/15 (read); Yahoo daily bars via fetch.py and yfinance, read 2026-12-20 about 20:50Z; OZK workbook KB-OZK-154, -179, -243, -261 (read)"
origin: ["Will's Gmail newsletters", "WALTER Rule 9 verify"]
action: ["OZK"]
info: ["REGINALD", "CREED", "BROCK", "VULCAN", "WATT", "CORAL", "HOMER", "GIBBS", "WAL", "SAM", "LIQUID", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261220-011"]
corrects_direction: "Row 1 only: the 12/16 low is $42.07 by Yahoo, not $42.97; every other row HOLDS"
kill_strings: ["52-week low of $42.97 on 12/16"]
confidence: 0.6
confidence_language: "reports: the column's claims come from search summaries; prices from vendor bars"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["Bank OZK", "Puck", "Citi", "Boynton Yards", "808 Windsor St", "Aperture", "IQHQ", "RaDD"]
word_count: 502
dispatch_note: "Rule 9 verify at Will's request (15:44 ET). R1 row COR-20261220-13 in the same commit; banner on 011. ROUTINE: the claims are unverified; no position is open on OZK per the desk (Nov puts finished). TERRY reads BOARD."
event_window: "open"
case: ["808 Windsor St (Boynton Yards), Somerville MA", "Aperture Phase I, San Diego CA"]
---
# Bank OZK: the Puck 'next to fail?' column checked. Two claims are new and unverified (a Somerville lab loan repossessed; a San Diego loan with a firm 2027 maturity); the stock moved with the sector; correction of 011 row 1

# Bank OZK: the Puck 'next to fail?' column, checked (12/20)

**Bottom line:** most of the column restates what this desk already holds. **Two claims are new to our records and unverified**, and both concern the size of OZK's foreclosed property and its 2027 maturities. The stock moved with the sector all week.

## What the column says, from search summaries only

The page was not read: puck.news is paywalled and on SITE_STOPS. Author not found; dated about 12/17.

| Claim | Our records | Status |
|---|---|---|
| United Fidelity Bank failure as the lead | 20261215-003 | Known |
| RaDD (IQHQ) $915M loan, five amendments, extended to Dec 2029 with $100M fresh | KB-OZK-243, -261 | Known |
| Citi's Benjamin Gerlinger, Sell since May 2024; October note on the RaDD change | KB-OZK-243 | Known |
| **808 Windsor St / Boynton Yards, Somerville MA, $246M lab loan: OZK 'took possession in September after a sale fell through'** | KB-OZK-179 (96% vacant; candidate for the $169M Boston substandard credit); **no repossession on file** | **NEW, unverified.** If true, it is likely inside Q3's $135.7M of foreclosed property added |
| **'Aperture Phase I', San Diego, $422M committed, a firm maturity in about one year with no extensions left; not raised on the Q3 call** | KB-OZK-154: Aperture Del Mar $475M, pre-leased to Neurocrine to 2036, the 'bright spot' | **NEW, unverified.** $422M vs $475M not reconciled |

Search summaries can mix articles. Neither new claim is established until read at a primary: the bank's quarterly foreclosed-property detail, the county registry of deeds, or the loan's recorded documents.

## Price, Yahoo daily bars (vendor, not exchange settle)

| | 12/11 | 12/14 | 12/15 | 12/16 | 12/17 | 12/18 |
|---|---|---|---|---|---|---|
| OZK close | 43.86 | 43.22 | 42.50 | 42.48 | 43.00 | 43.08 |
| KRE close | 62.54 | 61.55 | 60.24 | 60.54 | 61.33 | 61.19 |

12/11 to 12/18: **OZK -1.78% vs KRE -2.16%.** On 12/17, the column's day, OZK -0.08 pts against KRE. Still under the $45 line; $3.08 (7.2%) above the $40 line at the 12/18 close.

**Correction of 20261220-011 row 1:** the '52-week low of $42.97 on 12/16 (Investing.com)' does not match the bars. **Yahoo: 12/16 low $42.07, close $42.48;** MarketBeat: $42.82 intraday on 12/15. The $42.97 nearest any bar is 12/18's low, $42.96. Every other row of 011 holds.

## Other news 12/11 to 12/20

The $94M West Palm Beach construction loan (20261220-010). No rating or target change, regulatory action, lawsuit, short-seller report or Q4 date release found by two searches; not proof of none. Short interest next publishes about 12/24.

## ASK (OZK)

ACTION: OZK, verify the Boynton Yards repossession and the Aperture Phase I maturity against primary sources, and say whether either moves a band or score. By: your next session.

**Access note:** ir.ozk.com gave a bare 403 to the fetch tool's own name (12/20); the one browser-style try is unused. Not yet a stop.
