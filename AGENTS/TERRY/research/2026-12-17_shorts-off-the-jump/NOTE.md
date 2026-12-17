# Shorts off the 12/17 jump: method and correction
**Written:** 2026-12-17 14:02 ET (`date`), TERRY, after Will asked how the answer was reached (14:01 ET). Memo: `PROME/inbox/processed/2026-12-17_from-TERRY_shorts-off-the-jump.md`. Script `history.py`, output `history_output.txt` (re-run 14:01 ET; the first run, 13:45 to 13:47 ET, was unsaved inline code; figures agree).

| Priced 13:45 to 13:47 ET (vendor bid/ask) | Quotes | Natural | In the memo? |
|---|---|---|---|
| QQQ Feb-19-2027 630/610P | 14.53/14.61, 10.42/10.47 | $4.19 | yes, WAIT |
| QQQ Jan-15-2027 650/635P (approved card) | 12.24/12.32, 8.48/8.51 | $3.84 | yes |
| NVDA Jan-15-2027 135/125P | 7.20/7.30, 3.75/3.85 | $3.55 | yes, PASS |
| NVDA Feb-19-2027 135/120P | 10.60/10.80, 5.15/5.35 | $5.65 | **no**; over $500 |
| SMH Feb-19-2027 440/420P | 24.25/26.15, 17.60/18.55 | $8.55 | **no**; over $500, quotes 5 to 8% wide |

Share price only: MU, SPY, IWM, RSP, KRE, HYG. No screen of other names. Not compared: other widths, other months, calendars, call credit spreads. 630/610 came from the 12/03 list row, not from an optimisation.

**Correction to the memo.** It showed one sample for QQQ and did not say the answer depends on the sample:

| QQQ after a day up 3.5% or more | Lower next day | Lower 19 sessions later |
|---|---|---|
| Since 2004, prior close 8% or more under the 60-day high (shown) | 69% (n 52, 24 episodes) | 37% |
| All since 1999 (not shown) | 52% (n 152) | 47% |
| Any day since 1999 | 45% | 38% |

So the next-day lean is weaker than stated, and "beyond the next day, history does not favour shorts" was too strong. NVDA: the memo showed the wide set (34% lower at 19 sessions); the narrow set is 21% (n 19). The verdict, NO NEW CARD today, is unchanged: it rests on the unused approved card, Micron tonight and QUBE's odds predating the jump.

## Wider search and the reusable tool (added 2026-12-17 14:09 ET)
Memo: `PROME/inbox/2026-12-17_from-TERRY_shorts-wider-search.md`. `wide_screen.py` and `wide_screen_narrow.py` here are the frozen scripts behind it. The reusable version is `AGENTS/TERRY/scripts/put_spread_screen.py` (names, expiries, cost cap, widths and strike range as arguments; session counts from the NYSE calendar; names with no eligible spread and failed names are printed).

**Defect found while generalizing:** the frozen script counts 61 sessions to 2027-03-19; the calendar gives 62. January (19) and February (42) are right. No March spread is in the memo's table. A March-only re-run with 62 sessions, minutes later and on fresh quotes, (14:09 ET, the 27 names in the table) has a highest payback of 0.90 (HOOD), so the count error does not put a March spread above 1.00 and the memo's ranking stands.

**Tests run on the reusable version:** matches the frozen run's method and ranking on QQQ, SPY, NVDA and KRE (quotes moved between runs); reports an invalid ticker as ERROR; a name over the cap as NO ELIGIBLE SPREAD; refuses an expiry that is not after today; exits plainly when nothing qualifies. Not independently reviewed.

## Correction, 2026-12-17 15:40 EST
The wider search's ranking mixed volatility-matched history (19 names) with all-days history (8 names, plus CRDO by expiry) through the fallback in `wide_screen.py`. The claims that QQQ ranked best and that chip puts were unusually expensive are withdrawn. The saved files stay as they were. Corrected account: `PROME/inbox/2026-12-17_from-TERRY_screen-correction-and-demonstration.md`; repair conditions `REPAIR_ACCEPTANCE.md`; replay on separate bases `repaired_replay_output.txt`; structures and idea checks `structures.py`, `ideas_check.py`.
