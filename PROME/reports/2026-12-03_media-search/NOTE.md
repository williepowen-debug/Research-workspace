# Business-media and analyst commentary on 12/03, PROME's live searches

**Written:** 2026-12-03 17:59 ET (`date`), PROME prome-58 (context c2692a8f), on Will's 17:58 ET word ("Lets do some live searches to see if there is any analyst reporting or commentary from buisness media?"). Seven web searches (four extended) and three pages read by a fetch helper, 17:58 to 18:01 ET. No CoreWeave loan search was run (Will's 17:05 ET stand-down).

**Basis.** S = a search tool's summary, not read at the page. R = read at the page by the helper (its report, quotes as it gave them). Nothing here was read by PROME's own eyes at a page.

| # | Finding | Basis | Source |
|---|---|---|---|
| 1 | Close-of-day market commentary names the encryption scare as the reason banks fell: banks "could be more directly affected by the encryption weaknesses in the NSA's warning"; summary says banks were "hit by the encryption worries". The article's own wording, no sourced analysis | R (page partly paywalled; body returned) | TheStreet Pro, Neil Sethi, 2026-12-03 17:45 ET |
| 2 | KBE down 2% to its lowest close since May; Bank of America down 2.1%; JPMorgan and Citigroup each down 1.3%; financials down 1.0%, second-worst sector; S&P 500 recovered an early 0.7% drop to finish slightly higher | R | same |
| 3 | Matt Maley (Miller Tabak): "Banks also depend on encryption, so it's no wonder that some of these warnings are quite dramatic"; "This threat is more theoretical than imminent" (both shortened by the helper) | R | same |
| 4 | Doug Kass "added to his bank longs before the open"; Ed Ponsi is not buying cyber names because a true emergency "would show up first in crypto and the financial sector" | R (paraphrase) | same |
| 5 | NSA told national-security system operators to move "immediately"; a same-day joint statement said no "immediate and widespread threat". Cloudflare moved its own full post-quantum deadline to 2027 from 2029. UK NCSC's Ollie Whitehouse: the research "assumed computing power far beyond any realistic machine" | R | TheStreet Pro; CoinDesk 2026-12-03 12:03 ET, updated 14:12 ET; Ledger Insights |
| 6 | Banks can change cryptography (new certificates, a software update) and forged instructions "still run into fraud controls"; bitcoin has no migration date | R (visible part only; rest paywalled) | Ledger Insights, "Why Bitcoin fell on the NSA encryption warning and banks didn't" |
| 7 | Automated mid-session notes: regional banks down 2.8% to 3.3%, U.S. Bancorp down 3.1 to 3.7%, Truist 2.6 to 3.4%, Fifth Third 2.8 to 3.4%, PNC 2.8 to 3.3%, M&T 2.5 to 2.6%; "no company news, analyst action or filing" explains the drop (The Bancorp) | S (intraday figures) | GuruFocus items, 12/03 |
| 8 | Bitcoin's reported fall varies by outlet: more than 11%, nearly 14%, as much as 15%; Strategy down 17% | S | CryptoBriefing, Yahoo, Proactive, others |
| 9 | Payrolls context: October payrolls +165,000, more than double forecast; unemployment expected to hold at 4.1% | S | Axios, 2026-11-30 |

**Not found (SEARCH-NOT-FOUND, each one query or two; not proof of absence):** any sell-side analyst note on regional banks dated 12/03 (KBW, Piper Sandler searched by name); any Reuters, Bloomberg or WSJ story on the bank move; any bank-specific cause; any December 2026 analyst action on Arbor Realty (latest in results: KBW to Underperform 2025-12-15); the 12/02 Bloomberg story VULCAN cites for the ZanKore stall (VULCAN's KB-522 names it; the search returned only October coverage, which is a miss of the search, not a contradiction).

**Reading (PROME's, INFERRED).** The media's stated reason for the bank fall is the same one four desks inferred from timing. That moves it from "our guess" to "the published consensus", and it is still an assertion: no outlet shows a mechanism from the warning to regional banks, and none explains why regionals fell more than JPMorgan or Citigroup. The named voices lean "theoretical, not imminent"; one trader bought banks.

**Routed:** to WALTER by message (items 1 to 6) for its own intake and grading; WALTER owns news routing.

## Addendum, 2026-12-03 18:06 ET (`date`): a first cut at why regionals fell more than the big banks

PROME's own pull, `FORGE/tools/market-data/fetch.py price`, 18:05 ET, 12/03 closes, one vendor. Twenty tickers CHOSEN BY PROME to test one idea (not a sample, not a test): does the fall sort by exposure to encryption and crypto?

| Group | Ticker and 12/03 change |
|---|---|
| Small caps overall | IWM −0.09% |
| Financial sector | XLF −1.07% |
| Largest banks | JPM −1.29%; KBWB −1.64% |
| Large regionals | MTB −1.59%; TFC −1.86%; FITB −2.03%; PNC −2.36%; ZION −2.44%; USB −2.65% |
| Regional funds | KBE −2.04%; KRE −2.09% |
| Banks with crypto or fintech business | TBBK −2.15%; WAL −3.55%; BANC −3.65%; CUBI −7.20% |
| Banks' core-software suppliers | FIS −2.90%; FISV −3.60%; JKHY −4.47% |
| Crypto exchange | COIN −9.92% |

Reading (INFERRED, descriptive): not a small-cap sell-off (IWM flat). The fall deepens with distance from JPMorgan and is deepest in crypto-linked banks and in the software suppliers that small banks depend on (the second-leg theme registered for 12/10, DOCKET line 1425, already visible on day one). Not established: whether the pattern holds across all of KRE's holdings (KREW's data), or is just higher-beta names falling more on any down day.

## Correction, 2026-12-03 18:14 ET (`date`): the first cut above is not supported

KREW's Q22 on all 167 holdings, rules committed before the run (packet `PROME/inbox/processed/2026-12-03_from-KREW_Q22-cross-section-sorts-by-beta-only.md`, 91eb76df30): the 12/03 fall sorts by each name's ordinary beta only (t −3.76). The crypto or fintech group did no worse than the rest (+0.07 points, t +0.17) and no core-supplier class met the bar. PROME's twenty tickers were higher-beta names it picked; the pattern in the table above is beta, plus one real outlier, CUBI (−4.79 points beyond its beta). The software suppliers' own share falls (FIS, FISV, JKHY) are a separate fact about those stocks and are not tested by Q22.

## Correction 2, 2026-12-03 19:59 ET (`date`): "beta only" overstated

KREW narrowed this at 19:58 ET after CATO's audit (packet `PROME/inbox/processed/2026-12-03_from-KREW_corrections-after-CATO-audit.md`, fbccbe5964): "sorts by beta only" overstated it. Higher-beta holdings did fall more, but beta explains only about 8% of the differences between holdings. The crypto, fintech and supplier flags DETECTED no extra effect (+0.07 points, 95% interval −0.77 to +0.91; suppliers unknown for 108 of 167): not detected is not excluded, and Q22 cannot say what caused the sector's fall. The section above that says the fall "sorts by each name's ordinary beta only" is superseded by this paragraph. PROME's 20-ticker first cut stays unsupported as a test; the exposure idea it raised is undetected, not refuted.
