# Independent read 1 — fetch.py roll check (f366c2c985, L1359)
Reader: independent, read-only. Fake vendor + copy of fetch.py in /tmp/claude-1000/s/845455575685/scratchpad/fetch_roll_read1/ (h.py, t1.py, t2.py; run with the repo venv for numpy). Live: 1 command, 3 tickers (ZB=F ZT=F NG=F; "--no-cache" is not a flag after tickers and was taken as a 4th ticker, a harmless 404 error row).

**0 blocking · 5 minor**   (verdict: ACCEPT WITH RESIDUE)

## Blocking
None found. Every route I tried to restore or leak a withheld change failed (see "Withhold-leak audit").

## Minor
M1 [VERIFIED, run] Message arithmetic reads as inside tolerance. chart 7300.12345, quote 7301.0 → disagree, text "0.01% apart" while the tolerance is 0.01%. Actual 0.0120%. Fix: print with 3 significant digits or `{apart:.3%}`, or state the tolerance in the text. Same pattern for any gap in (0.01%, 0.015%). The `{c:g}` figures never print two disagreeing values as equal: a disagreement is >1e-4 relative, six significant digits resolve 1e-6 (checked 100000-scale and 0.0001-scale).
M2 [VERIFIED, run] Fails closed on legitimate numeric types: np.float32, np.int64, Decimal, numeric string and a dict {"raw":…} all → `unavailable` (change withheld, reason "no usable previous close"). np.float64 and int agree (float subclass / int). Vendor `info` is plain JSON, so harmless today; the reason text is then wrong ("gave no usable"). Fix: accept `numbers.Real` / numpy scalars via `float()` guarded by the finite/positive test.
M3 [VERIFIED, run] Zero/NaN chart prev + valid quote: nothing published (no crash), `roll_check="not-run"`, but `change_basis` stays "regularMarketPreviousClose (prior bar …)", not starting `withheld`, so the dashboard raises no flag and the table shows N/A with no reason line. Pre-existing gap (the change was already None), not caused by the repair.
M4 [VERIFIED, run] Negative/zero-valued futures (spreads, negative prices): `_num` requires >0, so chart prev -5.0 with quote -5.0 → `unavailable`, message "chart previous close unusable" (true). Always withheld, never a wrong number. Before the repair a negative prev printed a sign-inverted change. Acceptable; a daily false alarm on any spread product, none on the current universe.
M5 [VERIFIED, run] Dashboard `--json` still carries `prev` = the chart (old-month) close and dashboard JSON `change` = null with the "⚠roll suspected" flag. A consumer that recomputes value−prev gets the cross-contract move. Same pre-existing shape as the evening-bar withhold; fetch.py `--json` carries both prevs on purpose. Optional: null `entry["prev"]` in the withheld branch.
Also seen live (pre-existing, not this repair): ZT=F → session "unverified" on a 101.84765625 vs 101.8477 price mismatch (Treasury 1/128 tick rounding), so ZT=F never publishes a change; the roll check reads "not-run".

## R1–R8
| # | Result | Basis |
|---|---|---|
| R1 | VERIFIED | CL=F-like agree keeps price/prev/change, adds prev_quote and roll_check=agree; NG=F live agree (-1.97%, prev 3.659 both); np.float64 and int quote agree; boundary tests at 5 magnitudes |
| R2 | VERIFIED | ZC 450 vs 465 → change_pct null, basis states both figures, price kept; table N/A + `⚠roll?`; cached second call gives same; live ZB=F 106.156 vs 105.531 withheld |
| R3 | VERIFIED (types: minor M2) | info raising (property), `.get` raising, no `.get`, None/str/dict/Decimal/np.float32 → unavailable, no error row, price kept. Second ticker still checked after the first raised (NG=F agree, CALLS = both) |
| R4 | VERIFIED | not re-attacked in depth; code reads `is_future` only; a non-future row never reaches `_quote_prev_close` (author's test plus code read). An odd symbol with instrumentType FUTURE is checked (correct) |
| R5 | VERIFIED | the block is `if change_pct is None: not-run else: …` and its only writes are `change_pct=None`/`change_basis=…` inside `rc["withhold"]`; metadata None, history_metadata raising → session unverified → rc "not-run", no info call. Live ZT=F confirms. No path restores |
| R6 | VERIFIED | at/just under tol agree, just over disagree, both signs, magnitudes 0.0001, 1.08, 100, 7300, 100000 |
| R7 | VERIFIED | pre-change cached row served as published (chg 2.67, no roll_check) for ≤120 s (_cache_ttl max 120 s for prices; 30 s volatile); a fresh pull then second pull from cache returns the checked row. Accepted by the author |
| R8 | VERIFIED | table row, reason line, JSON keys; underlying symbol regex-restricted: control-char/escape string and non-string both dropped (rc=disagree, no symbol in text) |

## Counterexamples run (outcome)
numpy float64 agree · float32/int64/Decimal/str/dict → unavailable · chart prev 0 / NaN → not-run, no crash · negative both → unavailable · price 0 with agreeing prevs → -100% (pre-existing, published) · evil underlyingSymbol (ESC seq) → dropped · info as raising property, `.get` raising, no `.get` → unavailable · bare HOX26 retried as HOX26.NYM → check run on the resolved ticker (info called for HOX26.NYM only; disagree withheld, agree published) · first of two tickers raising in info → second still checked · md None / history_metadata raising → is_future by shape, session unverified, no info call · instrumentType FUTURE on an odd symbol → checked · cached second call → same checked row; pre-change cached row → served unchecked (R7) · `delta_threshold>0` fresh path → withheld row retained, `_should_emit` only compares price · tolerance grid (5 magnitudes × at/over/under × both signs) all correct.

## Withhold-leak audit (readers of change_pct / prev / change_basis)
- fetch.py: display_prices (N/A when null), snapshot line 1907 (blank when null), compact JSON 2107 (chg null), `_session_stamp`/`_session_note` (⚠roll?). All handle null. `_should_emit` uses price only.
- dashboard.py: line 171 computes `value−prev` BEFORE the branches; the `sess=="day"` withheld branch nulls it (needs `change_pct is None` and basis starting `withheld`, both set by the check). Leaves `entry["prev"]` old (M5).
- Desk consumers: LIQUID/boot.py:797, WAL/boot.py:244-250, BRENT composites (`q['chg']`, own yfinance `info`) all treat None as unknown. CARL/BRENT/REGINALD thresholds scripts read `Ticker.info` themselves (quote endpoint, outside fetch.py; no roll protection there, out of scope).
- Cross-contract move shown despite the withhold: only M5 (dashboard JSON `prev`).

## Design
- "Agreement means one contract" is NOT established. Agree-and-wrong: the check compares previous closes only. If the quote endpoint's `regularMarketPreviousClose` lags the roll exactly as the chart's does (both still the old month) while `curr` (fast_info/chart `lastPrice`) is already the new month, both agree and the cross-contract change prints. Today's data shows the chart price flipping ahead of the chart's own prev; a vendor whose quote summary flips a day later reproduces it. INFERRED (not observed). Same for both endpoints stale by one extra session (holiday/weekend): agree, change spans two sessions (the existing prev_asof/session rule only checks dates of the chart bars).
- Disagree-but-right / daily false alarm: any futures product where the chart's daily close is a last trade and the quote prev is a settlement. Tolerance 0.01% is under one tick for low-priced or coarse-tick contracts: NG at 3.6 (tick 0.001 = 0.028%), ZN/ZB (tick 1/64 ≈ 0.015%), short-rate and spread products. Thin dated contracts already seen (ZWZ26.CBT). The roll-day alarm itself is correct. Live today ZB=F/ZN=F roll-day withholds are real rolls. INFERRED.
- Missing limits to add to the acceptance file: (1) no cross-check of `curr` against the quote endpoint's own `regularMarketPrice` (a free third figure that would catch the lag case above); (2) the tolerance is not tied to tick size, so coarse-tick products can false-alarm on a one-tick last-trade/settle gap; (3) the check runs once per call with no memory: a roll withholds the whole first day only, then the chart's prev catches up, correct, but no one is told the following day's change spans a rolled history; (4) desk scripts that read `Ticker.info` directly (CARL, BRENT, REGINALD) are not covered; (5) Dashboard JSON `prev` (M5).
