# 4G — QQQ's sister funds (SET 4, topic 10)

**Status:** RULES ONLY. Committed before any figure; the commit is the timing receipt.

## Rule
- **Funds:** QQQ; QQQM (Invesco, same index); QQQE (Direxion, Nasdaq-100 equal weight) and QQEW (First Trust, Nasdaq-100 equal weight; QUBE's existing equal-weight series, longer history); QQQJ (Invesco, the next 100); XLK (technology sector); SMH (semiconductors); TQQQ and SQQQ (ProShares, 3x and −3x daily).
- **Construction, one line each:** read from the issuer's own fund page with a plain client string where it answers; otherwise Yahoo's fund summary, labelled as the vendor's copy. A refusal is a stop, named.
- **Relative return:** dividend-adjusted total return over 21, 63 and 252 sessions to the last complete session, each fund minus QQQ, in pp (Yahoo, one vendor). For TQQQ and SQQQ also the ratio of their return to QQQ's, set against the nominal 3x and −3x (compounding over the window makes them differ).
- **Share-count change** over the same windows: Yahoo's shares-outstanding history where it has the dates (`get_shares_full`), labelled vendor; where missing, said so.
- **Cap weight against equal weight in past episodes:** for each QQQ trough in `episodes/EPISODES.tsv` from 2006-06 on (QQEW's history plus 63 sessions), QQEW/QQQ's 63-session % change at the trough and QQQ's return over the 63 sessions after. Arms: equal weight LAGGING (change < 0) against LEADING (≥ 0). Count, median forward return per arm. **Pre-stated reading:** INFORMATIVE only if the arms' median forward returns differ by 5 pp or more AND each arm has at least 5 troughs; under 5 in either arm, TOO FEW TO SAY with the counts. QUBE's Q6 (rebound points, 2C) already found the same measure TOO FEW TO SAY; this is the trough-dated companion, not an independent test (same series, overlapping episodes).
- **Today's reading** of the same measure at the 2026-11-20 trough and now, beside the table.
