# Q35: was the 12/04 redemption KRE alone? (run 2026-12-09 00:5x ET)

Defined first: `collection/QUESTIONS.md` § Q35, aacf1f0452 (PROME overnight round 1, K2). Sources fetched 00:50 ET, one request each, saved in `source/` (State Street navhist KBE, XLF, KRE; iShares IAT page). Script `q35.py`, output `RESULT.txt`. Counts dated D carry the orders of D−1 (Q34).

**By the classes fixed before the run: CHANGE OF WRAPPER applies, by its letter only; ONLY KRE does not; BROAD RISK CUT does not.** The letter and the substance disagree, and both are recorded:

| Count dated | KRE | KBE (S&P Bank, State Street) | XLF (financials) |
|---|---|---|---|
| 12/02 (orders 12/01) | +3.27% (pct 91) | −2.80% (pct 2) | −1.08% (pct 9) |
| 12/03 (orders 12/02) | +0.09% | **+1.92% (pct 96, above its 95th: the letter of CHANGE OF WRAPPER)** | +0.50% |
| **12/04 (orders 12/03, the break)** | **−22.22% (pct 0; −13.0M)** | **−4.48% (pct 0.9, below its own 1st percentile; −950,000, about $58M)** | −0.74% (pct 16) |
| 12/07 (orders 12/04) | +0.33% | +0.74% | +0.15% |
| IAT (iShares, two dates only) | | 10.80M (Dec 02) → 10.75M (Dec 08), −0.46% | |
| KBWB, QABA, IWM | UNAVAILABLE | | |

**Reading (interpretive):** the KBE rise that trips the wrapper class was ordered on 12/02, before the break; on the break-day orders KBE was redeemed too, at an extreme for its own history. So money left **both State Street bank funds** on 12/03, KRE far more in dollars ($869M against about $58M); it did **not** move into KBE or IAT, and financials broadly (XLF) were ordinary. This is a bank-fund exit on the break, not a KRE-only event and not a swap of wrapper. Small caps (IWM) cannot be checked. It does not say who, or whether the money left bank stocks altogether (Q36).
**Limits:** one issuer's files; IAT only two dates; KBWB, QABA, IWM missing. Moves no odds line (rung 3).
