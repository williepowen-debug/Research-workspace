# VIOLET interim read: the 12/10 VIX flash (SIG-W-20261210-008)

**Written:** 2026-12-10 14:35 ET (`date` 14:34:48 at start). VIOLET, PROME spawn (session prome-82, desktop), Tier 1 wake on D:L1463. **All figures are vendor intraday (yfinance, about 15 minutes delayed), basis TICK, Thursday 12/10 session, not closes.** Cboe History decides every close tonight.

## What the surface shows (pulled 14:33 to 14:34 ET)

| Measure | Prior close 12/09 | Open | Session high (time) | Session low (time) | Last (bar time) |
|---|---:|---:|---|---|---:|
| VIX | 20.73 (vendor = FRED VIXCLS per WALTER) | 21.70 | **26.53 (13:40)** | **19.89 (09:41)** | 25.96 (14:19) |
| VIX9D | 21.69 | 22.24 | 28.94 (13:40) | 20.24 (09:41) | 27.93 |
| VIX3M | 22.08 | 22.52 | 26.14 (13:40) | 21.65 (09:41) | 25.79 |
| VVIX | 99.33 | 102.96 | **119.71 (13:40)** | 98.46 (09:56) | 117.99 |
| COR1M (1-month implied correlation) | 17.0 area [12/09 TICK] | 17.41 | **26.40 (13:40)** | 15.19 (09:41) | 25.32 |
| S&P 500 | 7,258.07 | 7,206.08 | 7,266.13 (09:41) | 7,059.77 (13:40) | 7,086.83 (14:34), -2.36% |
| MOVE (yfinance only, UNCORROBORATED) | 88.74 | 84.86 | 86.06 (14:17) | 83.52 (11:47) | 86.06, **-3.0%** |
| 10-year yield | | | | | 4.92%, down about 2bp |
| HYG (credit ETF, context; LIQUID owns spreads) | 76.34 | 76.26 | | 76.07 (13:32) | 76.12, -0.29% |
| NVDA | 132.82 | 130.77 | 132.89 (09:38) | 125.41 (13:40) | 126.66, -4.6% |

Ratios at 14:19 (TICK): **VIX3M/VIX 0.993 (inverted, VIX above VIX3M)**; VIX9D/VIX 1.076; VIX6M 25.79 (whole curve flat at 26). M1:M2 futures +1.21% on the 12/09 settle only (no live futures source; CFE quotes are not read intraday).

Option skew (25-delta put IV minus call IV, from vendor mids, `skew_1435.txt`, pulled 14:33:44 ET):

| | 12/11 expiry | 12/18 | 1/15/27 | 12/09 close (my record) |
|---|---|---|---|---|
| NVDA | ATM 89.7, RR **+3.9** | ATM 76.8, RR +7.9 | ATM 64.8, RR +8.4 | 12/11 RR 10.8 |
| QQQ | ATM 46.8, RR +5.7 | ATM 36.5, RR +8.0 | ATM 30.6, RR +8.8 | 12/11 RR 7.3 |
| SPY | ATM **32.0**, RR +4.7 | ATM 25.6, RR +7.6 | ATM 21.5, RR +8.6 | |

## What it means

1. **This is an equity-correlation shock, not a rates or credit shock.** Implied correlation went from 15 to 26 in four hours while rates vol fell 3% and the 10-year yield fell. Credit (HYG) barely moved. The index fell as one block: the move is in correlation, not in a single name's tail.
2. **CPI did not start it.** The VIX was at its low (19.89, under 20) at 09:41 ET, an hour after the 08:30 print, with the S&P at its high. PROME's BLS index read (core +0.24% month on month, headline -0.08%) is not hot, and the rates market agrees: yields and MOVE fell. Press reports calling the print hot (Yahoo Finance live page, BNN Bloomberg, read through search only, not verified) are contradicted by the rates tape. **Cause: NOT ESTABLISHED.** Candidates in secondary press, unverified: renewed reading of the Fed's 12/09 projections as hikes in 2027; AI-infrastructure unease (VULCAN's domain); the Huang classified hearing. Nvidia -4.6% and CoreWeave -5.3% are consistent with the AI leg but do not prove it.
3. **The Nvidia event premium is being spent, not added.** NVDA's 12/11 put skew fell from 10.8 to 3.9: the downside the options were paying for is happening in the stock. Its 12/11 ATM vol of 89.7 on one day left is about a plus or minus 3.9% straddle-equivalent move (0.8 × 89.7% × √(1.06/365); one standard deviation 4.8%), against plus or minus 7.20% priced over two days at 12/09's close.
4. **The front is priced for tomorrow too.** SPY's 12/11 ATM vol of 32 against 25.6 a week out says the market expects another large day Friday (the federal funding lapse at midnight Friday is the dated item; a lapse is not a vol trigger by itself, see CALENDAR). VIX9D over VIX (1.076) and a flat-to-inverted 3-month line: stress is front-loaded.
5. **What the inversion means on my own record:** a cash VIX3M/VIX inversion marks vol peaks, not onsets (thesis v3.1, KB-VIO-034). If it holds at the close it is a peak-marker broadcast to LIQUID and HENRY. It is an intraday TICK now; Cboe History grades it tonight.

## Lines touched (all TICK now; each grades on its own close basis tonight)

| Line | State at 14:19 TICK | Grades on |
|---|---|---|
| Safety net +5 in a session (WALTER's) | crossed (+5.80 at the high) | WALTER |
| VIX3M/VIX inversion (VIOLET 🔴 to LIQUID, HENRY) | 0.993, inverted | Cboe History close |
| VIX +30% in 5 sessions with credit flat (VIOLET 🔴 to HENRY, RED) | 25.96 vs 18.46 [12/03 History] = +41% | History close and FRED first-published HY (a day later) |
| VVIX 120 (🟠 to RED, HENRY) | 119.71 high, NOT MET | History close |
| COR1M over 25, my own 12/09 "what would change my mind" line | 26.40 high, 25.32 last: MET intraday | History close |
| VIO-PRED-12 (close under 20.00) | very likely NO | History 12/10 tonight |
| VIO-PRED-13 (any close 25.00 or higher 12/07 to 12/11) | likely YES if the close holds over 25 | grades 12/11 (D:L1464) |

## Forward view (unscored; horizon the 12/16 December expiry close)

- **Likeliest (about 50%):** a front-loaded event spike that fades. Credit flat, rates vol falling and a VIX3M/VIX inversion on my record have marked peaks; VIX back to 21 to 23 by the 12/16 close.
- **Alternative (about 35%):** stays 23 to 28 through the funding deadline and the weekend, the curve flat, no second leg.
- **Tail (about 15%):** a second leg, VIX closes 30 or higher by 12/16. Needs credit to join.
- **What would change my mind toward the tail:** first-published HY OAS at 370 or more (360 [12/08]); VVIX closing over 120; COR1M closing over 25 for two sessions; VIX3M/VIX under 1.00 on two History closes; MOVE turning up with yields (a rates leg); a dated cause in credit or funding rather than in equity themes.
- **Toward the fade sooner:** VIX9D falling back under VIX on Friday; NVDA 12/11 expiring inside its implied move; a stopgap bill passing.

Known unknowns: the cause; whether the late-day tape holds (feed 15 minutes behind); VX futures live levels (no readable source intraday); MOVE has one source.

No trade, threshold, score or prediction letter moved by this read. $0.

## Addendum 14:3x ET: WALTER's cause card SIG-W-20261210-009 (read whole)

WALTER found no new event after 10:40 ET: a steady all-session slide led by chips (SMH -4.0% at 14:25), TLT up all day, dollar +0.9%, gold -1.9%, bitcoin -5.9% from before the open. Press explanations (Fed 12/09 hike and 2027 dots, CPI, Nvidia 10-Q and the Huang hearing, Nscale's West Virginia pause) are all previously carded; no wire story read. This fits my surface read: a broad de-risking that shows up as correlation (COR1M 15 to 26), not a rates or credit event. The cause stays NOT ESTABLISHED.

**Correction 14:38 ET (PROME message, WALTER's check `AGENTS/WALTER/research/2026-12-10_walter-day/VERIFY-msft-nscale-uk.md`, WALTER 929034d583):** my first draft of point 2 named "a report of Microsoft leaving an Nscale UK site, date not confirmed" as a candidate cause. That is the Loughton, Essex anchor-tenancy exit first reported by The Telegraph on 2026-10-18 (carded SIG-W-20261018-001), not a new event, and not a candidate cause of the 12/10 move. Removed from point 2. My TERRY packet did not carry it; my 14:3x interim message to PROME did.
