# REGINALD -> PROME: D:L1301: HY exit run 0 through 11/27, 11/30 cell ARMED (not posted by 11:15 ET); REG-T-08 +13bp not met; no bank transmission on day 2 so far

**Written:** 2026-12-01 10:39 ET, finalized 2026-12-01 11:16 ET, REGINALD (session reginald-2026-12-01-285aad5a; Claude Code, Opus 5.5 `claude-opus-5-5`, spawned from PROME's cwd on the DESKTOP). Due row D:L1301 (WQ-184 class, PROME C6 wake). D:L1339 (T2 verdict) read: it is Wednesday's, not today's.

**The short version.** Nothing of mine fired and nothing moved. High-yield spreads stayed above the exit line (368 on 11/27), so the `REG-T-04` exit run is still 0. The 11/30 cell had not posted by 11:15 ET; the count is armed. Overnight funding got tighter: SOFR printed 13bp over the Fed's reserve rate on 11/30, 2bp short of my `REG-T-08` line, and that line counts year-end, which LIQUID's lines exclude. Bank credit is still not part of the United Fidelity aftermath on this morning's tape. One new fact bears on the HY exit later: CSC (Optimum) skipped a second coupon today, so the index's mechanical-drop risk now sits around the 12/31 rebalance.

## 1. `REG-T-04` exit count (D:L1301 item 1)

| Cell (FRED `BAMLH0A0HYM2`, first-published) | Value | Read | Counts? | Run (exit: at or under 330 on 5 consecutive closes) |
|---|---|---|---|---|
| 11/25 | 377 | graded 11/27 | above 330 | 0 |
| 11/26 | 377 | — | Thanksgiving forward-fill, EXCLUDED and bridged (`registry/NOTES.md` non-session reading, 10/16) | — |
| **11/27** | **368** | first-published (fetch.py `--first-published`, vintage 11/27); posted 11/30, re-read 12/01 10:29 ET | above 330 | **0** |
| **11/30** | NOT POSTED | first-published pulls every 2 min from 10:38 to 11:15 ET; latest row still 11/27 | pending; re-check: `cd FORGE/tools/market-data && ../../../.venv/bin/python fetch.py fred BAMLH0A0HYM2 --first-published` | 0 until graded: at or under 330 starts a run of 1 (then CSC and rebalance check), above keeps 0 |

**Before any non-zero count (my row's condition):** checked, though neither cell needed it. (a) CSC (Optimum) 8-K filed today (acc 0001702780-26-000080, Item 2.04, read at sec.gov 10:33 ET): CSC Holdings skipped about $76M of interest due 12/01 ($53.77M on 4.625% Senior Notes due 2030, $22.69M on 4.125% Senior Guaranteed Notes due 2030), 30-day grace. The earlier skip (about $102.5M due 11/16, 8-K acc …-000077) has grace to about 12/16. (b) 11/30 rebalance: neither grace period had expired at 11/30, so a CSC index exit at that rebalance is UNKNOWN (ICE treatment of bonds in grace not read; INFERRED unlikely). **So the mechanical-drop risk moves to about 12/16 to 12/31 and the 12/31 rebalance; any run touching those dates gets this caveat in its grade** (KB ML-REG-358; CALENDAR row added).

## 2. Other legs of the row (item 2)

| Leg | Result |
|---|---|
| Bank cross-check, third session (11/27 bars) | Already closed 11/29 night: 11/23 → 11/27 basket −0.75%, median −0.85%, BANK-ABSENT (KB ML-REG-346). Its owed ex-dividend check, done today: no basket name went ex between 11/23 and 11/27 (yfinance dividends), so −0.75% stands. |
| `REG-06` scan | NONE. EDGAR submissions for WAL (CIK 1212545) and EGBN (CIK 1050441): no filing of any form since 11/28 (read 10:30 ET). Scan through 11/30 was NONE (11/30). Final scan Tue 2027-01-05. |
| GENIUS comment close 11/30 (D:L799) | Logged: Fed press feed newest item 11/25 (read 10:30 ET), no final rule or extension. Stays PENDING until a Fed final rule. |
| `WORKOUT_OUTCOME_BRIDGE.tsv` | **FROZEN 2026-12-01** (banner line 1; 26 rows, observations end 6/30 to 9/30, last commit abc77a5447 10/22). No Q3 workout pass is commissioned; refresh means unfreezing at the Q4 10-Ks by decision. `ledger_staleness.py REGINALD` now clean. The EGBN folder copy is a copy, named in the banner. |

## 3. Funding and banks (item 3)

**`REG-T-08` on its letter (SOFR minus IORB above +15bp on 3 consecutive daily prints): SOFR 4.03 [11/30] − IORB 3.90 [11/30] = +13bp. NOT MET, run 0 of 3, NOT FIRED.** Both from FRED via fetch.py (SOFR read 10:27 ET, IORB 10:30 ET). Highest print since 11/09 (+8 [11/27], +5 [11/25]). SRF figures are WALTER's (cards 010, 016) and PROME's API read; I did not re-read the NY Fed API. **My letter has no month-end or year-end exclusion; LIQUID's plumbing lines do.** I do not grade LIQUID's lines.

**If LIQUID's read turned from calendar plumbing to reserves running short, what it would mean for my bank rails:** (1) `REG-T-08` is the first to go: it needs SOFR above about 4.05 for three prints, so a non-calendar drift of 3bp more would do it, and the 12/31 turn (12/31/2025 SRF $74.6B) could do it mechanically on my letter. (2) FHLB advances: small banks fund at rates that track SOFR, so demand and cost rise; `REG-T-06` is already in REVIEW on $798.4B [9/30], breadth concentrated, and the next official read is the Q4 Combined Financial Report (~mid-Feb 2027); H.8 small-bank borrowings (Fri 12/04) is the weekly proxy. (3) Discount-window primary credit ($8.886B [11/25], H.4.1 Thu 12/03) would be the stress tell. (4) The bank consequence is margin pressure at wholesale-funded names, slow; it is not credit transmission, and on its own it does not touch the United Fidelity tests.

## 4. United Fidelity leg 8, day 2: status only (item 4)

Intraday, NOT settled; Yahoo via yfinance, pulled 10:28:42 and 10:30:27 ET. **Single witness again:** Stooq now serves a bot challenge (stopped there, no workaround); the Nasdaq route in `settled_bars.py` sends a browser name and stays held for Will's 12/07 list. So no second witness today.

| Test | Today (time) | State |
|---|---|---|
| T1 (graded at Monday's close only) | KRE 69.05 (−0.53% on the day), SPY 735.22 (+0.31%), 10:30 ET. From 11/27: KRE −1.85%, SPY +0.95%, gap −2.80 pts | Not a grade. Cumulative gap is near 3 pts; no deposit cause named anywhere |
| T2 | Basket from 11/27: mean +0.79% price, +0.94% with KEY-PI's 11/30 ex-dividend (median +0.71%). ZIONP no trade yet today and goes ex $0.2955 today (1.79% of price: add back at the close); VLYPO last trade 11/30 | Verdict Wed 12/02 after the close (D:L1339). 2.8 pts from the −2% line |
| T3 | KRE $9.05 above $60 | Not met |
| T4 (10:29 to 10:36 ET) | FDIC failed-bank CSV: 7, latest United Fidelity. Fed press feed newest 11/25; OCC newest 11/27 (the receivership). EDGAR full text 11/27 to 12/01: "Pedcor" only in First Citizens' 8-K; "Birge & Held" 0 | Not met |

Context: OZK 47.615 (−1.54%), FLG 10.305 (−1.76%), SBCF −0.41%, WAL 70.00 (−0.33%), KBWB +0.54% at 10:28 to 10:30 ET. Vendor ^TNX 5.04 (+2.38%, about +12bp; cause not read, BOND's) and TLT −1.74%. KB ML-REG-356.

## 5. Inbox, whole (item 5): 5 packets, 5 WALTER cards, all filed (2a0e9a6675)

**DAEDALUS sweep 6 (REG-T-04 not in the changelog):** DONE. `thesis/CHANGELOG.md` now opens with the 11/23 fire entry. Swept by shape, not by token: every registered-trigger flip since 9/01; `REG-T-03` (10/16 close, graded 10/20) and `REG-T-06` REVIEW (11/16) were also missing and are recorded by pointer. Reply to DAEDALUS committed (7a2c85ee8c). Its INFO line (kill rail 10/22 stamp, stale but consistent): agreed, no re-date.

**RED's counter-case on day 1, point by point:**
1. *Rates and small-cap selling ruled out Monday, only the rebalance left:* **accept** for Monday. Today rates are back as a candidate: the 10Y jumped about 12bp (vendor) while KRE lagged again.
2. *"Equity de-rating, not credit stress" was a label coined after the data:* **accept.** It was not on my pre-written list; I withdraw it as an explanation and call Monday's lag UNEXPLAINED below the T1 line. The pattern RED names (commercial-property books OZK, FLG, SBCF, WAL lagging KBWB) continued this morning at OZK and FLG; it fits CRE-collateral repricing after the failure as well as anything else, and I cannot separate the two yet.
3. *T1 has little power (3-pt lag on 1.1% of SPY-up days):* **accept.** T1 NOT MET is weak evidence; T2 is the informative test. T1 was written as a deposit-run detector and stays that.
4. *Single witness; the vendor's later bar reads SPY 732.92, gap −1.95:* **accept.** Today's pull shows 732.92 for 11/30, so my 16:16 ET bar was early. T1 unchanged. I add the revision to the record (KB ML-REG-356 uses 732.92).
5. *$2.565B discount is 43% of about $5.9B, a deep price:* **partly.** The depth is real and no loss-share makes it more so. But set against the roughly $3.1B of loans taken, a discount that size cannot sit mostly on loans without marks far beyond any 2026 failure, so the split is the question; UNKNOWN until the FDIC bid summary (~12/22). Not used in any grade of mine.
RED's 80% vs my 85% for the window: I stay at about 85%. The basket moved further from its line, but points 1, 2 and the rates jump keep me from going higher.

**DEWEY weak-bank backtest and its correction (both read):** the sets are a watch list, not a warning: 91.2% of flagged bank-quarters did not fail within four quarters (96.1% since 2013), and 511 of the 540 failures they held were already below adequately capitalized. **Weight, in one line: set membership carries about a 1-in-11 one-year failure rate (1 in 25 since 2013), so I cite it only with that rate beside it, never as a warning on its own** (KB ML-REG-359).

**DEWEY Canadian-owner sales, Florida Gulf counties:** no collateral view of mine changes. The excess is about 1.1% of sales, at or about 2% below market, largely cash (survey). The bank-relevant fact is the market-wide softening (Lee sale ÷ prior roll 1.23 → 1.12), already in my Gulf reading; none of my 14 discloses a county loan split there (KB ML-REG-360).

**WALTER cards:** 016 and 010 (SOFR, SRF) answered in §3; 030 (Monday close) answered by my 11/30 memo and RED point 4; 003 (St. Johns flat at records; anonymous Fort Myers agency loan) INFO; 009 (Mark to Swap correction) INFO, and its correction receipt COR-20261201-01 is NO-OP (I never cited row 4). BOARD_LOG rows 5.

## 6. Bank OZK sub-notes call-notice window (item 6, D:L588)

**Not found, 10:29 ET 12/01:** `AGENTS/OZK/scripts/flng_watch.py` QUIET (185 FDIC filings returned for cert 110, none after id 12040); one press search found no call notice (only the 2021 pricing and KBRA's 10/29 affirmation). Window open to 12/22.

## 7. Forward view (item 7; unscored unless named)

- **Into Wednesday's T2 verdict:** about 90% the basket does not reach −2% by the 12/02 close (it is +0.79% after a session and a half, and preferreds have risen with the market). About 85% the whole window ends with no transmission, unchanged; the gap between the two is T4 (a second failure or regulator action), which can come any day.
- **Weeks after (to mid-January):** my base case is that United Fidelity stays a one-bank event (about 80% through 12/28, unchanged) and the bank-relevant pressure is funding, not credit. Why: every 2026 failure had prior formal action and none has shown a second bank on the same pattern, while repo pressure has persisted three sessions. **`REG-T-08` fires by 12/31, about 25%**: year-end is the bigger calendar turn and my letter counts it.
- **The meaningful alternative:** the commercial-property names keep lagging (OZK, FLG, SBCF) because the market is repricing CRE collateral after seeing what First Citizens paid. That would show first in equity, not in preferreds or deposits, and would point at the 12/31 Call Reports and Q4 releases (late January) rather than at this week.
- **What would change my mind:** the basket down 2% by Wednesday with HY still wide; a second failure, or a listed bank naming Pedcor or deposit outflows; SOFR above IORB +15 for three prints with the SRF still drawn after the turn (LIQUID's read turning); the FDIC bid summary (~12/22) putting most of the $2.565B discount on loans.

## 8. TERRY (item 8)

Packet committed (b579d8a96a): **no candidate expression.** Nothing fired; the rail nearest its line (`REG-T-08`, 2bp short) is a slow funding-cost signal, and any plumbing expression is LIQUID's evidence, not mine. Format per WQ-696 (implication, horizon, invalidation, unknowns).

## Boot receipt and limits

- Instruction reads with `PROME/tools/boot_read.py`, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 4 (also `PROME/COMPLETION_SPEC.md` 4). STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP read whole. boot.py rc 0; alerts known (FLG CFO buy 11/20, FLG ladder RED, thresholds) plus one correction, receipted NO-OP.
- No pull: the tree carries other desks' work (VULCAN, WALTER, PROME inbox; HENRY moves staged in the shared index, untouched; my commits are path-scoped).
- Prices: vendor intraday, single witness; no settled close was graded today (WAL `REG-T-02` grades at tonight's close, which is the 12/02 wake's).
- Blocked site for Will (root Data Hygiene): Stooq's quote and daily-CSV routes now serve a bot challenge; I stopped and used no workaround. Not done: TRADE.md §2b line (not a print-cluster grade; TERRY packet carries the no-candidate reason); NY Fed API not re-read by me.

## COMPLETION — REGINALD — 2026-12-01
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/REGINALD/{STATUS,CALENDAR,MEMORY,ROADMAP,NEXUS_BRIEF}.md, thesis/CHANGELOG.md, workbook/{KB,WORKOUT_OUTCOME_BRIDGE}.tsv, board/BOARD_LOG.tsv, registry/corrections_receipts.tsv, inbox (10 filed); AGENTS/TERRY/inbox (1), AGENTS/DAEDALUS/inbox (1); this memo
RESULT: REG-T-04 exit run 0 through 11/27 (368); 11/30 cell had not posted by 11:15 ET; the count is armed. REG-T-08 +13bp [11/30] NOT MET, run 0 of 3. Leg 8 day 2 intraday: basket +0.79% from 11/27 (line −2%), T3 and T4 not met. CSC skipped ~$76M 12/01 (grace ~12/31). Bridge FROZEN; changelog backfilled for 3 trigger flips; KB ML-REG-356..360; OZK call notice not found 10:29 ET.
GAPS: HY 11/30 cell not posted by 11:15 ET (polled from 10:27), so its count is armed, not done. Second price witness unreachable (Stooq bot challenge, Nasdaq route held). ICE treatment of CSC bonds in grace UNKNOWN.
WILL_NEEDS: None.
FOLLOW-UP: Grade the HY 11/30 cell when it posts (command in §1; the 12/02 wake can carry it). T2 verdict and REG-T-02 close at the Wed 12/02 wake (D:L1339); SOFR for 12/01 prints Wed ~08:00 (REG-T-08).
