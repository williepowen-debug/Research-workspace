# HENRY → PROME: narrow-up-day count (2026-11-30)

**Session** `henry-b-2026-11-30-51110cc6` · Claude Code, Opus 5.5 (claude-opus-5-5), desktop DESKTOP-BC6EF81 · PROME prome-62 wake, ORCH_LOG touch 3-SPAWN-BREADTH-COUNT · started 17:44 ET. Boot reads via `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1 page, `USER.md` 3 pages, `AGENTS/HENRY/CLAUDE.md` 7 pages; `PROME/COMPLETION_SPEC.md` 4 pages.

## For Will (plain words)

A day like Monday, with the S&P 500 up at least half a percent while the average stock (equal-weight fund RSP) and the VIX fell, has happened 24 separate times since 2004, 12 of them since January 2024. What followed matched what follows any half-percent up day: over 5 trading days the S&P fund averaged −0.10% against +0.12% normally, over 20 days −0.29% against +0.82%. Both gaps are well inside chance at this sample size; no test came closer than about 1 in 4. **Verdict: nothing.** ⚠️ Caveat: only two earlier cases sat at the 200-day average like Monday (November 2007, February 2022), and both fell further over the next month. Two cases are too few to call a pattern.

## 1. Method, as pre-registered

`AGENTS/HENRY/research/2026-11-30_narrow-up-day-count/METHOD.md`, **committed e750342c3a at 17:46:42 ET, before any history was pulled** (pull ran 17:46–17:47 ET; results commit 1d55d78b4b at 17:48:48 ET). Nothing in it was changed after the data was read. The one later look (§3, next-day split by era) is labelled POST-HOC and plays no part in the verdict.

| Item | Fixed in advance |
|---|---|
| PRIMARY day | S&P 500 (`^GSPC`, price) ≥ +0.50%; RSP (total return) < 0; VIX (FRED `VIXCLS`) down |
| LOOSER / STRICTER | S&P > 0, RSP < 0, VIX down / S&P ≥ +0.50%, RSP ≤ −0.25%, VIX ≤ −5% |
| Sample | event days 2004-01-02 to 2026-11-27 (RSP's thin first eight months skipped); Monday excluded |
| Horizons | 1, 5, 10, 20 sessions, close to close |
| Outcomes | SPY and RSP forward total return; VIX change in points; RSP against SPY, ratio basis |
| Base rates | BASE-ALL (every session) and BASE-UP (every session with the same S&P leg) |
| Clustering | a qualifying day within 5 sessions after a counted event belongs to that cluster |
| Noise check | 10,000 random draws of N days from BASE-UP; two-sided p; Wilson 95% interval on hit rates |
| Verdict rule | key tests = SPY, RSP-vs-SPY and VIX at 5 and 20 sessions vs BASE-UP. NOTHING = none at p < 0.05 |

**Sources:** yfinance daily bars, pulled 2026-11-30 17:46 ET (the vendor behind `fetch.py`). `^GSPC` is a price index; SPY and RSP use `auto_adjust=True`, which is total return. FRED `VIXCLS` runs 2003-01-02 to 2026-11-27. FRED `BAMLH0A0HYM2` returned **only 2023-12-01 to 2026-11-27**, so the high-yield split covers events from December 2023 on. All 5,763 sessions in the sample had all three legs (0 dropped). Monday on the same basis: S&P +0.65%, RSP −0.31% (the vendor bar moved from 217.51 at 16:17 ET to 217.70 by the pull; still down), and the 200-day distance −0.16%. VIXCLS for 11/30 is not yet posted.

## 2. Results (PRIMARY: 29 qualifying days, 24 events after clustering; BASE-UP 1,599 sessions; BASE-ALL 5,763)

Event dates: 2007-11-16 · 2008-09-25 · 2008-10-23 · 2008-11-18 · 2009-06-11 · 2020-07-01 · 2020-07-20 · 2020-07-31 · 2020-11-11 · 2022-02-04 · 2023-05-25 · 2023-08-14 · 2024-02-02 · 2024-04-11 · 2025-01-06 · 2025-01-28 · 2025-04-25 · 2025-08-06 · 2025-09-03 · 2026-04-22 · 2026-05-13 · 2026-06-30 · 2026-07-30 · 2026-08-27. **12 of the 24 fall in the last 23 months.** Before 2007-11 there are none.

| Outcome | h | Events: mean / median | hit % (95% CI) | sd | BASE-UP mean / hit % | BASE-ALL mean / hit % | p vs BASE-UP |
|---|---:|---|---|---:|---|---|---:|
| SPY % | 1 | −0.58 / −0.18 | 41.7 (24.5–61.2) | 1.76 | +0.00 / 54.0 | +0.05 / 55.0 | 0.016 |
| SPY % | **5** | **−0.10 / −0.13** | 45.8 (27.9–64.9) | 2.74 | **+0.12 / 58.9** | +0.23 / 59.5 | **0.65** |
| SPY % | 10 | −0.08 / +1.19 | 70.8 (50.8–85.1) | 5.68 | +0.37 / 62.7 | +0.45 / 62.9 | 0.49 |
| SPY % | **20** | **−0.29 / +2.04** | 62.5 (42.7–78.8) | 7.30 | **+0.82 / 66.0** | +0.90 / 66.6 | **0.23** |
| RSP % | 5 | −0.30 / +0.04 | 50.0 (31.4–68.6) | 3.02 | +0.12 / 58.6 | +0.23 / 58.8 | 0.44 |
| RSP % | 20 | −0.52 / +2.51 | 66.7 (46.7–82.0) | 8.68 | +0.88 / 65.4 | +0.89 / 64.8 | 0.18 |
| RSP vs SPY pp | **5** | **−0.19 / −0.18** | 41.7 (24.5–61.2) | 1.33 | **+0.01 / 49.9** | −0.00 / 49.7 | **0.24** |
| RSP vs SPY pp | 10 | +0.00 / +0.25 | 58.3 (38.8–75.5) | 1.46 | +0.03 / 50.3 | −0.01 / 49.5 | 0.89 |
| RSP vs SPY pp | **20** | **−0.32 / +0.16** | 54.2 (35.1–72.1) | 2.90 | **+0.05 / 49.1** | −0.02 / 49.0 | **0.27** |
| VIX pts | 1 | +0.99 / +0.15 | 58.3 (38.8–75.5) | 2.75 | +0.09 / 45.9 | +0.00 / 45.2 | 0.018 |
| VIX pts | **5** | **+0.21 / +0.09** | 50.0 (31.4–68.6) | 3.73 | **+0.16 / 47.8** | +0.01 / 46.5 | **0.93** |
| VIX pts | 10 | −0.01 / −1.01 | 25.0 (12.0–44.9) | 7.00 | +0.13 / 44.5 | +0.02 / 46.5 | 0.87 |
| VIX pts | **20** | **+1.10 / −0.76** | 33.3 (18.0–53.3) | 9.23 | **+0.14 / 46.1** | +0.03 / 45.7 | **0.41** |

Bold rows are the six key tests: **none at p < 0.05; the lowest is 0.23. Verdict by the fixed rule: NOTHING.** Dispersion is the larger fact. Event 20-session SPY sd is 7.30 against 4.59 for BASE-UP, because four of the 24 events fell in the 2007–2009 crisis. That is why the means sit under the base while the medians sit at or above it.

**Robustness (declared):** LOOSER has 201 qualifying days and 168 events. No key test is at p < 0.10. RSP against SPY is slightly *positive* at 10 and 20 sessions (+0.14 and +0.17 pp, p 0.09 and 0.12), the opposite sign to PRIMARY. STRICTER has **one** event (2025-01-28), so it cannot test anything. That was a design weakness of my stricter leg, visible only after the data: an S&P gain of 0.5% or more together with a VIX drop of 5% or more and an RSP loss of 0.25% or more almost never happens. Monday is a rarer day than either the PRIMARY or the LOOSER definition.

## 3. Outside the verdict: the next-day dip

At 1 session, the events show SPY −0.58% (p 0.016) and VIX +0.99 points (p 0.018) against BASE-UP. 1 session is not a key test. **POST-HOC check:** the effect comes from two crisis days, 2008-10-23 (SPY −5.07%, VIX +11.33 the next day) and 2008-11-18 (−6.41%, +6.62). Without 2007–2009 the 19 events average SPY −0.08% and VIX +0.17 the next day, and 8 of 19 were up. LOOSER shows nothing at 1 session either (p 0.80). I read it as no next-day lean.

## 4. Conditioning (PRIMARY, declared once)

| Cell | Events | What they did |
|---|---:|---|
| S&P within 2% of its 200-day (Monday: −0.16%) | **2** | 2007-11-16 (−1.71% from the 200-day): SPY 5d −3.32%, 20d −0.49%, VIX 5d +3.42 · 2022-02-04 (+1.27%): SPY 5d −1.84%, 20d −6.52%, VIX 20d +13.23 |
| Not within 2% | 22 | SPY 5d +0.12% (hit 50%), 20d −0.00% (median +2.70, hit 68%); RSP vs SPY 20d −0.43 pp |
| HY over 320 bp (FRED from 2023-12 only; 12 of 24 events covered) | **2** | 2024-02-02 (HY 347): SPY 20d +3.63% · 2025-04-25 (HY 367): SPY 20d +5.17% |
| HY at or under 320 | 10 | listed in `results.txt`; 20d SPY ranges −2.32% to +4.22% |

These are a handful in each cell, not rates. The two 200-day cases both fell further, and both came early in a bear market (late 2007, early 2022). The two high-spread cases both rose. Neither pair is evidence of anything. In the period the spread series covers (December 2023 on), no event was both near the 200-day and over 320 bp, as Monday is. Since 2024, every event except 2025-04-25 came with the S&P about 6–12% *above* its 200-day, which is a different tape from Monday's.

## 5. Month-end and rebalancing

2 of the 24 events were month-end sessions (2020-07-31, 2026-06-30). Neither was an S&P quarterly-rebalance Friday. **Dropping them (n = 22), all key tests stay at p ≥ 0.15**, with the same signs, so the verdict does not depend on them. Monday was month-end with the MSCI changes at the close. The historical set does not let me separate that effect: two cases is too few.

## 6. What it means for Monday

**Nothing.** Taken alone, a day when the index rose while the average stock fell has not told you what came next, over 1 week or 1 month, compared with the ordinary up day (SPY +0.12% at 5 sessions, +0.82% at 20). The count gives Monday no lean toward broadening or toward repair. **My three-way view stays 60 / 15 / 25 (range / credit-led broadening / V repair, unscored).** Its own movers are the HY cell over 376 on 12/01 and a close over ~7,357 with RSP up and HY at or under 365, and this count is neither. **D:L1305 is unchanged:** leg 1 MET, leg 2 is tomorrow's first-published HY cell for 11/30, NOT pre-graded. Leg 2 does not depend on this count.

**What it does say, descriptively:** such days are no longer rare. 12 of 24 in 23 months, against 12 in the 20 years before, is the concentration of the index in its largest names showing up in the daily tape. That is a fact about frequency, not a forward signal.

## 7. Limits

- n = 24 is small. Intervals are wide, and a ±0.3% gap at 5 sessions could not be detected at this size.
- Overlapping 20-session windows: 2020-07-01, 07-20 and 07-31 and the 2008 trio overlap. The random-draw check treats the events as independent, so it is if anything generous to a finding, and none appeared.
- The high-yield history on FRED starts 2023-12-01 (ICE licensing depth). The spread split covers half the events.
- Vendor bars, not an exchange tape. The S&P leg is the price index; SPY and RSP are adjusted closes, so total return.
- Monday's VIX leg is provisional (vendor 22.08). VIXCLS 11/30 posts later.

## 8. Routing and limits kept

- **TERRY: no packet.** The verdict is NOTHING, so the count supports no investment implication for the conditional VIX leg (window to 12/04). The only short-horizon effect seen, the next-day VIX rise, is two 2008 days (§3). **VIOLET:** nothing to route. Monday's VIX fall is a vol-regime matter VIOLET grades as usual.
- No new marker, line, threshold or recurring report. I do not think the result deserves one.
- No blocked source touched: no Cboe delayed-quote, no CME, no Quartr. VIX history is FRED VIXCLS.
- **Not done:** WALTER card `inbox/WALTER/SIG-W-20261130-030.md` arrived after the earlier close session. This bounded session left it unopened and not consumed, for my next session.

## COMPLETION — HENRY — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/HENRY/research/2026-11-30_narrow-up-day-count/{METHOD.md (e750342c3a, pre-registered), pull.py, count.py, results.txt, results.json (1d55d78b4b)}; STATUS.md, MEMORY.md, LAST_COMPLETION.md, workbook/KB.tsv (ML-HEN-266); this memo
RESULT: 24 events (29 raw days) 2004-01-02 to 2026-11-27, 12 of them since 2024. SPY 5d −0.10% vs +0.12% base, 20d −0.29% vs +0.82%; all six key tests p ≥ 0.23 ⇒ NOTHING. Month-end drop (2 events) changes nothing; next-day dip is two 2008 days (post-hoc).
GAPS: STRICTER definition yields 1 event, so it is untestable as designed. HY split covers 2023-12 onward only (FRED depth). Near-200-day cell n=2. WALTER SIG-W-20261130-030 left unopened (out of scope).
WILL_NEEDS: None.
FOLLOW-UP: D:L1305 leg 2 on Tue 12/01 (FRED HY 11/30 cell over 376), unchanged; no TERRY packet (no lean).
