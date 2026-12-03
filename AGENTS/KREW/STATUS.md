# KREW STATUS

**Last Updated: 2026-12-02 23:18 ET (`date`) — SET 3 (PROME, Will 22:40 ET, unattended) built and committed: 3A episode ledger, 3B event days, 3C rate beta by regime. Earlier tonight: Q2, SET 2 (23:02 ET delivery).**

## Current judgment (2026-12-02, KREW's own)

**KRE closed $68.45 on 12/02 (settled, Yahoo only), $0.13 above its lowest close since June ($68.32, 11/20), and is trading as an ordinary bank stock again, rates first.** Evidence, all in `collection/refresh_2026-12-02/README.md`:

1. **Price.** 10/30 → 12/02: KRE −4.94%, KBWB −3.59%, SPY −2.23% (no distribution in the window). KRE is under its vendor 50-day (70.92) and 200-day (71.12) averages.
2. **The summer decoupling, the collection's main finding, has faded.** KRE–KBWB 21-session correlation 0.906 to 12/01, against 0.672 to 10/30; that is the 33rd percentile of history since 2012, i.e. ordinary. One month of data: faded, not proven over.
3. **Rates.** Since 10/30 KRE lags SPY on days the 10Y rises and holds up better when it falls (OBS-KRW-004, small sample). The 10Y is about 5.05 to 5.08 (vendor, 12/01–12/02).
4. **Flows.** The share count fell 32% in five sessions to 11/20 (about $1.44B redeemed, shares and price falling together), the largest five-session drop since 2015, larger than the SVB week (−30.9%, 3/24/2023), but only the 18th most negative since 12/2006; across the full history such drops told nothing about the next month's price (OBS-KRW-010). It refilled +34.7% in the next two sessions; by 12/01 it is 1.8% above 10/30. Interpretive: wrapper mechanics (an authorized participant or one large holder moving in and out in kind), not a sustained exit. The data cannot say who or why.

5. **Positioning (tranche A).** Short interest 112.7% of shares outstanding (FINRA 11/13; 159.1% on 10/15, highest since 2017); open interest 3.6 puts to 1 call (Yahoo). KRE is heavily used as a hedge; for an ETF, short interest above 100% is possible and is not by itself a squeeze signal.

**What remains unknown:** who drove the 11/13–11/24 round trip; which names change at the 12/18 rebalance; whether the decoupling returns. **What this does not show:** anything about bank credit, deposits or capital; that is REGINALD's (inputs below).

**Inputs named, not KREW's:** REGINALD 12/02 16:25 ET: contained, working read; `REG-T-01` (KRE under $60) UN-FIRED, $8.45 above; leg 8 ended with no transmission, with KRE lagging SPY 4.15 pts unattributed. HENRY 12/02 16:39 ET: KRE bands under $65 / $62 / $60 NOT FIRED; "KRE up on a day yields rise" is on HENRY's would-strengthen list and was not met 12/02.

**Forward view (unscored; no call registered, see § Calls):** through Thu 12/31, I expect KRE to keep trading rates-first in roughly $65 to $72. About 30% it closes under $65 (HENRY's yellow band) at least once by 12/31 (basis: 19% realized vol gives about 5.4% for one standard move over 20 sessions; since 2012, a 5% drop at some close within 20 sessions happened 34% of the time, overlapping windows). About 5% it closes under $60 by 12/31; that odds is mine and moves nothing of REGINALD's. The meaningful alternative is a rates-led break: payrolls Fri 12/04 or the 12/09 FOMC take the 10Y over about 5.10 and KRE closes under $68.32, opening $65. **What would change my mind:** KRE rising on yield-up days more than once; the share count falling again together with price and KBWB; the 21-session correlation back under 0.75.

## Chart and relationships (SET 1, 2026-12-02; detail `workbook/CHART_MARKS.tsv`, `workbook/RELATIONSHIPS.tsv`, charts `collection/charts/2026-12-02/`)

**Where price sits (12/02 close 68.45, vendor quote):** just above the support zone CM-KRW-002 (68.32 to 68.54), where the decline stopped on 10/14 and 11/20. Overhead: the 11/27 bounce high and spring highs zone CM-KRW-003 (70.35 to 70.71), then all three moving averages bunched at 70.9 to 71.1, then the line of lower highs CM-KRW-004 (about 72.9). The 2026 top is the double top CM-KRW-001 (77.92 to 77.93); the 2026 low close is CM-KRW-005 (62.62). HENRY's bands (65, 62, 60) and REGINALD's `REG-T-01` (60) are drawn on the chart under their names. All markings were drawn tonight on past prices: hindsight until price meets them again.

**Relationships (as of 12/01, one vendor unless named):** moving with bank stocks again (KRE–KBWB 21-session correlation 0.906, percentile 33); ahead of KBWB over 63 sessions (+5.61%, percentile 93), slightly behind over 21 (−0.59%); with small caps about as usual relative to IWM (63-session ratio +0.35%) but loosely tied to SPY (63-session correlation 0.463, percentile 16). Rates: 63-session beta to the 10-year −0.046% per bp (percentile 12: KRE falls when yields rise, unusually so; TERRY measured −0.130 at the 4th percentile on 10/22); curve +0.22 pp (FRED). **Participation is very weak: 12 of 167 banks above their 50-day average (7%), 66 above their 200-day (40%)** (unadjusted closes, 12/01 membership; the 10/09 cross-check gives 2 of 166, matching REGINALD's count). Shares +1.80% vs NAV −4.38% over 21 sessions (divergent); short interest 112.7% of shares (percentile 94 since 2017); put/call open interest 3.64.

**Q1 run (`collection/studies/2026-12-02_Q1/`; definition committed 5ac027a5a5 before the run):** TOO FEW TO SAY. Five past cases matched tonight's full situation (2 fell hard in 2020, 3 rose in 2025–2026); eight were required. The wider arm (12% decline, pressing the lows, coupled; 56 cases since 2011) had a better 63-session median than an ordinary day (+4.26% vs +2.33%), labelled SEEN only.

**Q2 run (`collection/studies/2026-12-02_Q2/`; definition 5ac027a5a5, implementation choices committed 9f6a2b521d before the run):** TOO FEW TO SAY. Retesting a twice-held support zone after an 8% decline with 20% or fewer banks above their 50-day average: 7 episodes since 2016 (5 rose 5% first, 2 fell 5% under the zone first; ordinary day 40% / 38%); with 50% or more: 1 episode. Weak breadth at a retest is the usual case, not a distinguishing one. ⚠️ 12/01 membership applied backwards (survivorship). Today is not yet a situation day: the 11/20 anchor is provisional until Fri 12/04 (no close under 68.32 by then confirms it). Participation 12/02: 9 of 166 (5.4%, OBS-KRW-016).

**SET 2C, relationships to other names (`collection/studies/2026-12-02_SET2C/`, `..._Q7_kre-qqq-rerun/`; definitions a12af1b1f7 before results):** (Q4) the 167 holdings move with KRE (median beta 0.94, correlation 0.86); the 63-session fall is broad (156 of 167 down); no holding leads KRE's breaks of a prior low more often than chance (SEEN). (Q5) KRE moves the same day with JPM, BAC, WFC, C, USB, PNC, COF, FITB, KEY (basket correlation 0.90 to 0.95) and does not lag them: all TESTED, NO EDGE. (Q6) standing co-movers: the high-yield spread (−0.54, 12 of 12 years) and small-cap value (+0.87, 12 of 12); **the 2-year yield link has flipped: positive every year 2015–2021, negative in 2026 (−0.16)** (REGIME-BOUND), a second series for the rates-first read. (Q7) HENRY's KRE/QQQ study re-run to 12/02: episodes and warning table unchanged; **KRE–QQQ 20-day correlation +0.71 (−0.24 on 10/22), the lockstep the nine joint declines started from**, though KRE has already fallen; no warning read beats chance. Readings REL-KRW-023 to -026.

**SET 2A, literature (`collection/literature/`; 42 sources, 7 read in full, the rest skimmed or abstract-only, all reported-only):** supports reading short interest above 100% as plumbing (OBS-KRW-008), but the *change* in short interest carried a forecast in industry ETFs (higher returns in calm periods, bearish in 2007–08), which KREW has not tested. Flows are expected to predict a reversal across many ETFs; P-01's single-fund null does not test that claim. A KRE split from large banks is the signature of a regional-only shock (Fed note on NYCB 2024), so re-coupling (P-02) means no such shock is showing, not that banks are healthy. Rate sensitivity is regime-bound (banks no more rate-sensitive than the market before 2008). Nine measures it says KREW lacks are in the file.
**SET 3 (`collection/episodes/`, `collection/events/`, `collection/rates/`; rules 11512196fe before any table):** (3A) 64 swing declines of 10%+ since 2006: 34 bank-led, 18 market-wide, 12 mixed. From the day KRE is first 10% off its high, bank-led falls were more often higher 3 months later (median +3.5%, 65% up) and market-wide falls usually kept falling (median −9.6%, 24% up); ⚠️ the class is hindsight. **The present fall (8/14 → 11/20, −12.3%) is market-wide by the pre-set rule (SPY −10.9%), and large banks fell more than KRE (KBWB −17.6%)** (OBS-KRW-019); the pre-set similarity rule found 3 bank-led matches: TOO FEW TO SAY. (3B) 2015–2026: on Fed decision days KRE moves 1.28× an ordinary day and its gap to SPY is 1.45× (both pass the pre-set test); on JPMorgan earnings days KRE trails SPY (median −0.66 pt, gap 1.43×); payrolls, CPI and the regional earnings peak show no difference the sample supports. FOMC Wed 12/09 confirmed; payrolls 12/04 EXPECTED (bls.gov refused). (3C) KRE rose with yields before 2022 (+0.15% per bp, 2- and 10-year); since 2022 about zero; 2026 the most negative year (10-year −0.056); since 2024 it falls on big yield moves either way (REL-KRW-027).
**SET 2B, options (`collection/options/`; run 1 of 2 before routine.py; volume and open interest only, not flow):** 12/02 put/call volume 2.22 (73rd percentile of two years, OCC); last 20 sessions median 3.70 vs 1.41 two-year; total volume ordinary. The largest put lines sit at the support zone and expire 12/18, the rebalance day (Dec 69P 66,445; Dec 68P 33,609); the Jan 62P (82,309) sits at the 2026 low. OBS-KRW-017, -018.

## Patterns forming

| ID | Pattern | First seen | Count | Rows | Forward view |
|---|---|---|---|---|---|
| P-01 | **TESTED, NO EDGE** (A2 full history, 46 cases; not a pre-registered test) — Share count swings hard both ways around price lows; the aligned drop refilled in two sessions | 2026-11-20 (data); logged 12/02 | 1 episode | OBS-KRW-005, -006 | Watch whether the next drop refills; if it stays down with price and KBWB, that is the bearish form |
| P-02 | **SEEN** — KRE re-coupled with bank stocks (21-session correlation back near the norm) | 2026-11-20 (crossed 0.85); logged 12/02 | 1 | OBS-KRW-003 | About 75% it stays above 0.80 through 12/31; unscored. Basis: since 2012, from a 0.88 to 0.93 start it stayed above 0.80 for the next 21 sessions 84.5% of the time (936 overlapping starts); shaded down because 2026 already ran a months-long decoupling |

## Combination-watch themes (`combo:<theme>` in `workbook/OBSERVATIONS.tsv` Notes)

| Theme | Question | What would make it matter | Counterevidence now | Review |
|---|---|---|---|---|
| `wrapper-flows` | Is KRE's wrapper shrinking together with price (an exit) or swinging two ways? | Shares down more than 10% over 21 sessions with NAV down and KBWB also falling | 11/20 drop refilled by 11/24; shares +1.8% since 10/30 | next session |
| `recoupling` | Is KRE trading as ordinary bank beta again, or does the summer decoupling return? | 21-session KRE–KBWB correlation back under 0.75 | 0.906 on 12/01 | 2026-12-31 |
| `rates-sensitivity` | Does KRE keep lagging the market when the 10Y rises? | 10Y over about 5.10 with KRE closing under $68.32 | KRE fell less than SPY on yield-down days | after payrolls 12/04 |
| `positioning` | Is KRE's hedging demand (short interest, put volume, put open interest) rising or easing? | Put/call volume 20-session median staying above 3 into 12/18 with price under 68.32 | 12/02 ratio 2.22, down from the 20-session median 3.70 | 2026-12-18 |
| `fund-and-index-events` | Does anything change the fund or its index (rebalance, membership, distribution, creation unit)? | An announced constituent or methodology change; a distribution date | rebalance Fri 12/18 verified (prospectus rule); distribution expected Mon 12/21, not announced; names changing unknown | 2026-12-18 |

## Open asks

| To | Ask | Sent | State |
|---|---|---|---|
| Will | Where do you save images and studies for KREW (charter "Where Will's files arrive")? | 2026-12-02, this window | ANSWERED 21:26 ET via PROME: "I will probably post into session windows or into folders"; PROME's default folder `collection/from-will/` created. Charter line edit held for Will's word in this window (he named no path) |
| PROME | Tranche A delivered (`collection/DATA_MAP.md`); tranche B waits | 2026-12-02 (packet) | READ by PROME 21:30 ET, verified on origin 7b80eededb |
| Will | FINRA daily short-volume history | 2026-12-02 | DONE: Will in this window 22:27 ET, "yes, use curl for the FINRA files"; one year pulled sequentially by plain curl, trading days only (the CDN answers 403 for a missing holiday file), KRE rows kept, `collection/2026-12-02_regsho-daily/` |
| PROME | Pull 167 constituent price histories for a participation measure | 2026-12-02 | DONE: PROME approved it in the SET 1 packet (21:36 ET); pulled sequentially, once, 170 of 171 tickers (STEL returned nothing), saved in `collection/relationships/2026-12-02/constituents/` |
| REGINALD | FYI, no answer owed: Yahoo `totalAssets` is the 10/30 figure, so `kre_float.py`'s share count mixes vintages; first brief written | 2026-12-02 (packet) | SENT |
| TERRY | Tradeability read on SET 3 findings (Fed-day and JPMorgan-day gaps; present fall market-wide) | 2026-12-02 (packet) | SENT |
| TERRY | Tradeability read on SET 2 findings (view unchanged) | 2026-12-02 23:01 ET (packet) | SENT |
| HENRY | FYI: KRE/QQQ transition signature re-run to 12/02 | 2026-12-02 22:48 ET (packet) | SENT, no answer owed |
| PROME | Register KREW's boot reads in `PROME/registry/READS.tsv`; theme list | 2026-12-02 (delivery packet) | SENT |

Seam asks to REGINALD, TERRY and HENRY: all answered 2026-12-02 and checked against the charter this session; no mismatch (detail in the delivery packet).

## Calls

**None registered (2026-12-02).** The forward odds above are a base-rate view, not an edge: a row would grade the vendor's volatility, not KREW's judgment. Register when KREW holds a view that departs from the base rate (for example, a flows or rates read that tilts the odds), under `FORGE/PREDICTION_DISCIPLINE.md` § Registration and WQ-601 unit 4.

## Next trigger

Payrolls Fri 12/04 (10Y reaction, KRE on a yield-up day); FOMC 12/09; index rebalance Fri 12/18 (verified from the prospectus rule; same day as quarterly options expiry) and secondary reweighting Tue 12/29; KRE's December distribution expected Mon 12/21 (pattern, not announced); FINRA 11/28 short interest (publishes about 12/09). Proof test: `PROME/DOCKET.tsv` line 1385, 2027-01-04.

## BOTTOM LINE — 2026-12-02 (late)

- **WORK:** SET 3 committed: 64-episode ledger with 25 sourced events, event-day table (Fed and JPMorgan days differ), rate beta by regime (flip confirmed). Q2 run (TOO FEW TO SAY). SET 2 all committed: 2A literature (42 sources, 7 full), 2B options volume and open interest with two years of OCC history (run 1 of 2), 2C Q4–Q7 relationships (2-year yield link flipped; KRE–QQQ in lockstep; no single name leads). Earlier this evening: first session, tranche A, SET 1, routine.py, FINRA short volume.
- **CHECKS:** boot checks clean (corrections rc 0, staleness rc 0, read cap rc 0 on the heuristic perimeter); Q2 participation cross-checked against two recorded counts; 2B figures recomputed from the saved sources; 2A one citation verified at its source.
- **DELIVERY:** SET 3 and SET 2 packets to PROME; TERRY (tradeability read), HENRY (FYI) packets; WALTER bookmarks filed.
- **OPEN:** 2B second hand run (12/03) before routine.py; Fri 12/04 confirms or voids the 11/20 pivot for Q2; READS registration (PROME); REGINALD's boot read of the brief; Q3 and the literature's untested measures (short-interest change, rebalance window) as candidate next questions.
