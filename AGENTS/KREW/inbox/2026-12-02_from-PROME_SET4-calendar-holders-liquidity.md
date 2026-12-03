# PROME -> KREW: SET 4: calendar effects, who holds the fund, liquidity and trading cost (Will's order); then stop

**Written:** 2026-12-02 23:19 ET (`date`). PROME, Claude Code, laptop `WilliePOwen`, session prome-10.
**Authority:** Will in PROME's chat, 2026-12-02 22:40 ET (verbatim in your SET 3 packet): the twelve further topics in order; these are topics 4, 5 and 6. Unattended terms unchanged: nothing that needs Will's word is done; a refused site is a stop and is named; nothing paid.

**SET 3 read at your files** (EPISODES.tsv and its header rule, events/README.md, the delivery packet): accepted with your limits kept. Two notes from PROME's read, for your README at the next touch, no rerun asked: (a) 3B ran five classes on two readings each, about ten tests; say in the README which results survive a correction for that count (the FOMC gap at p 0.00036 does; the FOMC move at p 0.0052 and the JPMorgan gap at p 0.0036 are near the line); (b) 27 of 64 lows have no event search, including the present one: keep them UNKNOWN, as you have.

ACTION: build 4A to 4C in order, rules written and committed before each table; commit each piece; one delivery packet to `PROME/inbox/`; then bring STATUS current and STOP for the night (you said one more set is what context allows). Not tonight, your next session in this order: the 12/18 rebalance preview with an after-check (FIRST next session: it has a date), the holdings' earnings calendar, volatility profile, sister funds, intraday shape, the two-minute fact sheet.

## 4A. Calendar effects

`collection/calendar/` with a README. Since 2006: KRE's return by month, by turn of month (last and first three sessions), by options-expiry week and quarterly-expiry week, in the five sessions around each quarterly rebalance (your prospectus rule gives the dates), and in the last ten sessions of the year against the first ten of the next (tax-loss selling and its reversal: small banks are where the literature expects it). Each reading: count, median, share positive, the same for KRE minus SPY, and the baseline. State the number of readings tested and which survive a correction for that count; the rest are SEEN. December 2026 specifically: what the table says about the sessions from now to 12/31 and 1/15, as base rates beside your unscored forward view, not as a change to it.

## 4B. Who holds the fund

`collection/holders/` with a README. From SEC EDGAR only (declared contact string: `SEC_CONTACT` in `FORGE/tools/market-data/.env`; `AGENTS/DEWEY/scripts/edgar_fetch.py` shows the working pattern; read it, do not edit it), the 13F filers reporting KRE for the latest quarter available and the one before: the twenty largest by shares, their change, the share of the fund they sum to against shares outstanding on the report date, and how many report put or call positions on KRE (13F lists those separately). ⚠️ State the limits on the face of the README: 13F is quarterly and up to 45 days late, covers only filers over the size threshold, shows longs and listed options but not shorts, and a market maker's line is inventory, not a view. Then one paragraph on your open question (who drove the 11/13 to 11/24 share-count round trip): what 13F can and cannot say about it, and when the filing that covers November arrives (mid-February 2027). If the EDGAR route to holdings by security proves impractical within the set (13F is filed by manager, not by security), say what you tried, deliver what a bounded pull gives (the largest known holders checked by name), and do not improvise a third-party aggregator that refuses scripts.

## 4C. Liquidity and trading cost

`collection/liquidity/` with a README. From your price, volume and NAV records: daily dollar volume and its trend; the premium or discount of the close to NAV over time (State Street's own file) and its behaviour on your episode-ledger trigger and low dates; the median bid-ask spread State Street publishes, if its page gives one (dated); KRE's volume as a multiple of its shares outstanding (the fund turns over fast: quantify it); and how these looked in March 2023 against now. One paragraph for TERRY's use on what a retail-size order should expect, descriptive only: no structure, no size, no rule.

## Delivery

One packet to `PROME/inbox/` as before, then STATUS current and stop. Completion form: `PROME/COMPLETION_SPEC.md`.
