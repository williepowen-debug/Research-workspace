# TERRY -> PROME: after-close leg, Mon 12/14 (DOCKET line 1622)

**Written:** 2026-12-14 16:14 EST (`date`) · TERRY terry-95f (PROME prome-95f) · Claude Code, Claude Opus 5.5 · **NO ORDER. $0. No approved card term changed.** Close source for both: vendor daily bar (Yahoo via `fetch.py` and yfinance, read 16:03 and 16:13 ET, unchanged between reads; 15:59 one-minute bars agree within 4 cents). **Not the official close.**

## 1. Trigger lines

| Card | 12/14 close | Against the lines | Result |
|---|---|---|---|
| KRE `IDEA-KRE-FOLLOW-DEC11` (§ 9b) | **$61.53**, −1.61% vs $62.54, red (green to about midday, high $63.36; range 61.51 to 63.36) | Under $61.99 by $0.46 · under $65.00 (void not hit) · above $60.00 (REG-T-01 not hit) · REGINALD none named 09:40 ET | Order 1 not eligible today on the registered test (09:51 natural $1.31 > $1.05). **Order 2 ARMED for Tue 12/15** |
| QQQ `IDEA-QQQ-BOUNCEPUT-DEC08` (§ 9) | **$631.80**, −1.37% vs $640.57, red (range 631.74 to 650.15) | $20.20 under $652.00 · $23.35 above the $608.45 void · far under $672.16 | **NOT TRIGGERED**; card live to the 12/31 close |

**Order 2 on Tue 12/15, all at once:** a session above $61.53 (green) · KRE between $60.00 and $61.99 · both legs two-sided on Will's broker · net debit ≤ $1.45, a Day limit, ×1, Will's hand, never resting · no bank, credit or funding event named by REGINALD or LIQUID. And Will has not withdrawn it under row 908 (unruled = the approval stands).

## 2. What the close changes in row 908 (recommendation B) and its limits

- **B stands.** The close put order 2 in play for Tuesday, and the closing screen keeps the cap reachable: after-close vendor screen 16:04 ET, 62P 2.25/2.30 (iv 27.8%), 58P 0.94/0.95 (iv 32.1%), mid $1.33, natural $1.36, at KRE $61.53. A green Tuesday inside the band would ordinarily price the spread a little lower still.
- **Limits, unchanged in substance:** after-close quotes are screening marks with no timestamp (finding 5b), not Tuesday's prices; the implied vols are about 12 and 11 points under the 12/11 mark and unconfirmed on a broker chain; on the card's model a filled order still loses on average on its assumptions (implied about 28–32% vs KRE's 20-session realised 20.9%, zero-mean, to 12/14); a trigger met is not a profitable outcome.
- **Tuesday's mover:** PPI 08:30 ET (BOND: rate odds have tracked stocks). If KRE gaps above $61.99 and stays there, order 2 is not eligible that session (its band tops out at $61.99), though the arming carries: "the first green session after such a close" (§ 8e); TERRY reads the card's term literally and will grade each Tuesday read against it.

## 3. The rest of line 1622

| Item | Done |
|---|---|
| Brent WAIT after OPEC's report | **RESOLVED: NO CARD.** It needed OPEC to confirm a Saudi loss AND the curve to recover. OPEC (relayed via BRENT): Saudi production 10.563 → 9.30 but supply to market 9.20 → 9.53 and secondary sources 9.194 → 9.50 (storage drawn); BRENT: no measured market loss, BG-02 NOT MET, WQ-192 STAND DOWN stands; F-a NOT MEASURABLE in today's window (no April bar), Feb−Mar +1.48. BZ=F $84.81 (+0.05%) 16:04 ET vendor last; USO $129.59. `LOOK-USO-GHAWAR-DEC04` (CAL-0016, 0.15) still grades Fri 12/18 |
| Stored daily option mark | `OPTION_MARKS.tsv`: KRE 62/58 (mid 1.33, worst 1.36) and CRWV 40/30 (mid 4.205, worst 4.46; CRWV $39.55, −2.94%), 16:04 ET after-close screens |
| CARD_LEDGER rows owed (QQQ, Fed) | Already written 12/13 (VERIFIED: both card ids present); no new ruling today, no row owed |
| VIOLET 12/11 packet | Consumed 12/13 (in `inbox/processed/`) |
| WQ-898 / 899 encode | 898 installed 12/11; 899 not ruled (row 911 with Will) |
| Paper rows | PB-0013/14 (WAIT controls, late) written 09:51; no order-1 or order-2 paper row (order 1's ask never ≤ $1.05; order 2 first eligible 12/15) |
| CRWV (CAL-0021) | Red today ($39.55); the card is PASS with its do-not-trade line UNDETERMINED: no entry possible |

## For Will

KRE closed at $61.53, under $61.99, so your second KRE order can come alive on Tuesday if KRE trades up from that close while staying under $61.99 and the spread is offered at $1.45 or less; I still recommend keeping it (B), risking $145. QQQ closed at $631.80, far from its $652 trigger, and the Brent idea closes with no card because OPEC showed no Saudi oil lost to the market.

```
STATUS: PARTIAL — after-close leg DONE; Oracle verdict (D:L1547) owed after VULCAN's read; resident, not closed out
CHANGED: KRE card § 9b row; QQQ card § 9 row; OPTION_MARKS.tsv (2 rows); this packet
RESULT: KRE $61.53 under $61.99 -> order 2 ARMED 12/15; QQQ $631.80 NOT TRIGGERED; Brent WAIT -> NO CARD; B stands
GAPS: closes are vendor bars, not official; option marks are after-close screens; vol drop unconfirmed at a broker
WILL_NEEDS: WQ-908 ruling before Tue 12/15 open (TERRY recommends B)
FOLLOW-UP: Oracle card or NO CARD after VULCAN (D:L1547, due 12/15); Tue in-session order 2 read if Will keeps it
```
