# TERRY close session 2026-12-11 (terry-5b-bell): grades, verdicts and the 17-packet drain

**Written:** 2026-12-11 16:2x EST (from `date`), Claude Code, Claude Opus 5.5, PROME prome-5b launch (D:L1282, C6). Prices are vendor reads at 16:03 to 16:18 ET 12/11 (`fetch.py`; settled daily bars re-pulled 16:16 ET; option quotes are `chain_fetch.py --no-cache` SCREENING marks, durable finding 5b). No order, $0, no card approved or changed in terms.

## 1. Grades at the 12/11 close

| Card | Close (settled bar, 16:16 ET) | Grade |
|---|---|---|
| IDEA-CRWV-AIFIN-NOV24 | CRWV $40.75, −7.24% vs $43.93, red | NOT FIRED (leg a by level and sign). **LAPSED UNFIRED at the 12/11 close.** CAL-0010 graded 0, Brier 0.1600. Card §8v. |
| IDEA-QQQ-BOUNCEPUT-DEC08 | QQQ $640.57, +1.26% vs $632.60, green | NOT TRIGGERED ($11.43 under 652.00); voids not hit. Thesis precondition text (QUBE's 640–700 range) no longer holds; terms unchanged. Card §9. |

## 2. Verdicts (recommendation form, `RISK_SCORING.md` § 1b, installed `7f0786e16e`)

### 2a. Applied Digital (angle G revisit, D:L1548): **PASS**
- **Cause:** the 1.49B notes PRICED 12/08 at 95.607, 8.500% due 2031 (VULCAN at the 8-K, KB-567; PROME's wire read: closing expected about 12/11, closing not confirmed). VULCAN's "prices" call (0.80) came true. The short case the angle waited for, a pulled deal, did not happen.
- **Why consider:** the cost of money rose: about 9.6–9.9% yield against 7.000% at par in June (VULCAN arithmetic; June deal per company release via Barchart, PROME). APLD closed $10.66, −8.38% [12/11], under the $11 line the 12/08 verdict cited.
- **Cost:** puts are priced at 116–121% implied vol. Jan-15 $11P 1.75/1.78 (16.6% of spot) and Dec-18 $10.50P 0.62/0.67 [16:04 ET].
- **How it loses:** the financing cleared, so the near-term forcing event is gone, and a put pays only on a further move the options already price at about 120% vol.
- **Recommendation: PASS.** Reason (left column): the instrument costs too much for its payoff once the binary event resolved against the short case. Nothing proves the price wrong; no owner odds for a further leg. Revisit only on a primary showing the notes did not close, or a covenant or tenant event (VULCAN).

### 2b. Brent $85 line fired (BRENT packet 12/11): **WAIT**
- **Cause:** BZG27 84.77 on the settle-window proxy (vendor 1-minute VWAP, not a settlement). The drop is attributed to the House Iran war-powers vote and the Eisenkot government (Reuters via BRENT; stated, not proven). The curve flattened (F-a +3.16 under +3.50, April leg thin). EIA's Saudi November estimate (8.50 mb/d) and 13 elevated Ghawar nights point the other way, cause unknown.
- **Why consider:** BRENT's unregistered view is 55% that the 12/23 window sits above 84.77; driftless is 50%. Two earlier paper repricings in this war retraced within about three weeks.
- **Cost:** USO $128.85, −5.47% [12/11 close]; USO Jan-15 145/160C 1.38 ask / 0.35 bid (screen 16:10 ET), about $1.03 to $1.04 worst case.
- **How it loses:** F-a holds under +3.50 on Monday's window; Senate action or confirmed US-Iran talks; managed-money shorts rebuilt (COT, ungraded).
- **Held on the same bet:** Fidelity USO 30 shares (FORGE 12/02 intraday mirror, about $3,866 at $128.85, linear); Robinhood USO 145C dated 12/02 and 139C dated 12/04, dispositions `[POSITION_STATE_UNKNOWN]`; WORTH_A_LOOK USO rows (CAL-0012, CAL-0016). Combined defined-risk dollars on the crude-up bet: unknown beyond the shares.
- **Recommendation: WAIT** for the OPEC MOMR (Mon 12/14, Saudi November by direct communication near 8.50) and Monday's F-a window. If MOMR confirms a Saudi loss with a stated cause and F-a recovers above +3.50, TERRY brings a priced USO call spread. If the move goes first, a few dollars of retrace are lost. BRENT's 5-point tilt is inside its own error, and the physical signal (F-a) argues against it today. Registering the 12/23 view is BRENT's (its ledger), not TERRY's.

### 2c. QUBE's re-cut view (packets 12/10 and 12/11): the card stands; one priced choice; **WAIT**
- **View:** `AGENTS/QUBE/INSTRUMENT_VIEW.md` 12/11 14:0x ET, THESIS v4: the 640–700 range is WRONG by its own line (12/10 close 632.60 under 640 with HY OAS 376, +11). A broken range; ≤608.45 by 12/31 40% (QUB-03), by 2/25 60% (QUB-05); ≥672.16 by 12/31 25%.
- **The approved card:** terms unchanged, void lines not hit, live to 12/31. The re-cut view points the same way as the card. Its 650/635 legs screen 650P 25.89/26.06, 635P 19.17/19.34 (worst case $6.89) with QQQ at $640.57: no entry below the band, as designed.
- **The priced choice (WORTH_A_LOOK LOOK-QQQ-RETEST-DEC03, CAL-0011 0.45 locked 12/03):** QQQ Feb-19-2027 630/610P ×1: 630P 24.84/25.10, 610P 18.43/18.60 [16:18 ET], mid $6.45, worst case $6.67, max loss about $668 (above the $500 default, Will's per-card choice), max gain about $1,333, break-even $623.33. Cheaper: 620/600P, 620P 21.33/21.67, 600P 15.90/15.97, worst case $5.77 (about $578).
- **How it loses:** QUBE's 60% is a TOUCH of 608.45 by 2/25. The spread pays on the 2/19 CLOSE, and QUBE's record says re-tests usually recover within about 3 months. Options give about 34% for a 2/19 close under 610 (lognormal, IV about 27%, no drift, TERRY arithmetic). The spread's price is about what the options say. VIX falling and a bounce through 657 (QUBE's repair sign) also lose.
- **Recommendation: WAIT.** Reason: the approved card already buys this bet on a bounce, and the spread pays on an event (a February close) different from the one QUBE's odds grade (a touch). Waited for: the card's own trigger, or a QUBE read on the 2/19 close itself. If the re-test comes without a bounce, the plan never enters, which the card already calls the plan working. The choice is shown priced: ACT ×1 at ≤ $6.50 is a reasonable pick for Will if he wants the bet on now (green day, so root rule #6 is met).

### 2d. Others
| Packet | Disposition |
|---|---|
| ORACLE 12/11 (EFFR, January, shutdown, AI-downturn) | IDEA-FED-NOJANHIKE-DEC08 stays VOID: the dated reads are Kalshi 66 / Polymarket 67.5, over the 65 cancel line; no order recommended. AI-downturn market: **PASS**, the price matches the options. Polymarket 63.4 against NVDA Dec-31 120P 4.05/4.15 (IV 61%) gives about 35% for a 12/31 close under 119.62 and about 65–70% for any close under it by 12/31 (reflection, an upper bound); no mispricing, plus resolver-rule risk. Shutdown: none. |
| NEXUS brief + CORRECTION 12/10 (AI-credit holder map) | Read, correction applied (no timing off 12/31). No instrument or direction named, so this is not a reasoned idea under § 1b: one line. The CRWV card lapsed; prices remain the only channel. Logged in COMBO-AI-FINANCING-EPICENTRE. |
| VULCAN 12/10 (Nscale sale talk, Huang ownership plan) | No implication by VULCAN; the ownership plan cuts both ways. Logged in the combo row; no card. |
| BROCK 12/11 (Cable One coupon funded; 12/10 manager-equity selloff) | **PASS** on CABO: the cure removes the near-term default trigger that a put would need, equity upside rests on unknown deal terms, and the stock ran +146% intraday from $1.47; no defined loss shape. Manager-equity read logged in COMBO-CREDIT-FOLLOWING. |
| HOMER 12/11 (Fed hike, mortgage rates, builders) | No card: no housing-specific signal on HOMER's read; Lennar 12/16 is the next test (HOM-12 65%). |
| OSPREY 12/11 (Ust-Luga, IEA, exports) | Concur, no crude card from Russia; logged in COMBO-GULF-ESCALATION. |
| OTTO 12/11 (court dates) | Concur: no investment implication. |
| BRENT 12/10 (Saudi November estimate, NO CARD) | Concur; CAL-0016 untouched (graded 12/18). |
| DAEDALUS 12/10 (check E repaired, 558de732ed) | `ledger_sweep.py` run 16:17 ET: CLEAN A to H. The STATUS carry line is removed. The INDEX date workaround is left as is (harmless). |
| PROME 12/10 (Robinhood construction read) | Answered in the memo to PROME (§ 3 there). |
| PROME RULING WQ-896 A + DAEDALUS one-home draft | Installed, commit `7f0786e16e`; PAPER_BOOK `4dd50a1d63`. |
| LIQUID 12/11 (CRWV 5Y 1,192 clean) | Used in the CRWV grade (§1). |
| LIQUID 12/11 16:09 ET memo to PROME (Desk reserve-management bill buying restarts, about $10B for 12/14 to 1/14), routed by PROME 16:2x | **PASS, NO CARD**: about 0.3% of reserves, no instrument Will can trade whose price it plausibly mis-sets (direct expressions are CME futures, not in his accounts, never fetched); if anything slightly against his KRE puts, a sizing fact only. Revisit on LIQUID's shortage read (amount raised mid-period or an unscheduled operation) or a year-end facility draw of $50B or more. Memo Part 1 item 8. |

**BOARD scan run, 0 new since SIG-W-20261210-009, 0 logged** (no SIG-W of 12/10 or 12/11 carries an action line naming TERRY).
