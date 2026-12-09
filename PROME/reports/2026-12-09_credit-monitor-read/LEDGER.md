# Independent read — credit_monitor.py total-return repair (HENRY d5b0d61aa9)

**❌ 1 · ⚠️ 7 · ✅ 11**

- **INDEPENDENTLY VERIFIED:** pure-function behaviour of `total_return_stats` / `window_pct`; the fail-closed rule for a missing first-trading-day distribution (every month/year crossing I built); the by-hand arithmetic control; thresholds and operators unchanged; the parser's failure returns for every non-date failure; the one-leg-n/a spread.
- **STILL UNRESOLVED:** malformed issuer data can raise (date) or poison with NaN (amount), see ❌ and ⚠️ rows; mid-month and year-end special distributions are undetectable when absent; vendor and issuer dated one day apart would double count.
- **NOT TESTED:** the live fetch (Yahoo, iShares) and the real page layout (the regex was only tried on page text I invented, so I cannot say it matches the real iShares JSON); `fmt` output beyond reading the code; the whole `run()` and `main`; any real vendor frame.
- Author's stated controls (HYG +0.02%, LQD −0.6548%, JNK fails closed) were not reproduced: they need live data. Only the arithmetic and the fail-closed logic were reproduced on invented numbers.

Script: `reader_falsify.py` (run with `/home/willi/Research-workspace/.venv/bin/python -I reader_falsify.py`; no network, `subprocess.run` and `yfinance` stubbed). File = `credit_monitor_at_d5b0d61aa9.py`.

| # | claim → artifact | verification | observed | verdict |
|---|---|---|---|---|
| 1 | Price falls by exactly the distribution gives 0.00% — L202-209 | rows 100→99.5, dist 0.5 on day 2 | 0.0 | ✅ |
| 2 | Window crossing a month start with distribution KNOWN is evaluated — L202-224 | 12/01 dist 0.5, 5d window | (0.0, None) | ✅ |
| 3 | Same crossing, distribution UNKNOWN returns n/a, never price-only — L210-212, L222 | no divs; 5d, 2d windows | 5d: (None, "ex-date 2026-12-01 … unknown") | ✅ |
| 4 | …but a 1-day window ending BEFORE the ex-date day stays computed, and a window whose base is the ex-day is correct (ex-day is excluded because its price already dropped) — L220-222 | 1d/2d windows after 12/01; 3d with lo=12/01 | (0.0, None) both; edge off-by-one is right: dates[lo+1..hi] | ✅ |
| 5 | Ex-date on a weekend/holiday (not in series) is silently dropped but the month is then flagged unknown — L244, L210-212 | divs {11/28: 0.5}, first day 12/01 | window n/a | ✅ (fails closed) |
| 6 | Mid-month special / year-end distribution: added if present; **absent is undetectable** — L210 only checks month starts | −2% fall on 12/18, no div: reported −2.0 as real; with div: 0.0 | (-2.0, None) | ⚠️ limitation the author's note does not state: a missing special reads as stress (false alarm) |
| 7 | Same distribution under two dates (vendor 12/01, issuer 12/02) double counts — L242-244 merges by date key, so only same-date is deduped | divs {12/01:0.5, 12/02:0.5} | +0.5% total return inflated | ⚠️ reachable only if the sources disagree on the date. Direction: inflates a return, so a real outflow could read calm (danger b) |
| 8 | Same date, two amounts: issuer overwrites vendor, no sum — L244 | dict.update | issuer wins | ✅ |
| 9 | Issuer future-dated ex-date does not add — L244 `if d in set(dates)` | future date | ignored; first day still unknown if absent | ✅ |
| 10 | Index 0 never checked as month start — L210 range(1,…) | series starting on 12/01 | window excludes index 0 anyway; (0.0, None) | ✅ |
| 11 | Fewer rows than window: n/a "short history" — L219 | 2 rows, n=5 | (None, "short history") | ✅ |
| 12 | Zero prior close raises ZeroDivisionError, negative close gives nonsense index, NaN close gives (nan, None) — L208 | pure fn | raises / [1,-0.01,1] / (nan,None) | ⚠️ NaN closes are filtered upstream at L237 so unreachable from yfinance today; zero/negative unguarded |
| 13 | Pandas Timestamp vs date: dict miss — L208, L241 | Timestamp dates with date-keyed divs | distribution lost (−0.5%) BUT month flagged unknown, window n/a | ✅ fail closed. build_flows uses `ts.date()` (L241) so types match in practice |
| 14 | Fund pays on a day other than the first trading day: still flagged | div on 12/02 only | window n/a (fail closed, false n/a) | ✅ conservative; ⚠️ noted below as cost |
| 15 | Vendor row missing for the ex-day: ex-day dist dropped, next row flagged | row 12/01 absent | n/a | ✅ fail closed |
| 16 | Spread with ONE leg n/a is n/a, never computed — L265-272 | stub yfinance: HYG known, LQD unknown | hyg_lqd_5d_pct None, note "CANNOT-EVALUATE" | ✅ |
| 17 | Down-day volume flag needs d1 not None — L280: a real −3% drop with 9x volume ON an ex-date with distribution unknown yields **no flag** (d1 n/a) | stubbed build_flows | flags [], d1 None, window note recorded | ⚠️ not silent: `run()` adds a failure line (L307-308), but the original flag is lost; a 5-day n/a also blinds the 5d stress flag for about 5 sessions each month for JNK whenever the vendor lags (author notes JNK fails closed, not the duration) |
| 18 | Parser, malformed amounts/dates: docstring says "never raises" — L175-199 | stub subprocess; date "2026-12-01", "Dec 1 2026", month 13, amount "x" | **raises ValueError**, and `build_flows` (L243) has no try/except, so it propagates out of `run()` | ❌ stated property false. Direction is loud (whole monitor aborts), not a hidden price-only return, but fails the stated contract and takes down the dispersion read too |
| 19 | NaN or negative issuer amount accepted — L198 `float(a)` | JSON `NaN` in array | amount NaN: `tr` becomes NaN, `window_pct` returns (nan, None), `nan <= -1.5` False so no flag, not n/a; price-NaN check at L304 looks at price only | ⚠️ a poisoned issuer row reads calm (danger b). Needs a hostile/garbled page; one-line guard missing |
| 20 | Parser failure modes return `({}, reason)`: unequal arrays, block/403 page with exit 0, timeout — L180-196 | stubs | all return empty + reason | ✅ |
| 21 | Reverse-order arrays work; a label appearing twice → regex takes the FIRST occurrence only — L190-191 | two label sets | first set used, second ignored | ⚠️ if the real page lists a different table first (e.g. a short or stale table) the wrong one is used silently |
| 22 | Empty or stale issuer result falls back to the vendor, then fails closed: a parsed-but-stale issuer table lacking 12/01 gives n/a | table with only 2025-11 | d5 None, note present; but `dist_source` reads "issuer" | ⚠️ label says "issuer" even though the issuer lacks the latest ex-date (L254, cosmetic; the n/a is correct) |
| 23 | Thresholds and operators unchanged | diff + grep (table below) | identical | ✅ |
| 24 | rel_5d now from two rounded d5 values (L272) instead of a ratio of closes | read | each leg rounded to 2 dp before combining: up to about ±0.01 pt error against −0.75 | ✅ negligible, noted |

## Item 4 — constants and operators, parent vs repaired

| Item | Parent | Repaired | Changed |
|---|---|---|---|
| `HYG_5D_DROP` | -1.5 (L55) | -1.5 (L55) | no |
| `HYG_LQD_5D_DROP` | -0.75 (L57) | -0.75 (L57) | no |
| `VOL_SURGE` | 1.3 (L56) | 1.3 (L56) | no |
| 5d flag: `d5_pct <= HYG_5D_DROP` | L201 | L277 | no (message text adds "total return") |
| volume flag: `vol_x >= VOL_SURGE and d1 < 0` | L203 | L279-280 | no |
| relative flag: `rel_5d <= HYG_LQD_5D_DROP` | L206 | L282 | no |
| Changed in meaning, not value | window was `iloc[-6]` (6 closes) | `lo = len-1-n`, same 5 sessions | basis only. New: a None (n/a) value now skips each flag |

## Item 6 — hosts and client strings (from code only)

- `www.ishares.com` (L167-168): `curl -s -L --max-time 20 -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"` (L184-185, `BROWSER_UA`). `-L` follows redirects, no `-f`, no check of status or content type, no try-once-then-stop record or stop-file check in the code.
- `fred.stlouisfed.org` (L69-70): `curl -s`, default curl client string (unchanged by the repair).
- Yahoo via `yfinance` (L233): library's own client; hosts are not named in the script.
- The script sends no contact string, name or email to any host.

## Files written
- `PROME/reports/2026-12-09_credit-monitor-read/reader_falsify.py`
- `PROME/reports/2026-12-09_credit-monitor-read/LEDGER.md`
