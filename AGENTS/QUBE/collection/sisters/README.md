# 4G — QQQ's sister funds (SET 4, topic 10)

**Status:** RULES ONLY. Committed before any figure; the commit is the timing receipt.

## Rule
- **Funds:** QQQ; QQQM (Invesco, same index); QQQE (Direxion, Nasdaq-100 equal weight) and QQEW (First Trust, Nasdaq-100 equal weight; QUBE's existing equal-weight series, longer history); QQQJ (Invesco, the next 100); XLK (technology sector); SMH (semiconductors); TQQQ and SQQQ (ProShares, 3x and −3x daily).
- **Construction, one line each:** read from the issuer's own fund page with a plain client string where it answers; otherwise Yahoo's fund summary, labelled as the vendor's copy. A refusal is a stop, named.
- **Relative return:** dividend-adjusted total return over 21, 63 and 252 sessions to the last complete session, each fund minus QQQ, in pp (Yahoo, one vendor). For TQQQ and SQQQ also the ratio of their return to QQQ's, set against the nominal 3x and −3x (compounding over the window makes them differ).
- **Share-count change** over the same windows: Yahoo's shares-outstanding history where it has the dates (`get_shares_full`), labelled vendor; where missing, said so.
- **Cap weight against equal weight in past episodes:** for each QQQ trough in `episodes/EPISODES.tsv` from 2006-06 on (QQEW's history plus 63 sessions), QQEW/QQQ's 63-session % change at the trough and QQQ's return over the 63 sessions after. Arms: equal weight LAGGING (change < 0) against LEADING (≥ 0). Count, median forward return per arm. **Pre-stated reading:** INFORMATIVE only if the arms' median forward returns differ by 5 pp or more AND each arm has at least 5 troughs; under 5 in either arm, TOO FEW TO SAY with the counts. QUBE's Q6 (rebound points, 2C) already found the same measure TOO FEW TO SAY; this is the trough-dated companion, not an independent test (same series, overlapping episodes).
- **Today's reading** of the same measure at the 2026-11-20 trough and now, beside the table.

---

## RESULTS (run 2026-12-03 09:40 ET, after the rules commit; `scripts/run.py` → `out/run.txt`, `out/relative_returns.csv`, `out/troughs_equal_vs_cap.csv`, `out/closes_adjusted.csv`)

**Construction (one line each).** Issuer pages answered a plain client string for QQQ, XLK and TQQQ (QQQ's own line is marketing, not construction). For QQQM, QQEW and QQQJ the page answered with no description tag; Direxion's QQQE page returned 404 at the guessed address, VanEck's SMH page redirected, and ProShares' SQQQ page returned 500: those lines are Yahoo's copies (vendor). In substance: QQQ and QQQM hold the Nasdaq-100 (modified market-cap weights; QQQM is the lower-fee share class, 0.15% vs 0.18%, 4D); QQQE and QQEW each hold the Nasdaq-100 at equal weights (Direxion and First Trust); QQQJ holds the next 100 Nasdaq names (ranks 101–200); XLK holds the S&P 500's technology sector; SMH holds the largest semiconductor makers and equipment firms; TQQQ and SQQQ seek 3x and −3x the Nasdaq-100's DAILY return.

**Return to 2026-12-02 (Yahoo adjusted; fund minus QQQ, pp):**

| Fund | 21 sessions | 63 sessions | 252 sessions |
|---|---|---|---|
| QQQ (return) | −2.18% | −5.96% | +8.46% |
| QQQM | −0.01 | +0.01 | +0.02 |
| QQQE (equal weight, Direxion) | +1.18 | +1.80 | +4.98 |
| QQEW (equal weight, First Trust) | −0.40 | −3.74 | −4.96 |
| QQQJ (next 100) | +1.33 | +2.61 | +10.62 |
| XLK | −3.65 | −4.57 | +6.72 |
| SMH | −8.23 | −11.31 | +20.97 |
| TQQQ | −9.91 | −18.79 | −11.03 |
| SQQQ | −0.12 | +14.64 | −43.03 |

TQQQ's return was 5.55x QQQ's over 21 sessions and 4.15x over 63, and −0.30x over 252 (QQQ +8.46%, TQQQ −2.57%): daily 3x compounding in a volatile year turned a QQQ gain into a TQQQ loss. SQQQ: 1.05x, −1.45x, −4.09x.

**Share counts:** Yahoo returned no shares-outstanding history for any of the nine funds; not reported. (QQQ's current count is in 4D: 691,600,000 on 12/02, Invesco.)

⚠️ **The two equal-weight funds DISAGREE, and that touches P4.** Over 63 sessions QQEW trails QQQ by 3.74 pp while QQQE leads it by 1.80 pp; over 252 sessions −4.96 vs +4.98 pp. Their daily returns correlate only 0.95 in 2026 (one index tracked by both would be near 0.99), and the gap built up through the year rather than on one bad day (largest single-day gaps about 1.3–2.2 pp). Cause UNRESOLVED (different index versions, rebalance timing or a vendor series problem; none checked). **Consequence:** P4's "leadership is not broadening inside the Nasdaq-100" rests on QQEW (REL-QUB-014, −3.87% at 63 sessions); on QQQE the opposite holds. Until resolved, that leg of P4 is unreliable; the chip-contribution leg (REL-QUB-018) and the outside-tech breadth leg (RSP/SPY, REL-QUB-022) do not use either fund.

**Cap weight against equal weight at past QQQ troughs (2006 on, QQEW/QQQ 63-session change; pre-stated reading):** 12 completed troughs. Equal weight LAGGING (6): median QQQ return over the next 63 sessions +15.42%. LEADING (6): +16.96%. Difference −1.54 pp → **TESTED, NO EDGE** (each arm 6, at or above the minimum of 5). Not independent of Q6 (same series, overlapping episodes), and the QQEW caveat above applies. Today: QQEW/QQQ −3.97% over 63 sessions (LAGGING) at 2026-12-02; on 2026-11-20 −5.83%.
