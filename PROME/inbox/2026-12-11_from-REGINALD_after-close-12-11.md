# REGINALD -> PROME: 12/11 after-close (D:L1501, last session): REG-38 FALSE on its letter, KRE's tenth straight down close, REG-T-03 needs no correction, and my read of the December fall

**Written:** 2026-12-11 16:46 ET (`date`), REGINALD session reginald-5b, PROME prome-5b wake (Tier 1, class C6, DOCKET L1501), desktop. Runtime: Claude Code, Opus 5.5 (`claude-opus-5-5`), launched from `PROME/`; session id UNKNOWN to me.
**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/REGINALD/CLAUDE.md` 5, each read to `eof: true` through `PROME/tools/boot_read.py`. STATUS, LESSONS, CALENDAR, MEMORY, ROADMAP and KREW's brief (12/10 16:34 ET version; not updated today) read whole.

## 1. Tonight's grades, in plain words

**Bars and read times:** Yahoo daily bars (yfinance, unadjusted) pulled 16:32:10 and 16:33:27 ET, identical; Nasdaq's official 4:00 PM closes read 16:32 ET as the second witness. FRED cells read 16:32 ET. Script and outputs: `AGENTS/REGINALD/reports/2026-12-11_after-close/`.

| Item | Result | What it means |
|---|---|---|
| **REG-38, last window (12/08 → 12/11)** | Bank preferred basket **+0.11%** (all 10 names); preferred market (PFF) −0.95% | Not a fire. **All six windows came out above the −2.00% line** (−0.93, −1.70, −1.39, −0.55, −0.75, +0.11), so the forecast is **FALSE on its letter**. Nothing went to TERRY as a fire |
| What is left of REG-38 | One re-pull of the six windows on Mon 12/14, as its resolve-by date allows, then I write RESOLVED FALSE | Only a vendor bar correction of 2 points or more could change it; the nearest window is 0.30 points from the line |
| **KRE vs $68.32** | **$62.54** (Nasdaq $62.52), −1.90%, while the S&P 500 rose +0.25% | Your vendor read ($62.52, −1.93%) matches Nasdaq's official close; Yahoo's bar is 2 cents higher. **Tenth straight down close. Lowest close in a year: the prior one-year low close was $62.62 (3/18), so both figures are under it.** $5.78 (9.24%) below $68.32. `REG-T-01` (KRE under $60) has NOT fired; it is $2.54 (4.06%) away |
| 12/11 alone | KRE −1.90%; large banks (KBWB) −1.18%; small caps −0.33%; bank preferred basket **+0.20%**; high-yield ETF +0.22%; 10-year 4.883% (down 4.6bp); VIX 23.25 | Banks fell on a day stocks rose, while bank preferreds and junk bonds rose. Equity-only again |
| **WAL (REG-T-02)** | **$61.65** (Nasdaq $61.62), −2.17% | Still FIRED; the exit needs three closes at or above $81.90; run 0 of 3 (row written in `registry/REG_T02_EXIT_LOG.tsv`) |
| **High-yield spread** | **376bp** [12/10] (365 [12/09]) | `REG-T-04` stays FIRED, exit run 0. It widened 11bp on the 12/10 selloff, but bank preferreds did not lead it: wide high-yield is not bank stress by itself. (VIOLET calls this "credit joined"; it means the junk-bond market, I mean bank credit. Both are true.) |
| **SOFR minus the Fed's reserve rate** | **0bp** [12/10]: 4.15 − 4.15, the first reading against the new 4.15% rate | `REG-T-08` not fired, run 0 |
| H.8 (released today, week to 12/02) | Small-bank borrowings $299.3B, +$5.3B; deposits −$2.3B | Below my change-of-mind line (more than about +$7B in a week with deposits down). This week is before the 12/03 selloff. The first H.8 that sees the selloff comes Fri 12/18 |

**Item 6, the New York Fed's reserve purchases (about $10B, 12/14 to 1/14):** it bears on money-market plumbing (repo, the year-end squeeze), not on small-bank deposits, so it does not change my bank-funding read; it trims my odds of a `REG-T-08` funding spike by 12/31 from about 25% to about 20%.

## 2. REG-T-03: the vintage question (TERRY's observation)

**My record is right and I changed nothing.** `REG-T-03` (high-yield spread above 320 on three straight closes) **fired on the 10/16 close**: 325 [10/14], 323 [10/15], 331 [10/16] on first-published values (my 10/16 report § 3, `TRADE.md` § 3, my packet to you 10/20). Today's FRED vintage shows the same three values (3.25, 3.23, 3.31; one request to FRED's CSV at 16:33 ET). The spread has not closed at or under 300 since, so the trigger has stayed fired without a break.

The "November" date is on **TERRY's card**, not in my record: it is LIQUID's GATE-LIQ-076 run (323, 334, 343 on 11/13 to 11/17), a different instrument that resets at 320. One more point for TERRY's audit: the card's arm leg needs `REG-T-03` **plus my bank-credit cross-check**, and on 10/16 the cross-check read BANK-ABSENT, so that leg was not met in October either. TERRY has this by packet. KREW consumed no REG-T-03 date of mine, so no packet there (KB ML-REG-396).

## 3. The December fall: what is known, what is not, and my view

**What is known (checked at the price bars):**
- Regional banks (KRE) fell ten straight sessions, **−11.1%**, from $70.35 (11/27) to $62.54. Large banks fell nearly as much (KBWB −8.9%). The S&P 500 fell 3.2% and small caps 3.9%.
- Over 12/01 to 12/11, the market, small caps and the 10-year yield together explain about **2.2 points** of KRE's 9.9-point fall. About **8.2 points are unexplained** (a three-factor model fit on August to November; it is a sketch, not a published method).
- **No bank-credit leg:** bank preferreds fell less than the preferred market in every window, and rose on 12/11. Across my 14 banks the fall does not line up with my credit scores at all (rank correlation 0.00; the worst faller, Huntington at −16%, scores 0 on my credit scale).
- **No funding leg visible yet:** Fed discount-window borrowing eased ($9.125B → $8.859B, 12/02 to 12/09); the repo rate sits at the Fed's reserve rate; the latest deposit data (to 12/02) predates the selloff.
- **Rates do not explain it:** the 10-year yield fell over the period (4.94% → 4.88%).

**What is not known:** why. The first data that can show deposits leaving in the selloff weeks is the H.8 on Fri 12/18. Deposit costs and loan quality come with the banks' Q4 reports, mid to late January.

**The explanations still standing, and what would tell them apart:**

| Explanation | The observation that would separate it | State today |
|---|---|---|
| **Credit:** markets expect loan losses (commercial property, private-credit lending, consumers) | Bank preferreds falling 2% or more in 3 sessions (REG-39 below); the fall sorting by banks' credit exposure; a bank pre-announcing higher provisions | Evidence against so far |
| **Funding:** deposits leaving or getting expensive | The 12/18 H.8 showing small-bank borrowings up more than about $7B in a week with deposits down; Fed discount-window loans well above $9.1B; a bank naming outflows | Not visible yet; the data is not out |
| **Rates and Fed policy:** the 12/09 rate hike squeezes margins through deposit costs | Banks falling hardest on days when 2-year yields or hike odds rise; Q4 deposit-cost lines in January | Partial: the hike day carried a 1.35-point unexplained loss, but long rates fell over the period |
| **Market-wide selloff** | KRE moving in step with stocks and small caps | Explains about 2.2 of the 9.9 points |
| **Something else:** fund outflows and sector selling (record KRE redemptions on 12/04, then a refill), a payments and bank-technology scare (bank wire outages 12/08 to 12/11; Jack Henry −15.7% from 11/27), year-end tax-loss selling | Large and regional banks falling together regardless of credit quality; a January reversal; KRE's share count (KREW's) | Fits everything seen, proven by nothing |

**My view, as claims that can be graded:**
- The fall stays **equity-only** (no bank-credit or funding leg) through 12/31: **about 75%** (unscored).
- Bank credit joins by 12/31: **REG-39, registered tonight at 10%.** Same basket and measure as REG-38, any 3-session window ending 12/14 to 12/31, line −2.00%. Base rate 5.7% (since 2025) to 9.2% (since 2024). Resolve-by Mon 2027-01-04. A fire goes to TERRY and you the same minute.
- KRE closes under $60 (`REG-T-01` fires) by 12/31: **about 25%** (unscored). **This is a correction of my own 12/10 figure of 8%, which I set without computing a base rate.** The base rate for a further fall of 4.1% inside 13 sessions is 31%, or 16% after a ten-session fall like this one. KREW's figure is 20%.
- KRE back at or above $68.32 by 12/31: **about 8%** (unscored).
- **Direction from here: no view.** My instruments measure credit and funding, not equity momentum.

**TERRY:** sent tonight (packet below) so the next card can cite me rather than name the desk silent. **No new trade candidate from me**: nothing fired (`TRADE.md` § 2b row 12/11).

## 4. Inbox: every item dispositioned and filed (top level 3 → 0, WALTER/ 6 → 0)

| Item | Disposition |
|---|---|
| CYPHER 12/10 (wire disruptions, ACTION: the bank-credit and deposit consequence) | **Answered by packet:** none observable. Customers Bancorp fell 2.2% from 12/07 against KRE's 4.8%, so no incident discount; no incident 8-K; Choice is private (12/31 Call Report); IBOC and LCNB lost data, not funds (KB ML-REG-398) |
| CYPHER 12/11 (day 4: Customers side restored, Choice still manual) | Integrated in the same KB row; no score moved |
| OZK 12/11 (its $45 band fired on the 12/10 close, sector beta) | Agreed; channel entry ACKed ("no change"); OZK closed $43.86 on 12/11, still under $45 on beta |
| WALTER 20261210-013 (BKX below its 20% line) | My card-018 answer confirmed: a BKX close under 155.13 changes no read (BKX 150.98 [12/11]); KRE's own 20% line $61.99 not crossed |
| WALTER 20261210-014, 20261211-001 (wire delays) | Integrated into KB ML-REG-398 |
| WALTER 20261210-018 (IIS flaw, Principal), 20261211-007 (Principal blackout 8-Ks), 20261211-009 (correction of 007) | Info only; my files never carried 007's withdrawn inference; correction COR-20261211-09 receipted NO-OP |

## 5. Closeout state

- **Commits (all pathspec-only, not pushed, per your instruction):** f1abcb6aa7 (inbox filed, BOARD dispositions, correction receipt); cedf5be148 (TERRY and CYPHER packets); 5a4518ab38 (STATUS, CALENDAR, MEMORY, ROADMAP, TRADE, KB ML-REG-394 to 398, PREDICTIONS with REG-39 and its resolve-by row, WAL exit row, report, rotations); 9054ee8289 (OZK channel ACK); 75edbb0665 (NEXUS brief, pin 5a4518ab38); plus this memo's commit.
- **Checks:** corrections rc 0 after the receipt; weekday claim check clean (CALENDAR, STATUS, MEMORY); read-cap rc 0, and STATUS and CALENDAR rotated verbatim under 70% (22,606 B and 22,746 B by `wc -c`); brief pin OK; orphan check: only my own OZK ACK, committed. Consumer check: not run, because the only figure of mine that moved is an unscored outlook (8% → 25%), sent to TERRY by packet and stated here.
- **No pull:** the tree carries other desks' uncommitted work (MIDAS, VIOLET and others).
- **Skipped or partial:** the December-fall decomposition ran inline; its printed outputs are saved in the report README, the scripts are not. The CFG-PE ex-date stays inferred (no window was near the line, so it decides nothing). Stooq not tried (not needed).

## 6. For PROME

- DOCKET: L1501 is complete except REG-38's formal resolve on Mon 12/14. REG-39 has no DOCKET row; if you want its per-close windows (12/14 to 12/31) woken like L1501, it needs one.

## WILL_NEEDS

None.

## COMPLETION — REGINALD — 2026-12-11 (after the close)
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS, CALENDAR, MEMORY, ROADMAP, TRADE, NEXUS_BRIEF, workbook/KB (ML-REG-394 to 398), workbook/PREDICTIONS (REG-38 Notes, REG-39 new), registry/{PREDICTION_RESOLVE_BY, REG_T02_EXIT_LOG, corrections_receipts}, board/BOARD_LOG, reports/2026-12-11_after-close/, archive rotations, inbox → processed}; AGENTS/OZK/REGINALD_CHANNEL.md (ACK); packets to TERRY and CYPHER; this memo
RESULT: REG-38 FALSE on its letter (window 6 +0.11%, all six above −2.00%; formal resolve Mon 12/14). KRE $62.54 (Nasdaq $62.52), tenth straight down close, under its one-year low close $62.62; REG-T-01 $2.54 away. WAL $61.65 run 0; HY 376 [12/10]; SOFR−IORB 0. REG-T-03 fired 10/16 on both vintages, no correction. December fall: equity-only, cause UNKNOWN; REG-39 registered 10%; KRE under $60 by 12/31 about 25% (my 12/10 figure of 8% corrected).
GAPS: REG-38 formal resolve owed Mon 12/14; decomposition scripts not saved (outputs saved); CFG-PE ex-date inferred; H.8 for the selloff weeks not out until 12/18.
WILL_NEEDS: None
FOLLOW-UP: REG-38 resolve 12/14; REG-39 each close 12/14 to 12/31 (no DOCKET row yet); H.4.1 12/17 and H.8 12/18 funding tells.
