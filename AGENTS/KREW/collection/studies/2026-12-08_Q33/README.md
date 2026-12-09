# Q33: does KRE's share count track its short position? (run 2026-12-08 23:05 ET)

**Defined first:** `collection/QUESTIONS.md` § Q33, commit b5893028bb (23:04:42 ET by `date`; the definition's text says 23:05, the commit time is the receipt), on Will's "yes" 23:03 ET in KREW's window; design suggestions from PROME 22:49 and 23:02 ET. Run 23:05:25 ET; script `q33.py`; full output `RESULT.txt`; tables `kre_changes.csv`, `events_falls.csv`, `events_rises.csv`, `funds.csv`. Sources read in place: `../../2026-12-04_short-interest-peers/source/` (FINRA consolidated short interest and State Street navhist, fetched 2026-12-04 14:00–14:04 ET). No refetch.

## Result: NO LINK (by the bar fixed before the run)

| | KRE | First half (to 2022-06-15) | Second half | SPY placebo |
|---|---|---|---|---|
| Pairs (exact dates) | 214 of 214; 213 changes | 106 | 107 | 214 of 214 |
| Slope, shares out per share short | +0.064 | +0.040 | +0.072 | −0.398 |
| t (Newey-West) | +0.34 | +0.21 | +0.29 | −2.75 |
| R² | **0.003** | 0.001 | 0.004 | 0.073 |
| Spearman | −0.18 | −0.10 | −0.23 | −0.26 |

Bar: (1) slope positive, NW t ≥ 3: FAILS; (2) R² ≥ 0.50: FAILS. Levels correlation +0.035 (description only).

**Measure B, the 12/04 analogue (descriptive):** in the 22 largest share-count falls between two FINRA reports (lowest 10%, median −7.33M), shares short fell by at least half the share fall in **2 of 22 (9%)**: 2020-03-31 (COVID; −11.55M shares, −13.11M short) and 2023-09-29 (−6.45M, −6.98M). Other intervals, same test at the median size: 15%. In **15 of 22** the short position ROSE while the share count fell, and all six falls in 2025–26 were of that kind. Largest rises: 3 of 22 (14%) against 12%.

**Descriptive beside it:** shifting the share count −3 to +3 rows against the settlement date gives R² 0.003 to 0.033 (no alignment finds a link). Across the 15 funds, R² does not rise with how shorted a fund is (Spearman +0.12); only XOP (R² 0.52, NW t 2.57) and XLE (0.20) show a large positive R², on few large moves; most funds, SPY included, show a small NEGATIVE slope (shares fall when shorts rise).

## What it means, and what it does not

- Over twice-monthly windows since 2017, KRE's share count has not moved with its short position. The lending-unwind reading (shorts cover, dealers redeem lent shares) is **not the usual case**: in past large share falls shorts more often rose. Per the mapping fixed before the run, **reading A (holders leaving) stays the default** in the 12/08 count frame; reading B is kept as possible for this event (it happened in 2 of 22, including the 2020 crash), and FINRA's late-December count still decides it for 12/04.
- **Limits:** windows of about two weeks mix many flows; FINRA's settlement-date position and State Street's dated count may refer to different trading days (the shift check found nothing either way); a sharper link inside a single day cannot be seen at this resolution. NO LINK at this resolution is not proof that no shares are ever redeemed after covering.
- Moves no odds line (flows rung 3, weight 0). Bank credit: not addressed (REGINALD's).
