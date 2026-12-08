# Digest: KREW, QUBE and TERRY (read 2026-12-08)

These three desks keep no NEXUS brief. Nothing was edited. For KREW's observations log I used the committed `HEAD` version. I also looked at one uncommitted row that the live KREW session had added (OBS-KRW-105) through `git diff`, without changing it, and it is marked UNCOMMITTED below.

## KREW (KRE, the regional-bank ETF, as an instrument)

**1. HEADER.**
- The stamp at `AGENTS/KREW/STATUS.md:7` says "Last Updated: 2026-12-07 19:2x EST (closeout)", but line 3 already carries a 12/08 09:14 EST boot block.
- `git log` on STATUS gives 2026-12-08 09:21:45 -0500.

**2. DOMAIN / VIEW.**
- Domain: KRE as a traded fund. That covers direction, levels, odds, the fund's share count and its options. It does not cover bank credit, which is REGINALD's.
- View: "no directional edge beyond the base rate; one tested tail tilt" (:29). The odds moved "because the price did (v5), not because of new evidence" (:19).
- The open question is whether a large holder left the fund for good (the "exit leg"). The 12/08 share count, posted about 12/09, decides it (:3).

**3. CURRENT FIGURES.**
- KRE settled **$65.72 (−1.57%)** on 12/07 (Yahoo). Same day IWM −1.58%, KBE −1.57%, SPY −0.95% (:11, :19).
- Moving averages, 20/50/200-day: 70.08 / 70.60 / 71.03 [12/07] (:11).
- **Share count (State Street):** 58.50M → 45.50M on 12/04, a −22.2% fall, about $869M redeemed. It is the second-largest one-day fall since 2012 (:5, `THESIS.md:56`). The 12/07 count was 45.65M (+150,000, +0.33%) while NAV fell −1.76%: "no refill" (:3, OBS-KRW-103).
- **OCC options:** the Jan-22-2027 $60 put kept **37,729 of 38,601** contracts traded on 12/07 as open positions (98%), about $4.1M of premium. Expiry falls after the first January bank earnings (from 1/13). Whether the opener bought or sold cannot be read (OBS-KRW-104). On 12/07 across all lines, puts +69,992 and calls +21,601 (:3).
- **Short interest** was 112.7% of shares at 11/13, the 94th percentile since 2017 (:25). The test of it (Q29) came back INCONCLUSIVE, and the direction pointed to *better* returns after high readings.
- **Breadth:** 12 of 167 member banks were above their 50-day average (7%) [12/01] (:41).
- **Rate sensitivity:** KRE moves −0.046% per basis point of the 10-year over 63 sessions (12th percentile) [12/01] (:41).
- **UNCOMMITTED (OBS-KRW-105):** in the first six minutes on 12/08, KRE opened at 65.86 and faded to flat. The fade was small-cap-wide, and KRE did not lift as yields fell.

**4. LIVE CALLS AND THRESHOLDS.**
- KRW-01: a close at or below $65 by 12/31, **70%**. KRW-02: at or below $60, **15%**. KRW-03: at or above $68.32, **45%**. All three are v5 marks [12/07 16:33] and resolve 12/31, an immovable date (`PREDICTIONS.tsv`).
- Distances from $65.72: $0.72 to the $65 line, $5.72 to $60.
- `THESIS.md:55` says the view is wrong on any of these:
  - "a close above $68.54 within 5 sessions (… window ends at the 12/10 close)";
  - KRE rising on days when yields rise, more than once;
  - the share count staying down with price;
  - the KRE–KBWB correlation falling under 0.75 (it was 0.906 [12/01]).

**5. FORWARD (to about 12/29).**
- 12/09 morning: State Street's 12/08 count (the exit-leg verdict), on FOMC day.
- About 12/09: FINRA short interest. It does NOT include 12/03 (:15).
- 12/10: CPI. 12/10 close: the $68.54 window ends.
- 12/18: index rebalance and quarterly options expiry. 12/21: distribution expected but not announced.
- 12/23–24: the FINRA count that does include 12/03.
- 12/29: secondary reweighting. 12/31: KRW-01 to -03 resolve.

**6. CROSS-ROOT LINKS.**
- **R3 (credit) and banks:** price is the **same repricing** NEXUS already counts. KREW says so itself: "It says nothing about bank credit (REGINALD's)" (:19). Its credit-candidate test (Q28) came back **NO EDGE**, and it retired that candidate (:29).
- Two classes here are not price, but neither is a bank-credit vote:
  - **Fund flows:** the 13.0M-share redemption is a distinct class, but KREW's own read is "one large holder or a hedge unwind" (:19).
  - **Positioning:** the opening of the $60 put is a distinct class with no known direction.
- **R1 (rates):** since 2022, "KRE falls with real yields and rises with breakevens" (:31), so CPI and the FOMC transmit through R1, not R3.
- **Data lapse:** not mentioned anywhere in STATUS, THESIS or the instrument view.

**7. NEW TO NEXUS.**
- The $869M redemption and the refill test that resolves on FOMC morning.
- A new position of about 38k contracts in the Jan-22 $60 put, timed to bank earnings.
- Bank participation at 7%.
- Q28 retired the "credit spread widening predicts KRE falls" idea.
- REGINALD's view, as quoted by KREW (:35): "bank credit absent through 12/11 about 70%", and KRE at or above $68.32 by 12/11 about 40%.

**8. QUALITY FLAGS.**
- The line-7 stamp lags the 12/08 content.
- The relationship and participation figures are 12/01 vintage, though dated.
- REGINALD's "$6.77 above REG-T-01" uses the 12/04 close (it is now $5.72).
- § Next trigger (:92) still reads "Tue 12/08" for items already done.

**9. BRIEF VERDICT: No new brief.** Read `INSTRUMENT_VIEW.md` (3,441 B, written for TERRY, dated 12/07 16:34) plus the THESIS § 3 invalidators. Its flow and options classes are worth a look on cluster days.

## QUBE (QQQ, the Nasdaq-100 ETF, as an instrument)

**1. HEADER.**
- `AGENTS/QUBE/STATUS.md:3`: "Last Updated: 2026-12-08 09:1x EST".
- `git log` gives 2026-12-08 09:17:57 -0500.

**2. DOMAIN / VIEW.**
- Domain: QQQ as a traded fund, including QUBE's own read of options positioning.
- View: "still a range, roughly 640 to 700, the lower half likelier until Nvidia files" (:9).
- The drop is "chips plus one name" (Tesla), and "the stack does not fire" (:10). The stack is QUBE's four-family signal (price, positioning and volatility, credit, events); none of its families is a desk.

**3. CURRENT FIGURES.**
- QQQ settled **644.16 (−1.57%)** on 12/07 (Yahoo regular session). That is −4.2% over two sessions, −15.2% under the 10/06 high, and 0.6% above 640 (:7).
- **Moving averages:** 200-day 685.40; 50-day 696.29 and falling; 20-day 659.17, which broke (:12, :21, :75).
- **Who moved it, midday 12/07:** chips gave −1.30 points and Tesla −0.40 of QQQ's −1.83%. The other 82 names were "about flat" (OBS-QUB-086). NVDA was −5.72% (citing HENRY).
- **Volatility:** Nasdaq-100 implied volatility (^VXN) 32.44 [12/07]; 21-session realized volatility 42.3% (`THESIS.md:18`).
- **Positioning (run 6, 12/07 close):** net gamma NEGATIVE at both horizons, meaning dealers amplify moves. The flip point is **663–664**, with spot 19–20 points under it. Call wall 680; put wall 650, which spot is already under. This is a vendor-chain proxy because Cboe has been blocked since 11/20 (:25).
- **Volatility curve:** VIX3M/VIX 1.023 (23.80 / 23.26) (:76).
- **Credit family of the stack:** "UP (mechanical)". HY OAS 355 bp [12/04]; "the latest day widened 348 → 355. Not fresh tightening" (:77).

**4. LIVE CALLS AND THRESHOLDS.** All of these are QUBE's odds set before the 12/08 open (rule v1, `THESIS.md` v0, :15):

| Call | Line | Odds | Resolves |
|---|---|---|---|
| QUB-02 | close at or below **633.93** | **65%** | 12/31 |
| QUB-03 | close at or below **608.45** | **30%** | 12/31 |
| QUB-04 | close at or above **672.16** | **45%** | 12/31 |
| QUB-01 | close on 1/15 at or above 650 | 65% → **55%** | 2027-01-15 |

- QUBE's own caveat: "A judgment rule, not a calibrated forecast."
- What would invalidate the view (`INSTRUMENT_VIEW.md:25`): "a close under 640 on a day the 10-year is over 5.10 or high-yield spreads widen, before the Fed; under 608.45 the range view is wrong."
- The Nasdaq-100 reconstitution predictions are graded 12/11 and 12/22 (:52).

**5. FORWARD.**
- 12/09: Nvidia 10-Q and FOMC. QUBE re-reads the view after the 10-Q.
- 12/10: CPI.
- **Fri 12/11, after the close: Nasdaq-100 reconstitution announcement.** QUBE predicts "REMOVE … CoreWeave, Nebius" and ADD Anthropic (about 1.5%), Hilton, GM, Kimberly-Clark (:52). Effective 12/21.
- 12/17: Micron results.
- 12/18: quarterly options expiry.
- 12/31: QUB-02 to -04 resolve.

**6. CROSS-ROOT LINKS.**
- **R4 (AI):** supports it, but frames it as narrow (chips plus Tesla). It is the **same repricing** NEXUS counts.
- **R7 (concentration and volatility):** QUBE's negative-gamma read comes from the same vendor-chain family as HENRY's. Treat it as **not independent**.
- **R3 (credit):** QUBE's tests found **no credit signal** in QQQ once rebound age is removed (P9 closed by Q16, NO EDGE, :41). Its credit vote is "UP", which runs against NEXUS's "+7 bp in every tier". It is a label disagreement from a base-date artifact (the 11/20 peak), not a fact disagreement.
- **R1 (rates):** the down-invalidator is keyed to the 10-year above 5.10 (NEXUS has 5.01 [12/04]).
- **Tesla's −10%** is a non-AI single-name shock, "LIKELY the ended SpaceX merger talks" (:101). PROME has not named an owner.
- **Data lapse:** not mentioned.

**7. NEW TO NEXUS.**
- The 12/11 reconstitution is announced on the funding-deadline day, and the predicted CoreWeave removal is an R4 index-flow event.
- QQQ's own flip point (663–664) and put wall (650, already under spot).
- The narrow-breadth finding: 82 names flat on 12/07.
- Will's stated plan: "the trend continues lower; he expects a bounce first … and plans to add puts into it" (:11).

**8. QUALITY FLAGS.**
- **Internal contradiction:** :9 says "QUB-01 … 65%, pending the rule-v1 recompute", while :15 says it was re-marked to **55%**.
- :17 says "VXN UNAVAILABLE" although rule v1 later used ^VXN 32.44.
- The QQEW/QQQE equal-weight disagreement is unresolved (OBS-QUB-037).
- The 12/07 relationship readings were skipped (:114).

**9. BRIEF VERDICT: No new brief.** `INSTRUMENT_VIEW.md` (3,997 B, revised 12/08 09:16) already carries the view, levels, invalidators and unknowns. Mostly price, so mostly the same repricing.

## TERRY (trade construction and risk; owns trade cards)

**1. HEADER.**
- `AGENTS/TERRY/STATUS.md:3`: "★ CURRENT STATE — 2026-12-07 10:3x EST".
- `git log` gives 2026-12-07 13:42:46 -0500.
- Of the 132 lines, about 110 are an index of rotated blocks. The live state is lines 3–7, plus the risk unit at :119–120: $500 maximum loss per card, 1R = $250.

**2. DOMAIN / VIEW.**
- Domain: "Is this a good trade — timed, structured, sized, and survivable?" (`CLAUDE.md`). TERRY owns no thesis.
- Current posture: "NO ORDER. $0" (:3). Nvidia: NO CARD (:5). Gulf cards: NO CARD (:6).

**3. CURRENT FIGURES.**
- **Nvidia:** the Dec-11 130 straddle at $11.33 mid prices a ±8.7% move, at implied volatility about 91–95%. Realized volatility is 177% over 10 days and 127% over 20. TERRY's scenario move is about 7%, under the price (:5; 12/07 morning vintage).
- **CoreWeave (CRWV):** closed $45.23 (−5.65%) on 12/07, $2.77 under the $48.00 trigger. TERRY graded it on the card, §8p, at 12/08 09:2x.

**4. OPEN CARDS AND POSITIONS AT NEXUS ROOTS.**
- **IDEA-CRWV-AIFIN-NOV24** (CRWV Feb-19 40/30 put spread ×1, maximum loss $326.30) touches R4 and R3. It is APPROVED but NOT FIRED.
  - It fires on a green close at or above $48 *and* CoreWeave 5-year CDS at or above 1,200 bp.
  - The last close that can trigger it is **12/10**; it lapses at the **12/11 close**, inside the cluster.
  - TERRY recommends letting it lapse: "odds ordered about 0.01 (unscored)" (:4).
  - The pre-registered forecast CAL-0010 sits at 0.40 and resolves 12/11.
- **MGMT-KRE-PUTS-DEC03** (banks, R3) is a management card for Will's held puts: Dec-18 60P ×5, Dec-31 65P ×2, Jan-15-2027 25P ×1.
  - "Give-back" means selling to keep the gain if the move reverses. Here: a KRE close **at or above $68.32**, or a broker bid at or under $1.00 on the 65P or at or under $0.15 on the 60P.
  - Harvest: 65P bid at or above $3.00. "Will's choice" (`setups/INDEX.md:122`).
- **Other held lines in the position mirror** (`FORGE/STATUS.md`, 12/02 intraday, stale):
  - HYG Jan-15 76P ×2 (R3);
  - DIA Dec-11 509P ×1 (R1/R7, **expires 12/11**);
  - WAL Dec-18 70P ×2 and 65P ×4; VLY Dec-18 12P; **FLG Mar-19 10P** (Flagstar, R10); APO Dec-18 95P (private credit);
  - USO calls (R2);
  - Will's own short-dated QQQ options tagged 12/07–12/08 (`history/QQQ_POSITION_HISTORY.md` rows 78–83, fills UNKNOWN).
- **Open forecasts:**
  - CAL-0011: QQQ at or below 608.45 by 2/19, **0.45**;
  - CAL-0012: USO at or above $160 by 2/19, 0.35;
  - CAL-0014: **Arbor (ABR) declares all three preferred dividends by 12/31, 0.55** (R10);
  - CAL-0015: VIX February settlement at or above 25.91, 0.15;
  - CAL-0016: a source states Ghawar cut Saudi crude, by **12/18**, 0.15.
- **NEXUS's 12/08 packet is NOT answered.** `AGENTS/TERRY/inbox/2026-12-08_from-NEXUS_72-hour-cluster-tradeability.md` is still in the top-level inbox, not in `processed/`. No TERRY commit or STATUS line cites it. TERRY's 12/08 09:21 commit (8c932283d7) says: "Inbox: 19 packets left unconsumed this commit (drain pending Will's ordering)". TERRY's only later commit (a2a1dedf3d, 10:49) booked Will's QQQ captures. HENRY's 12/08 lapse packet to TERRY is also unconsumed; HENRY asks for no card.

**5. FORWARD.**
- 12/09: Cable One deal deadline (BROCK packet).
- 12/10: last CRWV trigger close. 12/11: CRWV lapse, DIA 509P expiry.
- 12/18: CAL-0016 resolves; WAL, VLY, APO and KRE 60P expire.
- 12/31: KRE 65P time stop at 15:00 ET; CAL-0014 resolves.

**6. CROSS-ROOT LINKS.**
- TERRY produces no evidence class of its own. It consumes NEXUS's.
- Will's book is concentrated in **R3/banks/R10** (KRE, WAL, VLY, FLG and HYG puts, APO) plus R4 (CRWV). It is one shared-falsifier cluster, the point NEXUS's effective-N count exists for.
- The cluster's **12/11** date is also the CRWV lapse and the DIA expiry.

**7. NEW TO NEXUS.**
- TERRY has gone silent on the cluster ask behind 19+ pending packets.
- The CRWV card dies inside the cluster window.
- The ABR preferred-dividend forecast (0.55) is a dated R10 test NEXUS could cite.
- Will is actively trading QQQ day options.

**8. QUALITY FLAGS.**
- **STATUS is stale against the card.** :4 says "The 12/07 close is NOT graded", but card §8p graded it NOT FIRED at 12/08 09:2x, and STATUS was not updated.
- The ~110 lines of rotation index bury the live state.
- `LAST_COMPLETION.md` is FROZEN at 9/14.
- Position marks are 12/02 intraday.
- The check-E substring defect in `ledger_sweep.py` is "STILL UNRESOLVED" (:7).

**9. BRIEF VERDICT: Yes.** TERRY's live state (open cards, forecast rows, which roots the book is exposed to) cannot be read from STATUS. A short brief, or a direct read of `SETUPS.tsv` CONDITIONAL rows plus open `CALIBRATION.tsv` rows, is the only reliable intake.

## CROSS-DESK

- **$68.32 is one line in three places:** KREW's KRW-03 (45%), REGINALD's reversal line (40% by 12/11, as KREW quotes it), and TERRY's give-back line on Will's KRE puts. A close there by 12/11 would move all three at once. They are one observation, not three.
- **Credit label disagreement:** QUBE's stack scores credit "UP (mechanical)" on HY 355 [12/04], against NEXUS's +7 bp R3 candidate. Same data, different base date (QUBE's base is the 11/20 peak). Neither KREW (Q28) nor QUBE (Q16) found a credit edge for its instrument.
- **12/07 was the same move in both funds:** KRE −1.57% and QQQ −1.57%, alongside IWM −1.58% and KBE −1.57%. It was broad beta, not a bank or AI event specific to either fund.
- **Dealer positioning:** QUBE's short-gamma read (flip 663–664) and HENRY's S&P flip (7,339) come from the same vendor-chain proxy, so count them as one.
- **Neither instrument desk models the data lapse.** Their odds run to 12/31 on price alone, which happens to fit NEXUS's "graded on prices alone" framing.
- **Most important:** 12/09–12/11 also resolves three things NEXUS was not tracking:
  1. KRE's fund-exit test (State Street's count, 12/09 morning);
  2. the Nasdaq-100 reconstitution, with CoreWeave's predicted removal (12/11 after the close);
  3. TERRY's CRWV card, which dies at the 12/11 close.

  TERRY, the desk that would act on any of them, has not answered NEXUS's packet. It is holding 19+ unread packets for Will to set the order.