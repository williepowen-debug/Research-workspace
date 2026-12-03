# 5A — KRE's 12/18/2026 rebalance: preview, past test, after-check

**Written 2026-12-03 09:24 ET (`date`) by KREW.** PROME packet SET 5 (Will 2026-12-03 09:13 ET). Rules: `../../QUESTIONS.md` § SET 5 — 5A, committed **226920634a at 09:17:55 ET, before any table was built or any return read**. Hashes: `MANIFEST.tsv`.

## Bottom line

- **The trade is small against the names' own volume.** Modelled one-side trade about **$173M** (4.4% of $3.899B net assets, 12/01). The largest single name is **1.2 days** of its 20-session average dollar volume (CARE, a sell); 9 names are at 0.5 days or more.
- **Positioning ahead of the rebalance has shown no edge.** 8 past rebalances (12/2024 to 9/2026): the 10 largest expected buys against the 10 largest expected sells. **PRE** window (5 sessions up to the rebalance close): spread positive 5 of 8, median **+0.05 pp**. **POST** window (5 sessions after): negative 5 of 8, median **−0.27 pp**. Pre-stated reading for both: **TESTED, NO EDGE**. Even the hindsight arm, which knows the actual trades from the filings, shows no consistent spread (PRE median −0.68 pp, POST −0.07 pp, 8 rebalances). So the preview describes the flow; it is not a forecast of prices.
- **Additions and deletions for 12/18: UNKNOWN.** No announcement found on 12/03 (search ~09:20 ET). S&P publishes them in early December (the rule as quoted in SEC index supplements). The past 8 rebalances added 0, 3, 5, 5, 1, 6, 14 and 9 names, per the N-PORT filings.
- **The fund has become much more equally weighted** (descriptive). Its largest holding weighed **4.84% on 9/30/2024 and 1.15% on 9/30/2026**. Names within 10% of the top weight went from 5 to 47 (N-PORT, quarter-ends). In 2024 a handful of liquid banks carried several times the weight of the rest; now 43 of 167 names sit at the uncapped weight in the model.

## The rule, and what is modelled

The primary sources held say only: "modified equal weighted"; a quarterly rebalance on the third Friday of March, June, September and December; a secondary reweighting on the third-to-last business day; membership screens (`../../2026-12-02_fund-index-mechanics/README.md`). S&P's methodology PDF answered **403** to automated access (2026-12-02): a stop, not retried. **WQ-820 A** (Will 2026-12-03 09:32 ET, `PROME/WILL_QUEUE.md` row 820): one plain curl try, 2026-12-03 09:33 ET: **403 again** (S&P's error page, kept as `source/sp_methodology_REFUSED_403_2026-12-03_0933.html`). Full stop; no further tries. A Morgan Stanley index supplement filed with the SEC (4/8/2026, sha256 `f2a8e8d8…`) quotes the screens and the corporate-action treatment, but not the weighting formula.

**Model L (MODELLED, not S&P's formula).** Target weight = min(E, k × the name's 63-session median dollar volume). k is the median weight-to-liquidity ratio of the capped names in the previous quarter-end N-PORT. E is solved so the targets sum to 100%. Expected trade = target − current weight.

| Rebalance | Names tested | Model E | corr(expected, actual) | same sign | PRE spread exp | POST spread exp | PRE actual (hindsight) | POST actual (hindsight) | Adds | Deletes |
|---|---|---|---|---|---|---|---|---|---|---|
| 2024-12-20 | 118 | 9.03% | −0.09 | 64% | +2.07 | +0.78 | +1.21 | +1.16 | 0 | 0 |
| 2025-03-21 | 116 | 6.51% | −0.52 | 55% | −0.38 | −0.44 | −0.88 | +0.21 | 3 | 4 |
| 2025-06-20 | 125 | 4.02% | −0.20 | 68% | +0.08 | −1.41 | −0.57 | −1.55 | 5 | 2 |
| 2025-09-19 | 121 | 2.72% | +0.65 | 80% | −1.15 | +0.10 | −0.85 | +0.02 | 5 | 2 |
| 2025-12-19 | 132 | 2.55% | +0.13 | 62% | +0.63 | +0.42 | +0.69 | −0.17 | 1 | 2 |
| 2026-03-20 | 116 | 2.06% | +0.52 | 69% | −0.05 | −1.03 | −0.94 | −0.35 | 6 | 3 |
| 2026-06-18 | 137 | 1.67% | +0.17 | 65% | +0.02 | −1.19 | +0.20 | −1.71 | 14 | 3 |
| 2026-09-18 | 142 | 1.35% | +0.70 | 76% | +0.13 | −0.10 | −0.79 | +0.47 | 9 | 3 |

Spreads in percentage points, BUY10 mean minus SELL10 mean, unadjusted price returns. Four readings were tested and the two expected-arm readings are graded. Source tables: `past_rebalances.csv`, `past_names.csv`, `past_dropped.csv`; console `OUTPUT.txt`.

**How good is the model?** Under the pre-stated filter: median correlation with the actual trades **0.15**, same sign 66%. The filter drops any name whose shares per fund share moved more than 50% between quarter-ends (78 name-rebalances), and that drops some of the largest genuine rebalance trades as well as mergers. **Sensitivity run (NOT graded, `OUTPUT_sens.txt`, `sens_*.csv`), filter off:** median correlation **0.41**, same sign 73%. In the last four rebalances it was 0.47, 0.93, 0.35 and 0.93: the model fits the current, flatter structure far better than 2024's. The sensitivity's return test is also NO EDGE (PRE 4 of 8, median −0.00 pp; POST 5 of 8 negative, median −0.34 pp).

**Choices and limits**
- **Juneteenth.** 6/19/2026 (a third Friday) was a market holiday. The rebalance day was taken as **6/18**, the last session before it. This is an implementation choice made at run time, not in the rules, and it changes no other date.
- **Survivorship.** Rebalance day = the third Friday's close. The reference date is the last session of the prior month; S&P's own weighting date is not published to us. "Continuing names" are chosen with hindsight: they had to be in both filings, so deleted names are excluded.
- **Names dropped:** 153 name-rebalances in total (`past_dropped.csv`):
  - 78 for the share-change filter;
  - 47 with no vendor prices: 14 acquired banks Yahoo no longer carries (CFB FBMS FFIC FFWM HTBK HTLF IBTX MOFG PFC PPBI SASR SNV STEL VBTX);
  - 23 with a price gap on a needed date;
  - 5 for a split.
- **Ticker mapping.** 22 CUSIPs were mapped to tickers by hand (`cusip_hand_map.csv`); all the rest came from State Street files.
- **The actual trade includes the secondary reweighting.** It is measured from quarter-end N-PORT filings, so it also catches drift corrections and any cap events between quarter-ends.
- **One price vendor (Yahoo).** Returns are unadjusted prices, so a dividend inside a 5-session window lowers that name's return slightly.

## The 12/18/2026 preview (frozen)

`PREVIEW_FROZEN.csv`, committed with this README and **never edited**. It holds every holding (167): weight now, modelled target, expected trade in % of fund, dollars, shares and days of 20-session average dollar volume. Basis:
- holdings: State Street daily file **as of 12/02/2026**;
- liquidity: to the **12/02 close** (Yahoo);
- k and E: fitted on the 9/30/2026 N-PORT, giving **E = 1.112%**, with 43 names at E and 124 liquidity-capped;
- net assets: $3.899B (State Street, 12/01).

| Expected buys | Weight now → target | $M | Shares | Days of volume |
|---|---|---|---|---|
| WAFD | 0.566% → 0.873% | 12.0 | 464,100 | 0.70 |
| PEBO | 0.321 → 0.483 | 6.4 | 174,200 | 0.55 |
| OSBC | 0.336 → 0.502 | 6.5 | 268,800 | 0.48 |
| CFFN | 0.223 → 0.310 | 3.4 | 432,100 | 0.47 |
| FSUN | 0.305 → 0.435 | 5.1 | 137,300 | 0.38 |
| FBK | 0.668 → 0.826 | 6.2 | 120,400 | 0.38 |
| FCF | 0.528 → 0.654 | 4.9 | 248,000 | 0.34 |
| CCB | 0.251 → 0.319 | 2.7 | 72,100 | 0.32 |
| HTH | 0.330 → 0.423 | 3.6 | 103,900 | 0.31 |
| AMAL | 0.270 → 0.328 | 2.3 | 47,400 | 0.30 |

| Expected sells | Weight now → target | $M | Shares | Days of volume |
|---|---|---|---|---|
| CARE | 0.375% → 0.207% | −6.6 | −232,500 | −1.21 |
| CWBC | 0.283 → 0.163 | −4.7 | −195,900 | −0.97 |
| PGC | 0.280 → 0.178 | −4.0 | −92,900 | −0.84 |
| SFST | 0.258 → 0.174 | −3.3 | −57,700 | −0.69 |
| BMRC | 0.140 → 0.107 | −1.3 | −50,600 | −0.54 |
| BFST | 0.263 → 0.197 | −2.6 | −83,600 | −0.53 |
| NIC | 1.160 → 0.890 | −10.5 | −63,400 | −0.51 |
| ORRF | 0.183 → 0.133 | −2.0 | −47,900 | −0.49 |
| CNOB | 0.514 → 0.384 | −5.1 | −168,500 | −0.48 |
| RRBI | 0.299 → 0.222 | −3.0 | −29,400 | −0.47 |

**Not shown by this:** any announced addition or deletion (UNKNOWN), which would be the largest single trades if any are announced. It also does not show S&P's own weights, other funds tracking the same index, or anything about any bank's condition. Descriptive only: no structure, size or rule.

## After-check

Grade against State Street's daily holdings file **dated on or after Wed 2026-12-30**, which follows both the 12/18 rebalance and the 12/29 secondary reweighting, fetched on or after that date.
- **Actual trade per name** = change in shares held per fund share from `PREVIEW_FROZEN.csv`'s `shares_held_asof` (12/02; divide by the fund's 12/02 shares outstanding from the NAV history) to that file.
- **Graded by:** correlation and same-sign share against `exp_pct`; the 5-session PRE (12/11 → 12/18) and POST (12/18 → 12/28) spreads of this preview's BUY10 against SELL10; names added or deleted listed separately.

## Rebuild

From the repository root:
1. `fetch_nport.py`
2. `parse.py`
3. `pull_prices.py` (skips files present)
4. `build.py`, then `build.py --sens`

Run each with `.venv/bin/python -I AGENTS/KREW/collection/rebalance/2026-12-18/<script>`. `build.py` refuses to overwrite `PREVIEW_FROZEN.csv`.
