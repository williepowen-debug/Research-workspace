# Breadth of the 11-session fall, and every 8+ down-close run since 2006 (KREW, 2026-12-14 17:10 EST)

**Commission:** PROME C9, krew-95f-b, brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § "KREW, second session". **UNSCORED** descriptive comparison: moves no odds line, THESIS odds, PREDICTIONS row, band or card term.

**Frames, committed before computing:** breadth OBS-KRW-150 (83de75d56a); streak history OBS-KRW-151 (0a597fe6ca). The 20-session lowest-close column and the NAV-only runs were added after the first outcomes were read and are labelled POST-HOC.

| File | What | Label |
|---|---|---|
| `pull.py` → `source/*.csv`, `pull_log.tsv` | Yahoo daily Close and Dividends (unadjusted), 2026-11-17..12-14, 167 members (State Street 12/01 file) + KRE, KBWB, SPY; read 17:07–17:08 ET 12/14; 170 of 170 OK | source, one vendor |
| `breadth.py` → `OUTPUT_breadth.txt`, `members_returns.csv` | member returns 11/27 → 12/14 settled closes, close plus dividends | R |
| `streaks.py` → `OUTPUT_streaks.txt`, `streak_runs.csv` | every 8+ down-close run, `prices/KRE.csv` 2006-06-22..2026-12-14, close-plus-dividend (primary) and raw | R |
| `nav_check.py` → `OUTPUT_nav_check.txt` | same run count on State Street NAV (`routine/2026-12-14/source/kre_navhist.xlsx`, to 12/11) | R, second source |
| `nav_extra.py` → `OUTPUT_nav_extra.txt` | outcomes of the two runs that exist on NAV only | R, POST-HOC |

Rebuild from the repository root: `.venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-14_breadth-streak/<script>.py` (pull.py needs network).

**Limits:** one vendor for member closes; weights are 12/01 not 11/27 (rebuild -12.61% vs KRE -12.51%); the holdings record carries no region, no market cap, no loan-book type: those cuts are NOT AVAILABLE. The fund-weight thirds are the fund's own weights, not a size measure. Streak outcomes: n = 4 (Yahoo) or 6 (NAV), TOO FEW TO SAY; no test against drift is claimed.
