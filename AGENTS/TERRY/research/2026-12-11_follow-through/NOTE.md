# WQ-898 C applied, 2026-12-11 after the close — which instruments pass the two-part test, and the priced choice for each

**Session:** terry-5b-898 (PROME prome-5b wake, Will RULING packet at a dark owner), Claude Code, Claude Opus 5.5. Written 17:0x EST from `date`. **No order, $0.** Rule: `RISK_SCORING.md` § 1b, Follow-through (commit `000638c346`).

**Quotes:** every price is the 12/11 regular-session close (Yahoo via `FORGE/tools/market-data/fetch.py`, read 16:55–16:57 EST) or a vendor option screen fetched 16:55–16:57 EST after the close (`chain_fetch.py`; no quote timestamp; screening marks, not fill prices, durable finding 5b). **Before any order: re-price both legs on the broker chain in the session, and read the day's colour live.**

## The test, instrument by instrument

| Instrument | Part 1: dated earlier view | Part 2: price moved its way | Result | Choice |
|---|---|---|---|---|
| **KRE** | ✅ Will's puts (65P ×2 bought 9/30; RH Mar-19 60P by 12/10); PB-0004 (7/30); TRY-COND-KREADD (9/30) | ✅ PB-0004 +145% on paper; 65P mid $3.70 vs $1.69; KREW odds 8% → 30% | **Holds** | Card `IDEA-KRE-FOLLOW-DEC11`: **WAIT**, order at ≤ $1.05 on a green session |
| **CRWV** | ✅ `IDEA-CRWV-AIFIN-NOV24` (11/24); LIQUID 11/24; Will's 44.5P | ✅ Will's 44.5P $3.75 in the money at the close (cost $2.50) | **Holds** | Card `IDEA-CRWV-FOLLOW-DEC11`: **WAIT** (loan source, IR date, $3.25 cap) |
| **WAL** | ✅ Will's Dec-18 65P ×4 (10/07) and 70P ×2; REG-T-02 FIRED (REGINALD) | ✅ WAL $61.65: 65P intrinsic $3.35 vs $1.71 basis; 70P $8.35 vs $2.76 | **Holds** | **PASS** (below) |
| **VIX (fade)** | ✅ VIOLET's fade view (12/10 packets) | ✅ VIX 26.23 [12/10 official] → 23.25 [12/11 tick]; VIOLET raised ≤23 odds 45% → 50% | **Holds** | **PASS** (below) |
| **QQQ** | Will's RH QQQ 640C dated 12/11 (bullish); `IDEA-QQQ-BOUNCEPUT-DEC08` (bearish after a bounce) | ❌ The 640C closed $0.57 in the money against $4.00 cost (12/10 capture, FORGE D-114): not in profit. The put card's view needs a fall; QQQ rose +1.26%. QUBE retired its range view 12/11 (TERRY 16:2x read). | **Fails part 2** | none owed; the put card stands as written |
| **USO / Brent** | ✅ USO WORTH_A_LOOK rows; PB-0012 (Ghawar ghost) | ❌ USO $128.87, −5.47% on 12/11: moved against the crude-up views | **Fails part 2** | none owed; TERRY's 16:2x WAIT for MOMR 12/14 stands |

Not considered tonight: instruments with no dated view moved on 12/11 by TERRY's 16:2x read (APLD, CABO, the Fed card, the AI-downturn market).

## WAL — priced, PASS
- **Cause:** REG-T-02 fired (REGINALD's registered WAL gate); WAL $61.65 [12/11, −2.17%]; same equity-only fall as KRE (REGINALD 12/11).
- **Why it deserves consideration:** the earlier views are in profit; same claim as the KRE card.
- **Cost:** WAL Jan-15-2027 puts (vendor 16:57 EST): 60P 1.60/2.45 (OI 140), 62.5P 2.60/3.60 (OI 34), 57.5P 0.90/1.95 (OI 8). A 62.5/57.5 spread: mid $1.67, worst cross $2.70, so **crossing costs $1.03 over mid (62%)**, against $0.40 (31%) on the KRE spread for the same bet.
- **How it can lose:** as KRE, plus WAL's Q4 print, date not read from the issuer.
- **Recommendation: PASS.** Two left-column reasons: the instrument costs too much for its payoff (the spread cost above), and the event date inside the tenor is not taken from the issuer. The bet itself is expressed in KRE. Holding the same bet is not the reason.

## VIX fade — priced, PASS
- **Cause:** VIOLET: 12/10 was a correlation shock that credit joined modestly; the surface began fading 12/11. One of her five invalidators is met (HY 376 [12/10]).
- **Cost:** VIX Dec-16 options (settle on the Wednesday morning settlement; December future settled 23.2551 on 12/11): 23P 1.20/1.38, 21P 0.36/0.48 (vendor 16:57 EST). A 23/21 put spread at the worst cross is **$1.02 to win $0.98**: it needs better than 51% odds of a settlement at or under $21.98.
- **Recommendation: PASS** on cost against payoff: VIOLET's own odds are about 50% for **23 or lower**, so the odds of 21.98 or lower are lower than that, under the 51% the price needs. A wider or cheaper strike changes the numbers, not the verdict, at her odds.

## What carried from the record, and what did not
- KRE and CRWV are the first two cards written under WQ-898 C; each reaches Will as a priced choice with its WAIT reasons named, as the rule requires.
- Construction rule #23 on KRE: the earlier views were credit bets; the fall is equity-only; the driver is NOT KNOWN. The card rests on KREW's odds as unproven edge, size ×1 (×2 option), N_eff 1.
- ⚠️ Instrument note: `ledger_sweep.py` reported CLEAN while `SETUPS.tsv` had a new row joined onto the line before it (the file lacked a trailing newline before the append). TERRY split it by hand before commit; check D did not see it. Recorded here; no new check proposed.
