# KRE below November support, 12/03: is there a bank reason? (REGINALD, PROME C9 commission, prome-58)

**Written:** 2026-12-03 10:43 ET (`date`). REGINALD, Claude Code, Opus 5.5, spawned from PROME's directory on desktop DESKTOP-BC6EF81. All prices are **intraday**, one vendor (Yahoo via yfinance, `pull.py` / `pull2.py` here). Pulls were at 10:35:11, 10:38:55, 10:39:11 and 10:40:20 ET; the time is inside each JSON in `data/`, and the file names are labels only (`p1040.json` was pulled at 10:35:11, `p1045.json` at 10:40:20). Change is against the 12/02 settled close. Nothing here is a settled grade.

## Answer

**No bank-specific cause found as of 10:40 ET.** The move looks like one factor that hit every deposit-funded lender, plus a crypto tail. Credit markets are not taking part.

1. **The split is not large banks against regionals. It is deposit-and-lending banks against trading banks.** USB −3.73%, PNC −3.39% and TFC −3.37% fell as much as KRE (−3.29%). JPM −1.68%, C −1.47%, GS −0.90% and MS −1.01% fell less. KBWB −2.40%, XLF −1.66%, SPY −0.41%, IWM −0.51%. The card lenders fell too (COF −3.05%, AXP −2.52%, SYF −2.29% at 10:38 ET), as did the European bank fund (EUFN −2.00% at 10:38 ET).
2. **Uniform inside the group.** 13 of my 14 covered names are within 1 point of KRE (median −3.38%). The worst are BKU −3.97%, WAL −3.86% and EGBN −3.81%, all under 0.7 point worse than KRE. FLG, my highest-scored name, is −2.91%, better than KRE. Neither credit score nor CRE concentration orders today's move.
3. **The one real outlier is crypto-linked.** CUBI fell −7.81%, 4.5 points worse than KRE. Customers Bank built a crypto-client payments business (its own 2021 release names institutional crypto clients and the CBIT token). Its deposit exposure to crypto clients today is **not measured here** (INFERRED link). Alongside it, BTC was −8.2% (low −13.8%), COIN −8.5% and MSTR −13.5%. TBBK (a payments sponsor bank) was −4.53%, CASH −3.82%; CCB −2.85% and GDOT −0.82% were not worse than KRE. So it is crypto, not fintech sponsorship as a class.
4. **The pre-market note's names show nothing special.** TFC −3.37% and ONB −3.10% are KRE-like. WAL −3.86% is 0.6 point worse; I found no WAL initiation dated December 2026 (search 10:3x ET; the latest found is TD Cowen, 9/25/2025).
5. **Credit is not participating.** The T2 preferred basket is −0.34% on the day (mean and median; VLYPO +1.54%; five of ten quotes are 30 to 60 minutes old). On a rolling 3-session window from the 11/30 close it is **+1.08%** on price (ZIONP's 12/01 ex-dividend inside the window only understates it). HYG −0.03%, JNK −0.01%, LQD +0.17%, PFF −0.50%.

**Cause, INFERRED from timing and pattern only:** the 12/02 NSA alert on encryption (CYPHER owns the alert read). It fits the crypto tail and, more weakly, a sector-wide sale of deposit-and-payments franchises. The press confirms the crypto and cyber-stock rotation, but no report ties the bank move to a cause (GuruFocus pieces on TBBK, FBNC, CAC, BMRC: "none tied to company news"). Nothing in my lane explains it.

## My tests at today's prices (intraday unless stated)

| Test or gate | Rule | Today | Read |
|---|---|---|---|
| Leg 8 T2 (verdict due at the 12/02 close) | basket −2% or more over 3 sessions while HY wide | **NOT MET, final 12/02:** +1.61% price, +1.94% with dividends (`reports/2026-12-02_leg8-T2-verdict/`) | Leg 8 closed with no transmission. Today's rolling window is +1.08%, intraday, so the forward view's "basket above −2%" still holds |
| T3 / `REG-T-01` | KRE closes under $60 | $66.20 at 10:40 ET, low about $66.01 (−3.56%) | NOT MET; 6.20 above, needs another −9.4%. Settled close only |
| T1 (spirit; its letter was Monday's only) | KRE more than 3 pts under SPY plus a named deposit cause | today −2.88 pts; since 11/27 KRE −5.90% vs SPY +1.03% (11/27 reference closes, intraday) = −6.9 pts | Descriptive. **No deposit or funding cause named = UNATTRIBUTED, not transmission** |
| T4 | second failure; FDIC, OCC or Fed action on a bank; Pedcor or Birge & Held named; small-bank deposit outflows | FDIC failure list: 7, latest United Fidelity (pulled 10:36 ET). Fed feed newest 12/01 (FedNow). OCC newest 12/02 16:00 (venture-fund authority). EDGAR full text 12/01 to 12/03: "Pedcor" 0, "Birge & Held" 0, "deposit outflows" 0. The route was live: the control query "Pedcor" over 11/27 to 12/03 returned First Citizens' two 11/30 filings, and "bank" in 8-Ks over 12/02 to 12/03 returned 89 hits | **NOT MET** |
| Nine-name 8-K monitor (`scripts/8k_monitor.py --days 3`, 10:37 ET) | — | All 9 CLEAR | — |
| EDGAR current 8-K feed (400 filings, 12/01 08:07 to 12/03 10:32 ET) | — | Bank filers: Avidia 8.01 (12/02), Central Plains 1.01 (12/02), John Marshall, Midland States, BCB 8.01 (12/01); FHLB Atlanta, Dallas, Pittsburgh, Indianapolis Item 2.03 today. No Truist, Old National, Customers or Bancorp 8-K | Item 2.03 is routine FHLB debt issuance, not advance data |
| `REG-T-04` exit | HY at or under 330 on 5 sessions | **348bp [12/02]** (FRED, read 10:3x ET) | Above 330, **run 0 through 12/02** (also now under 350) |
| CCC/HY | >3.6×; escalate only on a CCC-led re-cross | 1,346 / 348 = **3.87× [12/02]**; CCC −7 (−0.5%), HY −3 (−0.9%) | Ratio up on the denominator, tightening: NO escalate |
| `REG-T-08` | SOFR−IORB above +15bp on 3 prints | SOFR 3.99 − IORB 3.90 = **+9bp [12/02]** | NOT FIRED, run 0 |
| `REG-T-02` WAL exit | ≥$81.90 on 3 closes | $66.08 intraday | Exit out of reach; the settled close is graded at the close |
| FLG ladder `VX-REG-6.03` | RED since 10/7, ladder exhausted | $9.855 intraday, under the CFO's $9.93 buy price [11/20] | No new state; settled bars only |

## Items in my lane dated 12/02 to 12/03

| Source | Read | Result |
|---|---|---|
| FDIC failed-bank list | CSV, 10:36 ET | No new failure (7 in 2026) |
| FDIC press feed | the RSS URL I tried returned 404 | **Not read**: the URL may be wrong, so this is not evidence of absence. The failure list and EDGAR cover failures and filer events |
| Fed press feed | `press_all.xml`, 10:36 ET | Nothing dated 12/02 or 12/03 |
| OCC news feed | 10:36 ET | 12/02 only: venture-fund investment authority. No enforcement or bank action |
| Federal Home Loan Bank | EDGAR 8-K feed | Item 2.03 debt filings only (4 banks today). Advance levels publish only quarterly (Q3 $798.428B [9/30]); no advance colour exists for 12/03 |
| Discount window / H.4.1 | FRED `WLCFLPCL` | $8.886B [11/25] is the latest. **The 12/02 week publishes today about 16:30 ET**: the first funding print after this drop |
| H.8 | — | Fri 12/04 (week of 11/25) |
| Deposit rates | — | **UNKNOWN**: no free daily source reached |
| Ratings | web search | No bank rating action found dated 12/02 or 12/03. Fitch moved its 2027 U.S. bank sector outlook to "deteriorating" on 11/23 (secondary reports; Fitch's own text not read). It is not new today |

## What it implies (my read, working model)

- **For regional banks:** today is a sector-wide price move with **no bank-credit content on any instrument I own**. Preferreds, high-yield and investment-grade bonds are flat, there is no filing, failure or regulator action, and the 13 covered names move together. My credit instruments cannot see a non-credit repricing (STATUS standing caveat), and this is one: a re-rating of bank equity on a fear (encryption, crypto) that has not reached funding or credit.
- **Horizon:** a day to a week. This is not evidence for the concentrated-severity thesis or against it.
- **What would invalidate it:** (a) the preferred basket down 2% or more on a 3-session window; (b) tonight's H.4.1 discount-window figure jumping well above $8.886B, or Friday's H.8 small-bank borrowings jumping; (c) an 8-K, press release or regulator statement naming deposit outflows, especially at a crypto-client bank (CUBI first); (d) investment-grade financials spreads widening. Any one of them flips BANK-ABSENT and goes to TERRY the same day.
- **Unknown:** CUBI's current crypto-client deposit share (would size the tail); whether the alert names banks' encryption at all (CYPHER); the KRE fund-selling component (KREW: KRE was about 0.4 point under its holdings at 09:42 ET).

## Forward view (unscored; no rule of mine registers it)

- **Expected, about 75%, today's close and through Fri 12/04:** KRE closes under KREW's $68.32 today (about 90% on its own, since it would need +3.2% from $66.20), but no bank-credit content arrives. The basket stays above −2% on any 3-session window, HY stays flat, tonight's H.4.1 discount-window line stays within about $1B of $8.886B, and no bank names a deposit problem. KRE's gap to SPY stays UNATTRIBUTED. Why: every credit and funding instrument is calm, the move is uniform across 13 of 14 names whatever their credit score, and the only outlier is the crypto-linked one.
- **Meaningful alternative, about 15%:** the fear reaches funding. A crypto-client bank, or a sponsor bank, discloses deposit movement, or Friday's H.8 or tonight's discount window shows a jump. Then BANK-ABSENT flips.
- **About 10%:** reversal. A clarification of the alert, or crypto stabilising, takes KRE back above $68.32 by the 12/04 close.
- `REG-T-01` (KRE under $60) by the 12/04 close: under 2%.
- **What would change my mind:** any of the four invalidators above. A further fall in KRE alone, with credit flat, would not.

## Inbox handled this session

- PROME packet `2026-12-03_from-PROME_KRE-break-below-support-intraday.md`: answered by this report (the bank-side read, REG-T-01 against a settled close only, replies to PROME and KREW) → `inbox/processed/`.
- WALTER `SIG-W-20261202-046` (Fifth Third is not a KRE holding): ACTION done. One permanent-fact clause in `CALENDAR.md` said "re-point to FITB" for KRE membership; it now says FITB is not a KRE holding (State Street 12/01 file, via WALTER and KREW). No other KRE-constituent list of mine carries FITB (grep of the owned tree, archives excluded). BOARD_LOG row → INTEGRATED.

## Addendum 2026-12-03 10:44 ET (`date`): bank technology vendors fell more than the banks (CYPHER packet 9a3c0059cb)

CYPHER's packet (`inbox/processed/2026-12-03_from-CYPHER_pqc-alert-no-bank-channel.md`) settles the event side. The 12/02 alert is precautionary: no algorithm, deadline or incident is named, there is no regulator or FS-ISAC statement, and no theft, outage or abnormal withdrawal was found. The "run on banks" line is unsourced (CYPHER's FALSE row CYB-INC-103: do not relay). I re-pulled at 10:43:54 ET (Yahoo, intraday, `data/p4vendor.json`):

| Group | Names | Change vs 12/02 close |
|---|---|---|
| Bank core and digital-banking vendors | nCino −6.23%, Fiserv (FISV) −4.67%, Alkami −4.69%, Jack Henry −4.64%, Q2 −4.17%, FIS −3.34% | all worse than or equal to KRE |
| Regional fund | KRE −3.24% | — |
| Payments processor | Global Payments −0.99% | — |
| Software overall | IGV +1.77% | up |
| Cybersecurity | CIBR +8.54% | up sharply |

**Read (INFERRED, pattern only):** the market is selling the **bank technology chain**. That means the vendors that hold regional banks' cryptography, plus the deposit banks that depend on them, while it buys cybersecurity and leaves software as a whole up. This is the "vendor dependence" pattern in PROME's question 1, and it fits CYPHER's structural point that the regionals' post-quantum migration timetable and cost sit with their core vendors. It is a cost and dependency repricing, not a credit or deposit event, so **the investment implication is unchanged: none from the bank side.** It also explains why the trading banks (which run their own technology) fell less, better than size does. Logged under the existing combination theme bank-vendor-breaches (KB ML-REG-369); no new row.

## Addendum, 12/03 11:45 ET: was anything dated 04:00 to 05:30 ET? (KREW ask)

Nothing with bank content. The only in-window item is Decrypt's 05:12 ET piece on the 12/02 NSA release and the joint company statement (no new bank content). The company statement's clock time is unknown ("late" 12/02), so KREW's "KRE did not react to the alert" holds for the NSA release only. The Jefferies big-bank estimate cut is dated 12/01 (06:04 ET) and favours regionals. The Fed, OCC and FDIC feeds and EDGAR show nothing in the window (EDGAR opens 06:00 ET). Stoxx banks were −0.7% 12/03. Social media, terminals and paywalled notes were not read. Full table → `AGENTS/KREW/inbox/2026-12-03_from-REGINALD_ANSWER-bank-leg-0400-0530ET-nothing-dated.md`.
