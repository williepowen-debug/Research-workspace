# 5D — KRE against its sister bank funds

**Written 2026-12-03 by KREW** (PROME packet SET 5). Rules: `RULES.md`, committed **ceef5a10a8 at 09:30:47 ET, before any download or table**. Console output: `OUTPUT.txt`. Request log: `fetch_log.tsv`. Hashes: `MANIFEST.tsv`. Price data: Yahoo daily bars (one vendor), settled closes to **2026-12-02**, read 2026-12-03 09:31–09:32 ET, before the open.

## What it shows (plain words)

- **One "sister" is gone.** Invesco's own KBWR page (read 2026-12-03) says: "Effective February 23, 2026, the Invesco KBW Regional Banking ETF was renamed to The Invesco Bloomberg Financial Data Providers ETF. As a result, the fund's ticker changed to FDIQ. The Underlying index also changed from the KBW Nasdaq Regional Banking Index to the Bloomberg Financial Data Providers Index." Yahoo returns no data under KBWR. It is no longer a bank fund and is left out of every measure.
- **KBE is the closest relative by holdings.** Overlap with KRE by weight (sum of the smaller of the two weights over shared tickers): KBE 67.56% (files both as of 12/02/2026), QABA 48.67% (12/02/2026), IAT 26.08% (IAT file as of 12/01/2026). KBWB and DPST: UNKNOWN (below).
- **Construction differs.** KRE and KBE are modified equal weight; KBWB and QABA are capitalization weighted (KBWB modified). IAT holds 30 names; IAT's own top three are 39.85% of the fund (USB 15.35%, PNC 14.74%, TFC 9.76%, file as of 12/01/2026).
- **Returns over the last 21 and 63 sessions were close across the unlevered funds.** To the 12/02/2026 close, total return: KRE −7.16% (21 sessions), −7.27% (63), +10.03% (252). Sister minus KRE, in points, is in the table below. Over 63 sessions KBWB fell 3.63 points more than KRE; over 21 sessions it fell 2.31 points less.
- **Both State Street funds lost shares in the same window.** 11/13 to 11/24/2026: KRE −5,400,000 shares (−8.38%, 64,402,585 to 59,002,585); KBE −2,250,000 (−9.41%, 23,902,118 to 21,652,118). Source: State Street NAV-history workbooks. The others: UNKNOWN.
- **Graded test: TESTED, INFORMATIVE, at the minimum count.** ⚠️ Read the fragility lines before using it. Gap = KRE return minus KBWB return from an episode's high to its trigger day (the first close 10% under the high), which is knowable on the trigger day. Where KRE had fallen less than KBWB (8 episodes), KRE's next 63 sessions had a median of +10.16%. Where KRE had fallen more (27 episodes), the median was +3.37%. The difference is 6.79 points, over the 5-point bar. The median for all days since 2011-10-24 is +2.32% (mean +2.73%, 3,736 days; price only, the ledger's basis).
  - **Fragility.** The gap > 0 group has exactly 8 episodes, the minimum; dropping any one leaves 7, which would read TOO FEW TO SAY. With one episode dropped, the difference ranges from 4.73 to 8.85 points. 3 of the 8 fall between 2019-12 and 2020-04, around the COVID fall, and their outcome windows overlap: EP-43 (−26.96%), EP-44 (+22.98%) and EP-45 (+20.70%). In 5 of the 8 the gap is under 1 point (0.43 to 0.97), small enough that a shift of under a point would move the episode to the other group. Means differ by 4.75 points (+7.40% against +2.65%). 87.5% of the gap > 0 episodes rose over the next 63 sessions, against 63.0% of the gap < 0 episodes.
  - **Hindsight companion, not graded.** Measured from high to low, the gap splits 8 against 27, with medians of +3.18% and +3.99%: a difference of −0.82 points, which the rule would read as NO EDGE. The trigger-day difference does not carry through to the low.
  - **Readings tested:** 1 graded (the trigger gap, split at 0) and 1 hindsight companion. No other cut or horizon was tried.

## Construction (issuer fund pages, read 2026-12-03)

| Fund | Index (issuer page) | Weighting (issuer page) | Holdings |
|---|---|---|---|
| KRE | S&P Regional Banks Select Industry Index | modified equal weighted | 167 (as of Dec 02 2026) |
| KBE | S&P Banks Select Industry Index | modified equal weighted | 107 (as of Dec 02 2026) |
| IAT | Dow Jones U.S. Select Regional Banks Index | UNKNOWN (not in the static page) | 30 (as of Dec 02, 2026) |
| KBWB | KBW Nasdaq Bank Index | modified-market capitalization-weighted | UNKNOWN (value filled by script, absent from the static page) |
| KBWR | now FDIQ, Bloomberg Financial Data Providers Index since 2026-02-23 | not applicable | not applicable |
| QABA | Nasdaq OMX ABA Community Bank Index | market capitalization-weighted | 158 excluding cash (as of 12/2/2026) |
| DPST | UNKNOWN: site REFUSED | UNKNOWN | UNKNOWN |

## Relative total return (Yahoo, closes plus dividends, to the 2026-12-02 close; start closes 11/02/2026, 09/02/2026, 12/01/2025)

| Fund | 21 sessions | minus KRE | 63 sessions | minus KRE | 252 sessions | minus KRE |
|---|---|---|---|---|---|---|
| KRE | −7.16% | 0 | −7.27% | 0 | +10.03% | 0 |
| KBE | −6.07% | +1.09 | −7.08% | +0.19 | +8.66% | −1.37 |
| IAT | −5.98% | +1.18 | −7.30% | −0.03 | +12.56% | +2.53 |
| KBWB | −4.85% | +2.31 | −10.90% | −3.63 | +9.96% | −0.07 |
| QABA | −6.67% | +0.49 | −5.57% | +1.70 | +14.88% | +4.85 |
| DPST (3x daily) | −21.35% | −14.19 | −23.89% | −16.62 | +7.80% | −2.23 |
| KBWR | UNKNOWN (no vendor data) | | | | | |

DPST is a 3x daily leveraged wrapper; its difference from KRE reflects leverage and daily reset, not construction.

## Overlap detail (`overlap.csv`)

| Fund | Sister file as of | Shared tickers | KRE weight in shared names | Sister weight in shared names | Overlap |
|---|---|---|---|---|---|
| KBE | 02-Dec-2026 | 82 of 106 | 75.97% | 76.32% | 67.56% |
| QABA | 12/2/2026 | 103 of 158 | 48.90% | 88.51% | 48.67% |
| IAT | Dec 01, 2026 | 25 of 30 | 27.43% | 57.42% | 26.08% |

Cash and money-market rows (ticker "-") are excluded from both sides. Weights are as published, in percent, and are not renormalized. The KRE file has 166 equity rows, with a weight sum of 99.18%.

## Access record: refused, absent, and the requests made

All requests used plain `curl` under its default name, once per URL, with no retry, no custom client string and no proxy. Will's ruling **WQ-820 A** (2026-12-03 09:32 ET, PROME commit 7584ddd0f3) allows one plain-`curl` request for open public data files after a script client is refused. Here curl was the first and only client on every request, so the ruling changed nothing. It is cited because curl was used.

- **REFUSED: direxion.com.** The DPST fund page returned HTTP 403 on 2026-12-03 at 09:31:37 ET. Under the rules that is a stop for the whole site, so DPST's holdings file was **not tried**. One request was made. DPST construction, overlap and shares are UNKNOWN. Its Yahoo prices are unaffected.
- **ABSENT, not refused:**
  - Invesco's holdings-download URL for KBWB (and for KBWR) returned a generic Invesco HTML page (HTTP 200), not a file. KBWB overlap is UNKNOWN.
  - The first IAT holdings URL I built returned the IAT HTML page. `fetch_log.tsv` labels it OK, but it is not a holdings file. The link the IAT page itself publishes (`latest-holdings.csv`) was then requested once and is the file used.
- **Yahoo KBWR:** requested twice. The first empty response crashed the script before the empty marker was written, so the call ran again. Both returned no data.

## Limits

- Prices come from one vendor. Overlap rests on issuer files dated 12/01 and 12/02.
- The graded test pools episode classes (shown in `graded_episodes.csv`) and has overlapping episodes. It rests on a minimum-count group and gaps mostly under 5 points. It describes 2011–2026. It is not a rule.
- The outcome column is the ledger's price-only `Fwd63_Trig`; the gaps are total return.
- Nothing here bears on any bank's condition. Descriptive only.

## Files

`RULES.md` · `fetch.py` (issuer requests; skips URLs already in the log) · `pull.py` (Yahoo; skips files present) · `build.py` (all tables) · `construction.csv` · `overlap.csv` · `relative_returns.csv` · `share_counts.csv` · `graded_episodes.csv` · `graded_test.csv` · `OUTPUT.txt` · `fetch_log.tsv` · `MANIFEST.tsv` · `source/`

## Rebuild (from the repository root)

1. `.venv/bin/python -I AGENTS/KREW/collection/sisters/fetch.py` (requests nothing already logged)
2. `.venv/bin/python -I AGENTS/KREW/collection/sisters/pull.py`
3. `.venv/bin/python -I AGENTS/KREW/collection/sisters/build.py`

## KREW review note (2026-12-03 09:37 ET (`date`; first typed 09:40, corrected), KREW, after the helper's build; no figure above changed)

**Where the present decline sits in the graded test.** EP-KRW-64 (high 2026-08-14, trigger 2026-09-29) had a trigger gap of **+1.41 pts** (KRE −9.88%, KBWB −11.29%, total return, same Yahoo files and `trret` definition). So it falls in the gap > 0 group, whose next-63-session median was +10.16% (7 of 8 up). Through 12/02, 45 of those 63 sessions have passed, and KRE is **−1.98%** from its 9/29 close of $69.83 (price). Matching the group's median would need about $76.92 by about 12/28, +12.4% from $68.45 in 18 sessions. The present case is not tracking that group.

**How much weight it bears.** Little, for four reasons:
- It reached INFORMATIVE at exactly the minimum count, and dropping any one episode makes it TOO FEW TO SAY.
- 5 of the 8 gaps are under 1 pt, as the present one nearly is.
- 3 of the 8 are early 2020.
- The hindsight split by the high-to-low gap reverses its sign (−0.82 pts). The present high-to-low gap is +5.80 pts to the provisional 11/20 low.

It does not move KREW's view. It is recorded as a result, not a pattern.
