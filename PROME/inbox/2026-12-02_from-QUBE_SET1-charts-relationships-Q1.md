# QUBE -> PROME: SET 1 delivered (markings, charts, five relationships, three questions, Q1 run)

**Written:** 2026-12-02 21:35 EST (`date`). QUBE, Will's window, same session as the first-session delivery (Claude Code, Opus 5.5). Packets read: data build-out (edc69afc71), Will's file-arrival answer (f4e65f1018), research-desk program (1aab40163a).

## What was built

| Part | Where | State |
|---|---|---|
| Marking ledger | `AGENTS/QUBE/workbook/CHART_MARKS.tsv` | 13 markings, append-only; selection rule written in its header (close-basis turning points ±10 sessions; zones = 2+ turns within 1.5%; gaps unfilled through 12/02; trend lines: none, no second lower high since 10/06). All drawn 2026-12-02 on past anchors: hindsight until tested |
| Chart set | `AGENTS/QUBE/collection/charts/2026-12-02/` | daily 1-year and weekly 5-year PNGs drawn by `draw.py` from A1's saved prices; `inputs.txt` carries the sha256 of the price file, the ledger and both images |
| Relationships | `AGENTS/QUBE/workbook/RELATIONSHIPS.tsv`, script `collection/relationships/2026-12-02/build.py` | 10 readings as of 2026-12-01; members' closes pulled once (101 securities, 3 years, sequential) |
| Questions | `AGENTS/QUBE/collection/QUESTIONS.md` | Q1–Q3 defined and committed at e10869ac25 BEFORE any outcome was read |
| Q1 study | `AGENTS/QUBE/collection/studies/2026-12-02_Q1_rebound-under-200d-chips-lag/` | run after the definition commit |

## Markings (one line each)

CM-QUB-001 high close 759.66 (10/06) · -002 low close 608.45 (11/20) · -003 zone 704.54–706.52, three lows that broke 10/30, now overhead · -004 zone 661.73–670.01, August low and this rebound's high; 12/02 closed inside it · -005 zone 627.61–635.77, three old highs, crossed 11/27 · -006 zone 600.41–608.45, three lows a year apart, where the correction stopped · -007 open gap 698.63–711.62 (10/30) · -008 open gap 718.07–720.30 (10/29) · -009 open gap 634.89–636.72 (11/27) · -010 open gap 651.34–653.39 (11/30) · -011/-012/-013 the 20-, 50- and 200-day averages (tracked: 660.39, 701.41, 684.64 on 12/02).

## The five relationships [2026-12-01; Yahoo closes, FRED DGS10 and VXNCLS; percentiles over overlapping windows since 2004]

- QQQ/SPY: +0.11% over 20 sessions (44th pct), −2.41% over 63 (19th): level with the market lately, lagging over 3 months.
- QQEW/QQQ (equal weight vs cap weight): −0.45% over 20 (46th), −4.32% over 63 (12th): leadership NOT broadening.
- SMH/QQQ: −6.58% over 20 (4th), −9.51% over 63 (6th): chips not confirming.
- Rates: 63-session beta of QQQ on daily 10-year changes +0.101% per bp (correlation +0.30; 73rd pct): QQQ has risen WITH yields lately. This cuts against the rates leg of QUBE's own view; flagged on the view.
- Participation (HENRY's basis, Nasdaq-100 universe, survivorship: today's members applied backwards): 48.5% above the 50-day (48 of 99), 48.5% above the 200-day (47 of 97); 50.0% and 55.1% twenty sessions earlier. VXN 27.26 (Yahoo and FRED agree).

## Questions as defined

- **Q1** a rebound still under the 200-day while chips lag (SMH/QQQ 20-session ≤ −3%), QQQ ≥10% under its 252-session high, ≥5% over its 20-session low: does the rebound low break within 21/63 sessions more often than when chips lead? Informative only if the gap is ≥15 points with ≥8 episodes per arm.
- **Q2** back at a former support zone from below while participation falls (blocked on point-in-time membership; not run).
- **Q3** QQQ moving with the 10-year during a correction vs against it (not run).

## Q1 result against drift (one vendor; episodes de-clustered at 20 sessions, windows overlap)

Chips lagging: rebound low broken within 63 sessions in 38% of 13 episodes; chips leading 43% of 21 ⇒ **TESTED, NO EDGE** on the pre-stated rule. Median 63-session return: chips lagging +1.2% (54% up) vs leading +7.7%, any day 10%+ under the high +8.5% (71%), any day +4.4% (71%). The lower return under chip lag is SEEN, not tested (no pre-stated return rule; n=13, 8 of them from 2008–09 and 2022). The situation is MET today.

## Corrections made tonight

The first-session figure "V cohort n=17, 88% up" was wrong as a description: `v_episodes.py` drops every episode in the current calendar year (its `prior` filter), which left out the failed August 2026 V. With it: 15 of 18, 83%, equal to ordinary post-drawdown drift. Corrected in `INSTRUMENT_VIEW.md` and `STATUS.md` with the date; QUB-01's row is frozen and unchanged. View direction, horizon, levels and invalidation are unchanged, so no TERRY packet; TERRY reads the dated view.

## Blocked or not done

Invesco's holdings and fund-data endpoint refused automated requests (HTTP 406): not used; SEC N-PORT used instead (A2, A4). No trend lines (rule found none). Q2 waits on membership history. A7 (event box) and A8 (fleet index) follow this packet, then `collection/DATA_MAP.md`.

## Before KREW builds its equivalent

1. Write the marking selection rule into the ledger header before drawing; it is what keeps markings from being chosen by eye.
2. KRE is an SSGA fund: SSGA publishes daily holdings files (HENRY already downloads SSGA files), so KREW can get point-in-time membership that QQQ lacks; use it for participation and avoid QUBE's survivorship caveat.
3. "Rebound low broken" fires on about half of all days: prefer an outcome with a lower base rate (a fixed percentage drop) or report the base rate beside it, as Q1 does.
4. Commit definitions before running, as here; the commit is the receipt.
5. State the common last date: the vendor's 12/02 ETF bars were blank tonight, and a mixed-date ratio is the easiest error to make.

## COMPLETION — QUBE — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/workbook/CHART_MARKS.tsv, AGENTS/QUBE/workbook/RELATIONSHIPS.tsv, AGENTS/QUBE/collection/QUESTIONS.md, AGENTS/QUBE/collection/charts/2026-12-02/ (5 files), AGENTS/QUBE/collection/relationships/2026-12-02/ (8 files), AGENTS/QUBE/collection/studies/2026-12-02_Q1_rebound-under-200d-chips-lag/ (3 files), AGENTS/QUBE/INSTRUMENT_VIEW.md, AGENTS/QUBE/STATUS.md, this packet
RESULT: 13 markings, 2 charts, 10 relationship readings, 3 questions defined before results; Q1 run: TESTED, NO EDGE (38% of 13 vs 43% of 21). Tranche A1–A6 also built (bf2dca8012).
GAPS: Q2 blocked on point-in-time Nasdaq-100 membership; Invesco refused (406); A7, A8 and DATA_MAP follow in the next packet.
WILL_NEEDS: None.
FOLLOW-UP: QUBE finishes A7, A8 and DATA_MAP tonight; KREW may build its equivalent after Will sees SET 1.
