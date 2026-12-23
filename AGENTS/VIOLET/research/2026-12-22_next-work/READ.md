# Credit alert wording, usefulness of a pricing study, single-stock data check (2026-12-22 evening)

Will's scope, 19:56 ET: clarification, feasibility and planning only. No study was run and no new data fetched.

## 1. The credit alert

**New label:** "VIX up more than 30% over five sessions; HY spreads widened no more than 25bp over the same five." Every report shows both changes. Trigger, data basis and routing unchanged. "Credit flat" is dropped because it was read as "calm credit": the 11/05 fire had HY +22bp, to a 2026 high.

| Fire | VIX | HY | Sent | What recipients recorded |
|---|---|---|---|---|
| 11/05 close | 17.20 to 28.18 (+63.8%) | 326 to 348 (+22bp) | 11/06 10:29 ET | RED: no weight or trigger state moved. HENRY: no line changes |
| 11/17 close | 19.46 to 25.46 (+30.8%) | 330 to 343 (+13bp) | 11/18 10:39 ET | HENRY: gamma context, "Investment implication: none new", no TERRY packet |

**Priority: I propose orange, with red kept for the acute case. NOT applied; Will's call.** **[RULED B, STAYS RED, 20:14 ET 12/22, replacing A of 20:13; HENRY and RED had not assessed losing the push: `PROME/proposals/2026-12-22_wq961-RULED.md`.]** Red means act now. This alert cannot be graded before the next session, because the HY figure is published a day later, and neither fire changed what HENRY or RED did. In both, the inversion row (red, gradeable the same evening) had also fired, so urgency was already carried. **The cost:** orange goes in the NEXUS brief rather than a separate sent file, so HENRY and RED would see it at their next read. A fire without an inversion would lose its push. Two cases only; neither recipient has been asked.

## 2. Would a cheap-versus-expensive study help TERRY? Not enough to plan it

**What 12/18 already gave TERRY:** after VIX under 0.70 of trailing realized volatility, the market outran VIX in 1 of 12 cases (0 of 5 from VIX 15 to 21). The filter was chosen after seeing the day; 12 and 5 are small. TERRY used it to say WAIT on the February VIX 25/35 call spread.

**The one decision an extension could touch:** whether that row's re-price condition ("S&P realized volatility holds above about 18 into the first week of January") is the right one. It fails on two counts:

1. **The condition is faulty, and it is mine** (packet of 12/18). A 20-session window still holds December's large moves. If the S&P did not move at all from 12/23, it would read 19.2 on 1/04 and 18.0 on 1/08 (`trigger_check.py`). It would look met in a dead calm market. That needs a correction, not a study. Sent to TERRY.
2. **A study could not settle the decision.** The spread pays on the February settlement (25.91 or more, TERRY 15%). Our futures history has 155 monthly expiries with an entry about six weeks out; only **10** had VIX at 14 to 22 with realized volatility over 18. At 15% that is one or two wins expected. Counted without looking at outcomes.

A broader study over all months could still describe S&P volatility pricing. That is a finding about the index, not evidence that this or any option trade would pay, and I can name no other TERRY row it would change. **No plan written.**

## 3. Index versus single-stock volatility: what existing history supports

| Need | What we have | Verdict |
|---|---|---|
| Single-stock implied volatility, market-wide | Cboe's VIXEQ, built from constituents' own options. Daily history from 2014-06-19 on the History-file path we already use (KB-VIO-320, -321, read 10/10). Not saved in the repo; coverage since October not re-read | **Supported.** About 3,146 sessions: 42 separate one-month windows before 2018, 107 since |
| Index implied volatility | VIX, Cboe History | **Supported** |
| Our `constituent_vol_est` column | VIX divided by the square root of COR1M | **Excluded: circular** (KB-VIO-180) |
| Volatility by company or sector (chips against the rest) | Scattered chain snapshots (CRWV, a few TERRY names); a few quotes for Apple and Amazon indices from a Cboe service that now refuses us | **Not supported** |
| What single stocks then did, 2014 on | Vendor closes for today's S&P members only | **Falls short:** no record of past membership, so survivors flatter it |

**Also checked, 20:08 ET (a fuller file search; verdict unchanged):** daily option chains for the KRE fund (KREW) and the QQQ fund (QUBE) since 12/02, and one TERRY snapshot of 18 tickers on 12/17. The two series are funds, not single stocks, and hold about three weeks.

**Two limits on any study.** VIXEQ, VIX and COR1M are tied by arithmetic, so the VIXEQ/VIX ratio may be the low-correlation lead again under another name; the first check must be how much it differs from COR1M. And a gap between the two can close by single stocks calming as easily as by VIX rising.

**What it could answer:** when single-stock volatility is high against VIX, which side moves to close the gap over the next month? **What it could not:** which stocks, or whether any option trade pays.
