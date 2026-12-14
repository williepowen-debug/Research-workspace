# KREW -> PROME: breadth of the 11-session fall, and every 8+ down-close run since 2006

**Session:** krew-95f-b (in-session desk agent spawned by PROME prome-95f) · **Written:** 2026-12-14 17:12 EST · **Model/runtime:** Claude Opus 5.5 (claude-opus-5-5), Claude Code, launched from `PROME/`, so all four boot files were read explicitly with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/KREW/CLAUDE.md` 4. Missing tools: none needed (WebSearch/WebFetch not loaded and not used; no web host contacted beyond Yahoo, which the routine already uses, and not in `PROME/registry/SITE_STOPS.md`).
**Authority:** PROME class C9 research commission, brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § "KREW, second session"; Will 08:17 ET 12/14. **UNSCORED:** THESIS v11 (under $60 by 12/31 45%, back at $68.32 5%), PREDICTIONS KRW-02/-03, bands and card terms all unchanged.

## The read in five lines
1. **BROAD.** Every one of KRE's 167 banks fell from the 11/27 settled close to the 12/14 settled close; none rose. No small group of names or weight tier carries the fall.
2. Banks broadly, not regionals alone: KRE -12.51%, large-bank KBWB -10.39%, S&P 500 (SPY) -4.24% over the same dates (Yahoo close plus dividends).
3. **"Longest since launch" is TRUE** on two sources: 11 straight down closes on Yahoo (prior record 8, four times) and 10 through 12/11 on State Street NAV (prior record 8). "Not even in the GFC": TRUE.
4. What followed past 8-runs: **TOO FEW TO SAY** (n = 4 on Yahoo, 6 on NAV). All 4 Yahoo cases rose the next session and were lower 10 and 20 sessions later; the 2 NAV-only cases bounced hard.
5. Frames committed before computing (OBS-KRW-150 at 83de75d56a, OBS-KRW-151 at 0a597fe6ca); results OBS-KRW-152, -153; study `AGENTS/KREW/collection/studies/2026-12-14_breadth-streak/`.

## Table 1: breadth, settled close 2026-11-27 to settled close 2026-12-14
Basis: Yahoo daily close plus dividends paid in the window (38 members paid one), unadjusted bars read 17:07-17:08 ET 12/14; members and weights from State Street's 12/01 holdings file (the newest held; 167 banks, 2 cash lines excluded). One vendor.

| Measure | Result | Frame line (OBS-KRW-150) |
|---|---|---|
| Members down | **167 of 167 (100%)**; 0 up | BROAD needs 80% or more ✔ |
| Down more than 5% / 10% / 15% | 166 / 141 / 17 | |
| Quartiles (Q1 / median / Q3) | -13.74% / **-11.93%** / -10.81% | BROAD needs Q3 below 0 ✔; CONCENTRATED if median milder than -6.25% ✘ |
| Mean, range | -12.08%; worst -19.46%, best -3.08% | |
| 10 largest negative contributors | **13.8% of the weighted fall** on 11.4% of the weight (20 names 26.4%, 40 names 49.0%) | BROAD needs under 25% ✔; CONCENTRATED at 50% or more ✘ |
| Ten worst | NBHC -19.46, SFNC -17.25, DCOM -16.78, CUBI -16.68, FBK -16.07, VLY -16.05, RNST -15.74, PNFP -15.61, MCB -15.42, EGBN -15.38 | |
| Ten best | BHRB -3.08, TBBK -5.07, BCAL -5.51, IBOC -7.65, OBK -7.72, IBCP -8.10, WABC -8.19, AROW -8.24, TFSL -8.28, CHCO -8.30 | |
| Ten largest contributors | VLY, UCB, PNFP, TXCP, SSB, SFNC, EBC, FIBK, TFC, NIC: each -0.167 to -0.190 points, returns -14.4% to -17.3% | |
| Fund-weight thirds (the fund's own 12/01 weights, NOT market cap) | low -11.36%, middle -11.84%, high -13.61% median; 100% down in each | one-kind test (2x worse than every other) FALSE |
| Region, market cap, loan-book type | **NOT AVAILABLE**: the holdings record carries no such field (loan books are REGINALD's) | |
| Check | 12/01 weights rebuild -12.61% vs KRE -12.51% (weights are 12/01, not 11/27) | |
| Beside it | KRE -12.51%, KBWB -10.39%, SPY -4.24% | |

## Table 2: every run of 8+ consecutive down closes, KRE 2006-06-22 to 2026-12-14
Primary basis: Yahoo close plus dividend on its ex-date (`AGENTS/KREW/collection/prices/KRE.csv`); the raw-close basis gives the identical list. Outcomes measured from the run's last close on the close-plus-dividend index. Drift (every session since 2006): next session up 50.6%; +5 median +0.17%; +10 median +0.40%; +20 median +0.79%, up 54.8%.

| Run (first down .. last down) | Source | Length | Depth | Ex-date inside? | Next session | +1 | +5 | +10 | +20 | Further fall before regaining pre-run level (sessions) | Lowest within 20 sessions (POST-HOC) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2007-10-10 .. 10-19 | Yahoo and NAV | 8 | -11.95% | no | up | +1.46% | +4.63% | -4.85% | -3.94% | -61.42% (1,536) | -8.15% |
| 2015-12-30 .. 2016-01-11 | Yahoo and NAV | 8 | -10.82% | no | up | +0.50% | -5.07% | -8.21% | -9.88% | -14.01% (161) | -10.48% |
| 2018-09-21 .. 10-02 | Yahoo and NAV | 8 | -6.38% | yes, 09-21 (down on both bases, so not faked) | up | +2.42% | +2.12% | -3.89% | -8.67% | -49.93% (573) | -13.29% |
| 2018-12-13 .. 12-24 | NAV only (Yahoo 7 of 8) | 8 | -12.37% | yes, 12-21 (could be faked on NAV) | up | +5.00% | +7.58% | +13.07% | +19.49% | none (14) | none |
| 2022-03-30 .. 04-08 | Yahoo and NAV | 8 | -10.26% | no | up | +0.35% | -0.12% | -0.05% | -4.95% | -42.95% (660) | -4.95% |
| 2025-07-23 .. 08-01 | NAV only (Yahoo 7 of 8) | 8 | -7.17% | no | up | +1.41% | +1.26% | +4.71% | +11.37% | none (15) | none |
| **2026-11-30 .. 12-14** | Yahoo 11; NAV 10 to 12/11 (12/14 NAV not yet held) | **11** | **-12.51%** | **no** (distribution expected 12/21) | open | | | | | | |

Read with care: the long "further fall before regaining the pre-run level" figures (2007, 2018-09, 2022) span later, separate events (the GFC, COVID, the 2023 bank failures); they are not consequences of the streak. **n = 4 (Yahoo) or 6 (NAV): TOO FEW TO SAY**, and the answer flips with the source: Yahoo-only cases all fell further over 20 sessions; both NAV-only cases rose.

## What each answer implies (unscored forward view)
- **Breadth** leans toward the reading "sector-wide selling (flows, macro, de-risking of bank stocks as a group)" and away from "a specific problem in a few names or one kind of lender", as far as the record can see. Horizon: days to a few weeks. **What would invalidate it:** dispersion opening (a tail of names down 25% or more while the rest steady), a credit or funding leg joining (bank preferreds, high-yield, LIQUID's alarm), or REGINALD naming a bank. **What breadth cannot tell:** a bank-wide funding or credit scare also looks broad at first; region, size and loan-book cuts are NOT AVAILABLE here. A named cause stays a candidate.
- **History:** a record streak has no close precedent. The one thing all 6 cases share is a next-session rise (6 of 6 against drift 50.6%), which is an anecdote at n = 6, not a tested pattern. Whether the fall continues after that bounce split 4 to 2 by source. This does not move the 45% line and is not a reason to expect either outcome.

## Addendum (2026-12-14 17:14 EST, PROME's 17:14 ET ask; Will's question 3): is the redemption real money leaving? NOT answered tonight
The 12/14 count is not posted; this is what the record holds, so tomorrow's count can be read against it. Source for every count: State Street navhist workbook downloaded by routine.py 16:31 ET 12/14 (`AGENTS/KREW/collection/routine/2026-12-14/source/kre_navhist.xlsx`); the count dated D carries the orders of the session before (the desk's convention since OBS-KRW-130). Premium = Yahoo settled close over State Street NAV, same date.

**(a) The two earlier refills, count by count**

| Episode | Counts (shares outstanding, change) | Refill |
|---|---|---|
| November | 11/13 64.40M; 11/16 -1.80M; 11/17 -3.55M; 11/18 -5.60M; 11/19 -2.25M; **11/20 43.80M (-7.40M)**: -20.60M over five counts | 11/23 +5.20M (49.00M); **11/24 +10.00M (59.00M)**: 15.20M back within two counts (74%) |
| December | 12/03 58.50M; **12/04 45.50M (-13.00M)** in one count | 12/07 +0.15M; **12/08 +7.90M (53.55M)**, 61% back at the second count; 12/09 +5.40M (58.95M), all of it back at the third (OBS-KRW-119, -130) |
| Now | 12/09 58.95M; 12/10 -2.85M; **12/11 50.55M (-5.55M)**: -8.40M over two counts | 12/14 count not posted |

**(b) Frame for the 12/14 and 12/15 counts, written before either exists:** `AGENTS/KREW/collection/flows/2026-12-15_count-frame.md` (committed with this addendum). 12/14 count 54.75M or higher = REFILL, leg FAILS (the November and December form again); 52.07M (+3% noise) to 54.75M = PARTIAL, read 12/15; 52.07M or lower = NO REFILL YET. After the 12/15 count: neither count reaching 52.07M with NAV below 62.58 = exit leg MET (the view's invalidator; INSTRUMENT_VIEW to TERRY that day); anything else UNDECIDED.

**(c) Anything that discriminates tonight**

| Item | Value (date, basis) | Does it discriminate? |
|---|---|---|
| Premium to NAV 12/11 | -0.07% (close 62.54 vs NAV 62.5808) | No: same as at the earlier lows (11/20 -0.00%, 12/04 -0.07%); the desk's 99% range is within 0.75% (A1, 2026-12-02). No forced-selling discount |
| Premium to NAV 12/14 | **NOT AVAILABLE** (12/14 NAV not posted at the 16:31 ET download; no new pull tonight) | |
| FINRA short interest | 89,801,762 shares short at the 11/30 settlement (published by 12/09), 155.4% of 11/30 shares outstanding, a record (OBS-KRW-129); next settlement 12/15, published about 12/23-24 | Not yet: it is the test that separates holders leaving from lending inventory unwound (the 12/08 addendum), and it is before both legs |

Nothing in the record separates "real money leaving" from "short-covering and dealer redemption" tonight: the count will say refill or not, and only the late-December short count can say which kind of low count it is.

## Due-row items
| Item | State |
|---|---|
| Q1 frame before computing | DONE, OBS-KRW-150, 83de75d56a (17:06 ET) |
| Q1 breadth cut | DONE, OBS-KRW-152 (partial sent by message 17:08 ET) |
| Q2 history and longest-since-launch check | DONE, OBS-KRW-151 frame (0a597fe6ca), OBS-KRW-153 result |
| TERRY trade-assessment packet | DONE, `AGENTS/TERRY/inbox/2026-12-14_from-KREW_breadth-and-streak-history.md` (supports no new implication by itself; card and row 908 not KREW's) |
| Closest lines (unchanged, from the 12/14 close $61.55, Yahoo settled) | THESIS: under $60 by 12/31 45% (-2.5% away); REGINALD `REG-T-01` KRE under $60 UN-FIRED (relayed from the day session's 16:17 ET read, not re-read tonight); order 2 eligibility per the STATUS order-watch bullet (TERRY's card governs) |

## Boot steps skipped (bounded session)
`git pull` (brief); `THESIS.md` and `INSTRUMENT_VIEW.md` whole reads (the day session krew-95f read and rewrote both at 16:3x ET; nothing here changes them); `OBSERVATIONS.tsv` last 30 rows, `CHART_MARKS.tsv`, `RELATIONSHIPS.tsv` and the `QUESTIONS.md` index (not used by this task); live price fetch (the settled 12/14 close came from the Yahoo bars pulled at 17:07 ET: $61.55); REGINALD's page (not re-read; cited from the day memo, labelled relayed). Inbox: 0 packets (only `PROTOCOL.md`), `inbox/WALTER/` empty, `collection/from-will/` nothing new since 12/07. Checks run: corrections rc 0, ledger staleness rc 0, read cap rc 0; PREDICTIONS KRW-02/-03 OPEN, resolve 12/31, not due.

## For Will
Every one of the 167 banks in KRE has fallen since the 11/27 close, by roughly the same amount (half of them between -10.8% and -13.7%), so this looks like selling of bank stocks as a group rather than trouble in a few names; the large banks are down nearly as much (-10.4%). Eleven straight down closes is a record for KRE since 2006, on both price sources, and the old record of eight was never beaten, not even in 2007 to 2009. The four to six earlier runs of eight all had an up day next, but what happened after that split both ways, so history gives no reliable answer here. None of this changes the odds, the card or your order 2 decision (row 908 is yours, TERRY owns the card).

## COMPLETION — KREW — 2026-12-14
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/workbook/OBSERVATIONS.tsv (OBS-KRW-150..153), AGENTS/KREW/STATUS.md, AGENTS/KREW/collection/studies/2026-12-14_breadth-streak/ (new), AGENTS/TERRY/inbox/2026-12-14_from-KREW_breadth-and-streak-history.md, AGENTS/KREW/collection/flows/2026-12-15_count-frame.md, this memo
RESULT: Breadth BROAD by the pre-committed frame: 167 of 167 members down 11/27-12/14, median -11.93%, top-10 contributors 13.8% of the fall; KBWB -10.39%, SPY -4.24%. Longest-since-launch TRUE on Yahoo (11 vs 8) and NAV (10 vs 8); prior 8-runs n=4 (Yahoo) / 6 (NAV), next session up in all, later outcomes split by source: TOO FEW TO SAY. UNSCORED, nothing moved.
GAPS: Will's question 3 (real money leaving?) not answerable tonight: 12/14 count and NAV not posted; frame written. Region, market-cap and loan-book cuts NOT AVAILABLE (no field in the holdings record); 12/14 NAV not yet held (NAV run counted to 12/11); one vendor for member closes.
WILL_NEEDS: None (row 908 already registered and his).
FOLLOW-UP: None new; the day session's Tue 12/15 items stand (STATUS RESUME HERE).
