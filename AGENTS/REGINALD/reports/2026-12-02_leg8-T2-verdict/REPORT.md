# United Fidelity leg 8: T2 verdict at the Wed 12/02 close, and the window's other tests

**Session:** Wed 2026-12-02 from about 16:01 ET (`date`), REGINALD session reginald-2026-12-02-2e9100cb, PROME prome-99 wake on D:L1339. Claude Code, Opus 5.5 (claude-opus-5-5), desktop. Test letter: `reports/2026-11-29_preopen-UF-legs/REPORT.md` §4 (T2 row), unchanged.

## 1. Bars and their basis

- Yahoo daily bars via yfinance, unadjusted closes (`auto_adjust=False`), with the vendor's dividend column. Script `pull.py` here (it wrote to the session scratchpad; copies of each pull are in this folder).
- Pulls at 16:15:08, 16:18:03 and 16:21:04 ET. Between 16:15 and 16:18 one basket close moved (KEY-PI 24.96 → 24.97) and volumes were still updating. **Between 16:18:03 and 16:21:04 every equity and preferred close and volume was identical** (only the ^VIX index value moved). The grade uses the 16:21:04 pull (`bars_162104.json`).
- **Single price witness** (Yahoo). Stooq serves a bot challenge to this box (12/01); `settled_bars.py`'s Nasdaq route stays held. No second route was tried.
- **Vintage note:** SPY's 11/30 bar now reads 732.92; my 11/30 16:16 ET pull read 731.66. Day 1's T1 gap was therefore −1.95 points, not −1.78; still under 3, so the T1 grade does not change.

## 2. T2: the 10-name bank preferred basket, 11/27 close to 12/02 close (3 sessions)

| Name | 11/27 | 11/30 | 12/01 | 12/02 | Price return | Ex-dividend in window | With dividend added back |
|---|---|---|---|---|---|---|---|
| ZIONP | 16.425 | 16.55 | 16.425 | 16.46 | +0.21% | ex 12/01, $0.2955 | +2.01% |
| WAL-PA | 23.53 | 24.06 | 24.38 | 24.43 | +3.82% | none (record date 12/15, WAL 8-K 10/30/2026, read 16:05 ET) | +3.82% |
| OZKAP | 14.38 | 14.14 | 14.39 | 14.56 | +1.25% | none in vendor data | +1.25% |
| VLYPO | 23.50 | 23.32 | 23.45 | 23.35 | −0.64% | none in vendor data | −0.64% |
| VLYPP | 24.40 | 24.30 | 24.40 | 24.37 | −0.12% | none in vendor data | −0.12% |
| CFG-PE | 16.80 | 17.01 | 17.34 | 17.49 | +4.11% | none in vendor data | +4.11% |
| HBANL | 24.74 | 24.93 | 24.86 | 24.90 | +0.65% | none in vendor data | +0.65% |
| HBANM | 18.375 | 18.18 | 18.69 | 18.91 | +2.91% | none in vendor data | +2.91% |
| KEY-PI | 25.33 | 24.96 | 24.97 | 24.97 | −1.42% | ex 11/30, $0.3828 | +0.09% |
| TFC-PR | 15.81 | 16.15 | 16.52 | 16.65 | +5.31% | none in vendor data | +5.31% |
| **Basket mean** | | | | | **+1.61%** (median +0.95%) | 2 names | **+1.94%** (median +1.63%) |

Cumulative basket mean on price: +0.18% [11/30], +1.20% [12/01], +1.61% [12/02].

**Ex-dividend handling.** Two names went ex inside the window (vendor dividend column; ZIONP's and KEY-PI's dates match my 12/01 and 11/30 reads). WAL-PA's record date 12/15 was checked at the issuer. For the other seven I have only the vendor's empty dividend column, and an empty pull proves nothing. It cannot change the verdict: a missed ex-date makes the price return understate the holder's return, which only moves the basket further from the −2% line.

**"HY still wide":** met. The latest published cell inside the window is 351 bp [12/01] (FRED BAMLH0A0HYM2, first vintage, read 12/02 about 16:03 ET), above `REG-T-04`'s 350 and `REG-T-03`'s 320. The 12/02 cell publishes 12/03. Note: the original flip datum (`reports/2026-07-30_bank-side-HY-attribution.md` §E) said "while HY OAS is still **widening**". HY tightened through the window (368 → 360 → 351), so that half would not be met under the older wording. The verdict is the same under either wording, because the basket half fails.

**Verdict, in the letter's words:** the 10-name bank preferred basket was **not** down 2% or more over the 3-session window (it rose 1.61% on price, 1.94% with the two dividends) while HY was still wide. **T2 NOT MET. BANK-ABSENT stands; bank credit did not participate.**

## 3. The other tests, as of today

| Test | Today | Reading |
|---|---|---|
| T1 (graded at Monday's close only) | Letter window 11/27 → 11/30: KRE −1.32%, SPY +0.63% (revised bar), gap −1.95 pts, no deposit cause: **NOT MET** (unchanged). **Over the whole window 11/27 → 12/02: KRE −2.70% (68.45), SPY +1.45% (738.86), gap −4.15 pts**, no deposit or funding cause named by any issuer, regulator or report I read | Past 3 points with no cause = UNATTRIBUTED under the letter's own "none" rule, not transmission. Rates are a candidate cause: 10Y ^TNX 4.936 → 5.076 (+14bp, vendor) against my 12/01 fit of about −1.1 pts relative to SPY per +10bp |
| T3 | KRE $68.45 [12/02 settled], $8.45 above $60 | **NOT MET** |
| T4 | FDIC failures file re-pulled 16:21 ET: 7 in 2026, latest United Fidelity. OCC feed newest items 12/01 and 12/02 (assessment rates, CRA evaluations, venture-fund authority): no bank action. Fed feed newest 12/01 (FedNow rule): no bank action. EDGAR full text 11/27 to 12/02: "Pedcor" only in First Citizens' 8-K, "Birge & Held" 0. Nine-name 8-K monitor clear (16:22 ET) | **NOT MET** |

**Equity context, same bars, 11/27 → 12/02:** FLG −5.58%, SBCF −4.09%, VLY −4.06%, AMTB −4.04%, OZK −3.99%, WAL −3.71%, BKU −3.12%, MTB −2.37%, ZION −2.24%, EGBN −0.60%; KBWB −0.28%; IWM +1.16%; PFF +1.49%; HYG −0.37%; FCNCA −1.08%; VIX 23.81 → 18.38. The regional equity lag deepened through the week while the regional preferreds rose. The names that lagged most are the high-CRE, rate-sensitive group from my 12/01 report (§3b), on a week the 10Y rose about 14bp and small caps rose. That is an equity re-rating on rates and commercial property, not a credit event; the credit leg says so directly.

## 4. Forward view (unscored, not registered)

My 11/30 view was about 85% that the window ends with no transmission. **It resolved that way on the letter (T1 to T4 not met)**, with one caveat I name rather than bury: the KRE lag over the full window reached 4.15 points, larger than T1's 3-point size, without a named deposit cause.

- **Expected, about 80%, through Fri 12/11:** the preferred basket stays above −2% on any 3-session window and no second failure or regulator action names a bank; KRE keeps lagging SPY on 10Y-up days, about 1 point per +10bp. Why: the credit side has risen through a week of equity weakness; the United Fidelity cause is a related-party book; the 12/09 FOMC (all 93 economists in a Reuters poll expect a hike to 4.00–4.25%, WALTER card 031, secondary) is a rates event.
- **Meaningful alternative, about 20%:** the equity lag turns into credit, meaning the basket falls 2% on a 3-session window or the IG financials spread widens, most likely around a hawkish 12/09 decision or a regional bank naming a CRE loss. That would flip BANK-ABSENT and go to TERRY the same day.
- **What would change my mind:** KRE falling on a day the 10Y falls; a regional preferred falling with its common on a non-rate day (WAL-PA with WAL is the cleanest pair); any bank naming deposit outflows.
