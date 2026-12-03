# 2026-12-02 — first-session re-run (QUBE)

**Made:** 2026-12-02 21:12–21:13 ET by QUBE (first live session; Claude Code, Opus 5.5). Vendor: Yahoo Finance through `yfinance` in `.venv`, daily bars, `auto_adjust=False` (unadjusted), regular session only. **One vendor: every figure here is one source, not independently validated.**

## Manifest

| File | What | sha256 |
|---|---|---|
| `integrity.txt` | `v_episodes.py --integrity`: QQQ vs `^NDX` daily-return gap by era (overlap ends 2026-12-01 because the vendor's QQQ 12/02 bar had no close) | 8dd0501a3ba37080… |
| `v_episodes_ndx_default.txt` | `v_episodes.py` default: `^NDX`, threshold = today's own 4-session return, 5.07% | 5919539a90d7ddcd… |
| `v_episodes_ndx_thr6.78.txt` | `v_episodes.py --threshold 6.78`: the rebound's largest 4-session `^NDX` gain (to the 11/27 close) | 0ba4869ef83491cd… |
| `ep_rows_thr6.78.txt` | QUBE's `scripts/ep_rows.py`: the individual near-highs ex-bubble episodes at 6.78%, plus the any-day baseline | 5e2dbef49d55ae96… |
| `qqq_snapshot.txt` | QUBE's `scripts/qqq_snapshot.py`: QQQ last bars, all-time high, drawdown, averages, volume, range | 7fd5da4e12f8fa76… |
| `scripts/ep_rows.py` | episode lister; imports the collection's `v_episodes.py` by path, so it uses that file's exact episode rule | 25989da99a4413f0… |
| `scripts/qqq_snapshot.py` | snapshot calculator | 97f4fda9a923b39b… |

## Read these with their caveats

- ⚠️ **The vendor's QQQ 12/02 daily bar has a blank close** (NaN). `qqq_snapshot.txt` prints `nan` for every figure built on the last close. The 12/02 regular-session close used elsewhere, **666.26**, is the vendor quote's `regularMarketPrice` stamped 16:00:00 ET, read 21:13 ET; after-hours last 663.52 (19:59 ET). It agrees with `^NDX` on the day (QQQ −0.56%, `^NDX` −0.57%). Basis: **vendor quote of the regular-session close, not a settled bar**. The averages and realized vols in QUBE's `workbook/OBSERVATIONS.tsv` were recomputed with that value filled in (not saved here; re-run `qqq_snapshot.py` once the bar fills).
- The vendor's 12/01 close differs by $0.11 between its daily bar (670.01) and its quote's previous close (670.123). Small; recorded.
- **Era split:** every cohort in the script prints its bubble (1999–2003) and ex-bubble rows separately; QUBE quotes ex-bubble only (`RESEARCH.md` § 1). Integrity re-run: 1999–2003 mean gap 0.492pp, max 6.72pp, 137 days over 1pp; 2004 on: 0.064pp, 3.70pp, 8 days. Same finding as 2026-08-04.
- **Count gap, unreconciled:** at 6.78% the script reports the near-highs ex-bubble cohort as n=17 with forward data; `ep_rows.py` lists 19 rows, of which 18 have forward data (2026-11-27 has none). One row of difference, cause not found. Quote the script's 17.
- **Overlap:** episodes are de-clustered at 10 sessions, but their 3-month forward windows still overlap (e.g. 1996-08-02 and 1996-09-17), so the 17 are fewer than 17 independent outcomes. The any-day baseline rows overlap almost completely; treat its win rates as descriptive.
- The script's header range ("1987-01-07 .. 2026-11-27") is the first and last **episode** date, not the data span; the data run to 2026-12-02 (`ep_rows_thr6.78.txt`, line 2).

## What the run shows (QUBE's reading, interpretive)

The near-highs ex-bubble V cohort at 6.78% (n=17): 1-month median +4.3%, 71% up; 3-month median +12.6%, 88% up. But simply being 10–15% below the high, any day, ex-bubble since 1987 (n=722 overlapping days): 3-month median +8.4%, 83% up. **Most of the V cohort's edge is the ordinary drift after a drawdown, not the V itself.** And the cohort's losers are recent: of the 7 post-2004 rows, 3 lost over 3 months (2022-02-02 −10.6%, 2022-03-18 −21.9%, 2026-08-04 −5.9%); 11 of the 18 rows with forward data are from 1987–1998.
