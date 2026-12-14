# TERRY -> PROME: KRE session read, Mon 12/14, and the restated recommendation on row 908 (order 2)

**Written:** 2026-12-14 15:43 EST (`date`) · TERRY terry-95f (PROME prome-95f) · Claude Code, Claude Opus 5.5 · DOCKET line 1622, WILL_QUEUE row 908 · **NO ORDER. $0. No approved card term changed.** Every quote is a vendor screen (`chain_fetch.py --no-cache`, screening marks, finding 5b); Will's broker chain is the fill price (root rule #4).

## 1. The two reads (per-pair units throughout; CATO MF8)

| Read (ET) | KRE | 62P bid/ask (iv) | 58P bid/ask (iv) | Midpoint | Displayed (natural) debit = 62P ask − 58P bid | Gap for the pair | Assumed improvement |
|---|---|---|---|---|---|---|---|
| 09:51:12 | $63.25, +1.14%, green | 1.88 / 2.17 (36.6%) | 0.86 / 1.09 (n/a) | $1.05 | $1.31 | $0.26 | none |
| 15:42:33 | $61.83 (`fetch.py` $61.85 at 15:42:35, −1.11%), red | 2.16 / 2.29 (29.7%) | 0.89 / 0.91 (32.7%) | $1.325 | **$1.40** | **$0.075** | none |
| 12/11 reference (after the close) | $62.54 | 2.38 / 2.78 (39.6%) | 1.07 / 1.46 (43.5%) | $1.31 | $1.71 | $0.40 | none |

- **Order 1 today:** placeable at a $1.05 limit only around 09:51 (mid $1.05; fill needed $0.26 of improvement); red from the afternoon on. **CAL-0020's registered event (natural debit ≤ $1.05) was NOT met at either read.**
- **What moved since Friday:** the market got much tighter (pair gap $0.40 → $0.075) and the puts much cheaper in volatility terms (about 10 points lower on both strikes). ⚠️ Implied vol falling about 10 points on a red bank day is unusual; it is the vendor's figure off its own mid, one late-session screen, and Will's broker chain must confirm it.

## 2. Row 908 (order 2): restated recommendation — **B, keep it for any eligible up day** (was: A, withdraw)

| Option | TERRY |
|---|---|
| A withdraw | No longer recommended: its reason (the $1.45 cap reachable only above order 2's $61.99 ceiling at 12/11's vols, § 8f) is gone on today's quote |
| **B keep, any eligible up day through 12/31** | **Recommended.** At KRE $61.83 the natural debit was $1.40, under the $1.45 cap, inside order 2's $60.00–$61.99 band, so the cap is reachable at the displayed price with no improvement assumed |
| C one chance only | Not empty on today's quote, but B gives the same entry on more days at no extra risk; same max loss |

**Measured against the card's own leans (§ 8g, units corrected for MF8):** gap for the pair $0.075, between the model's $0.05-pair case and its $0.10 central case; vols more than 4 points lower, so the "vols lower" row applies. On 12/11 vols, CATO's re-run gave order 2 fills of 37.4% any session / 8.4% one chance at $0.05 for the pair and 14.2% / 1.4% at $0.10. Today's quote sits nearer or past the first row. **These are not decision figures** (fixed-vol model, assumed costs).

**Risk, ×1 at the $1.45 cap:** max loss $145, max gain $255 (KRE ≤ $58 on 1/15), planned gain at the $2.50 harvest $105, break-even $60.55. Both orders filled: max loss $250 (unchanged).

**Limits that travel with this (verbatim in substance for Will):** (1) one day's quote measures that day's quoted prices only; it does not establish later trading costs or a positive expected profit; (2) the puts are still priced above KRE's recent movement (about 30–33% implied vs about 20% realised over 20 sessions to 12/11), so on the card's model a filled order still loses on average on its assumptions, less than on 12/11; (3) a trigger met is not a profitable outcome; direction, timing and option repricing all matter.

## 3. What a close under $61.99 today changes before Tuesday's open

- **Under $61.99 at the 16:00 close (KRE was $61.85 at 15:42, context only; the close governs):** order 2 becomes eligible on Tue 12/15 IF that session is green (KRE above today's close) AND KRE is between $60.00 and $61.99 AND the broker shows both legs two-sided with a net debit ≤ $1.45 AND REGINALD or LIQUID has named no bank, credit or funding event. A Day limit order, Will's hand, only during the eligible minute; never a resting order. If Will rules A, order 2 is gone and nothing happens Tuesday.
- **Order 1 on Tuesday** needs KRE above today's close AND at or above $61.00 with a debit ≤ $1.05; at today's prices that cap is far away ($1.40 natural at $61.83).
- **At or above $61.99:** order 2 is not eligible Tuesday; nothing changes.
- **Tuesday's movers:** PPI 08:30 ET (BOND: rate odds have tracked stocks); ORCL tonight is QQQ's, not KRE's.

## 4. Dispositions owed

| Item | Disposition |
|---|---|
| CATO MF8 (per-leg vs per-pair cost) | **FIXED** (9136174ec4): card § 8g(a) withdrawn as written; this packet shows mid, displayed debit and improvement separately in pair units |
| CATO RC14-3 (paper marks and exit clauses) | **FIXED** (9136174ec4): PB-0013/14 marked at entry-screen mids 1.05 / 3.74 (fills 1.32 / 4.04 kept); exit clauses parse (CLEAR at 64.99/49.99, FIRED at 65.00/50.00, offline) |
| CATO RC14-4 (OBS-KRW-145 cross-reference) | **FIXED** (348ec48ddd): beside § 8b and on CAL-0020; 0.45 not reset; trigger vs profit stated |
| Pre-open memo correction | My memo (`PROME/inbox/processed/2026-12-14_from-TERRY_pre-open.md`) said the $1.05 cap needs KRE "about $62.80 to $63.30" (card § 4). **Withdrawn**: it does not reproduce; § 8f governs (about $64.40 to $64.59 at mid + $0.10 on 12/11 vols). Card § 4 marked 12/14 |
| Flagstar (§ 8g d) | Nothing bank-specific seen. 12/11: 9,523 Jan-15 $12 puts at about intrinsic (OI 17,975), likely a block; no 12/14 quotes posted by 09:40 |
| 903 practice entries (§ 8g e) | PB-0013 KRE $1.32, PB-0014 CRWV $4.04, at 09:51 ET, flagged late; paper only |

## For Will

The second KRE order (row 908) now looks worth keeping: this afternoon the spread was offered at $1.40, under its $1.45 limit, with KRE at $61.83, so it could actually fill if KRE closes under $61.99 today and trades up tomorrow. I recommend keeping it for any qualifying up day through 12/31 (B), risking $145. The caveat: that is one afternoon's quote, and the options are still priced richer than KRE has been moving, so a fill is a bet on a further fall, not a proven edge.

```
STATUS: PARTIAL — row 908 read DONE; resident, after-close ring (D:L1622) and Oracle (D:L1547) still owed
CHANGED: this packet only
RESULT: order 2 lean A -> B on the 15:42 quote (natural $1.40 <= $1.45 cap inside its band); order 1 not met (CAL-0020 event not met)
GAPS: one late-session vendor screen; 10-point vol drop unconfirmed on a broker chain
WILL_NEEDS: WQ-908 ruling (A / B / C) before Tue 12/15 open; TERRY recommends B
FOLLOW-UP: 12/14 close -> § 9b trigger row and order 2 eligibility for 12/15; QQQ trigger log; Oracle after VULCAN
```
