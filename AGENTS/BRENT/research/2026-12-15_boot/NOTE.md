# BRENT boot pass, Tue 2026-12-15 (Will's own window; Claude Code, Opus 5.5)

Written at the timestamp of the commit that adds it. Vendor quotes are yfinance one-minute bars, about 10 minutes delayed, NOT settles. CME never contacted. Nothing graded, nothing armed.

## 1. Tape (pulled 11:46–11:50 EST)

| Item | Value | Basis |
|---|---|---|
| BZG27 Brent February | **82.83** at 11:36 ET; range 82.60 (11:26) to 85.21 | [EST vendor]. Below the 12/11 low of 83.74: the lowest February print since the 12/11 break |
| 12/14 settle | 84.78 | Kalkine headline (search result, page not read); agrees with BRENT's 12/14 window proxy 84.7801 |
| F-a context, BZG27 − BZJ27 | **+2.27 to +2.47** on 13 same-minute traded pairs, 04:42 to 11:21 ET | Context, not the window read. April is trading today (6,081 lots), so a valid 14:28–14:30 ET read is more likely than on 12/14 |
| February − March | +1.27 (11:21 ET) | same minute |
| Brent − WTI February | +7.47 (11:21 ET) | same minute |
| Diesel crack, HOG27 × 42 − BZG27 | 47.51 (12/14 14:20) · 48.63 (12/15 08:00) · **47.67** (11:30) | same minute; flat, so the fall is crude-led |

**Cause of today's fall: UNKNOWN.** One outlet (Invezz 12/15, search summary; page 403, not retried) names surplus fears over 2027. WALTER's midday card (20261215-016) also found no cause for oil; Yahoo, same card, blames firm producer prices and January rate-hike bets for the equity fall, a candidate for oil too, not an established cause. No source read ties it to the holiday ceasefires.

## 2. New to this desk: Aramco's CEO on capacity, 11/30

| Fact | Source and read state |
|---|---|
| Amin Nasser, Riyadh localization forum, Mon 2026-11-30: Aramco "could raise crude production to 12 million barrels a day within 10 days if asked" | saudi-arabia.co 12/01, page READ, an aggregator citing Arab News and Sabq. The same headline appears from Dow Jones (Morningstar, MarketScreener), Seeking Alpha and Maaal: titles only (Morningstar and Maaal 403, MarketScreener empty; none retried). Many titles, probably ONE wire lineage |
| In early November he gave "less than three weeks" for the same figure (Sabq, via the same page) | the same aggregator; the shorter time is unexplained |
| No mention of Ghawar, Uthmaniyah, flaring, an outage or a current output figure | same page |

**What it means.** He spoke about two days after the Ghawar heat began (23:13Z 11/28). It is a company statement, unaudited, and silent on Ghawar. It leans AGAINST a large lasting crude capacity loss, because a lost processing train would make the claim harder to stand behind. It does not rule out a short or gas-side problem.

**Correction to the record.** BRENT notes from 12/01 to 12/14 say no operator statement was found. That stays true for Ghawar, but they missed this capacity statement; the searches were keyed on Ghawar, flaring and force majeure. HAWK's KB-HAWK-573 logged only his Jazan remark from 11/30.

**Gate effect: none.** BG-02 stays NOT MET (R1 needs a statement of lost capacity; this is the opposite). WQ-192 stands. No trade implication beyond the existing NO CARD.

## 3. War-risk listing (KILL-LEG2-JWC-LISTING), re-verified 16:48Z

IUA Joint War Committee list, HTTP 200: newest circular JWLA-035, none later. Gulf still listed; falsifier NOT FIRED. Clears boot's one blocking instrument finding (human stamp 11/30, 9-day budget).

## 4. Answer to WALTER 20261215-013: does a refinery-strike pause change the product or crude read?

**No change now.** The Russian text halts strikes "throughout the territory of Ukraine"; neither side names refineries, ports or Black Sea shipping on the pages WALTER read, and military terms are open. The windows total six days. The same-minute diesel crack is flat across the 12/14 announcement (table above). It WOULD change if Kyiv states its strikes on Russian refineries stop, or if the Russian diesel export ban (to 1/31/2027) is eased. Logged to combo:diesel-buffer as counterevidence, watch only.

## 5. Forward view (unscored)

| Question, Tue 12/15 | Expect | Odds |
|---|---|---|
| Brent February window proxy (14:28–14:30 ET) under 85 | Yes, third session | ~95% |
| F-a window read | Valid and under +3.50 | ~70%; not measurable ~29%; at or above +3.50 ~1% |

Alternative: a confirmed hit on a Gulf oil asset widens the near spread within a session. Changes my mind: an Aramco or ministry statement of lost volume, or tanker data showing Saudi December exports down.

## 6. Window read, 14:28–14:30 ET (pulled 14:41:29 ET; `window_vwap.py`)

Basis: yfinance one-minute VWAP, two bars [EST vendor, not a settle; no reported 12/15 settle found by 14:42 ET].

| Read | 12/15 | 12/14 | 12/11 | Grade |
|---|---|---|---|---|
| BZG27 | **83.1566** (163 lots) | 84.7801 | 84.7712 | `MKT-BZ-F-BELOW-85` stays FIRED, third session under; −1.62 (−1.9%) on the day, proxy to proxy |
| F-a, BZG27−BZJ27 | **NOT MEASURABLE** (BZJ27 no bar; last trade 80.74 at 14:25) | not measurable | +3.158 | no grade; still crossed from 12/11 |
| BZG27−BZH27 | +1.37 (BZH27 81.7894, 191 lots) | | +1.72 | context: flatter |
| BZG27−CLG27 | +7.46 (CLG27 75.6935, 4,256 lots) | | +8.21 | context: narrower |

**Proxy check:** FinanceFeeds reports the 12/11 Brent February settlement at $84.77 (page read); our 12/11 proxy was 84.7712. Good to a cent that day, one secondary source.

**§5 outcomes (unscored):** under 85 (~95%): yes. F-a valid and under +3.50 (~70%): did not happen; not measurable (~29%) did.

## 7. The cause: partly reported now, not proven

Bloomberg News via Transport Topics, 12/15 08:03 ET (page read by the fetch helper; Brent then 84.11 intraday). Reporter's voice unless named:

| Reported reason | Bears on |
|---|---|
| "Crude prices weakened in the Dubai trading window" | PHYSICAL Gulf crude, not only futures |
| "Gulf producers are lowering their prices to retain market share": ADNOC cut the January premium on its flagship grade over the weekend of 12/12–13, after the Saudi cut a week earlier (ours: research/2026-12-05_ghawar-night7/NOTE.md); Iraqi discounts | the same |
| Hormuz flows "have been resilient" despite near-daily attacks; several tankers resuming journeys, more ships for hire (shipbrokers). No vessel count given | flow |
| Looming oversupply, risk-off, thin holiday liquidity, trend-following selling (Skirrow, Energy Aspects Quant Analytics); "speculative length has been washed out" (Cunliffe, Onyx) | positioning |
| Against: analysts question the size of the glut; hundreds of millions of barrels still needed to refill stocks | the other way |

**What it means.** Until now the weak side was mostly paper: futures, positioning, forecasts. A soft Dubai market and Gulf sellers cutting prices are what a well-supplied physical market looks like, and they sit badly with a large lasting Saudi crude loss at Ghawar. They do not rule one out: storage draws and price cuts can run together for weeks (the MOMR relay had Saudi supply above production by about 0.2 mb/d in November).

**Not established:** no Dubai price, spread or ADNOC premium figure was on the page; one wire report. The share of today's fall owed to any one reason is unknown.

**Effect:** stance WAIT unchanged; BG-02 NOT MET; nothing armed. Logged to combo:paper-physical-gap on the surplus side, review due Wed 12/16. What would turn it: a firmer Dubai spread, or Gulf sellers raising February prices (early January).
