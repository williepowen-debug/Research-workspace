# VIOLET 12/09 catch-up before the FOMC (written 12:5x ET from `date`; all intraday figures are vendor TICK, not closes)

Inputs: my chain pull `chain_pre_fomc.txt` (12:40 ET; option trades to 12:25 ET); boot.py 12:38 ET; Cboe History through 12/08; peer artifacts named per row. Peer figures stay theirs, with date.

| Item | Figure, date, source | VIOLET read |
|---|---|---|
| Fed decision priced | +25bp hike: Polymarket 98.05, Kalshi H25 98 (ORACLE 10:15 ET, `PROME/inbox/processed/2026-12-09_from-ORACLE_1015-read-12-09.md`) | The decision itself is not the vol event; dots and press conference are. HENRY branch table (unscored): hawkish hike 45 / hike with pause signal 33 / reserves-led 12 / hold 8 / 50bp 2 |
| January hike | Polymarket 54.5, Kalshi mid 56; futures about 68% of a quarter point (ORACLE 12/09) | The gap Will asked TERRY to explain (WQ-870 rework, no approval) |
| Event term structure | VIX 21.49, VIX9D 23.53, VIX3M 22.56, VVIX 102.80 (12:25 ET); 9D/VIX 1.095 | Front bid into three events in nine days (FOMC, 10-Q, CPI 12/10) |
| Today vs tomorrow | QQQ rest of 12/09 +/-1.02%; 12/10 session alone about +/-1.70% (QUBE OBS-QUB-108, 12:41 ET, variance difference) ; my pull QQQ 12/09 +/-1.04%, 12/11 +/-2.50%; SPY 12/09 +/-0.75%, 12/11 +/-1.64% | The market prices Thursday (10-Q reaction plus CPI) as a bigger day than the Fed afternoon |
| Nvidia | 12/11 straddle +/-6.97% (12:24 ET) vs +/-8.60% (12/07 10:05) vs +/-8.57% (12/04 close); 12/09 +/-2.74% (expires 16:00, excludes a post-close 10-Q); 12/18 +/-10.66%; spot 132.32 | Priced move for the 10-Q and hearing fell about 1.6 points in two days, part time decay. 10-Q NOT on EDGAR at 12:39 ET |
| Nvidia news | PwC resignation claim traced to X posts only, no 8-K 4.01 (WALTER -018, -027); NYT Megaspeed/MSS report, DOJ indictment, no Nvidia person charged (WALTER -012, VULCAN 12/08); HENRY: 10-Q on time about 55% | VULCAN owns substance |
| Dealer gamma | S&P flip about 7,355, spot about 110 under, about -29B per 1% (HENRY boot fast-pull, NOT PUBLISHED, non-primary); QQQ flip about 662-663, spot 650.74, -2.2 to -2.4B per 1% (QUBE run 7) | Short gamma amplifies a surprise in either direction; HENRY and QUBE own the maps |
| Credit | HY 363 [12/07], 360 [12/08] FRED first-published; LIQUID 12/08 cell: no line fired | 10 under my 370 mind-changer; tightened on 12/08 |
| Rates | 10Y about 4.97-4.98 (HENRY, QUBE intraday); MOVE 93.51 [12/08 investing.com] | Rates-vol vector stays 5/5 |
| Oil vol | OVX 38.65, OVX/VIX 1.77 p35.9 CALM [12/08 History]; Riyadh Kingdom Tower hit 13 wounded (WALTER -024), Qatar LNG carrier Umm Slal hit (WALTER -008); Polymarket no-US-strike-on-Iran-through-12/31 18 -> 51 (thin, about $5.2K) | Gulf attacks are not reaching equity vol |
| Yen | USD/JPY 161.18 (HENRY 12:37); FXY IV/RV 2.75x, RV10 CALM (boot) | Options price an event the realized leg does not show; SAM owns substance |
| Government funding | Lapses 00:00 12/12; House stopgap to 3/19; CPI 12/10 before lapse, PPI 12/15 exposed (WALTER -025, -029; HENRY) | A lapse removes scheduled data; not a vol trigger by itself |
| Fed independence | White House aide reportedly emailed governors demanding cuts (CNBC, two sources; WALTER 20261209-002) | HENRY reads it at the statement |
| Cboe revision | 4 VIX closes revised down 0.05-0.18 (KB-VIO-429) | No grade flips |

Forward view (unscored, Will 11/19 rule): VIO-PRED-12 (VIX under 20.00 on the 12/10 close) about 30%; VIO-PRED-13 (any close 25.00 or higher 12/07-12/11) about 20% (was about 30%: 12/07 closed 23.26, 12/08 21.83, three closes left). Prior hike day 9/16: VIX +2.97% on the day, then -14.29% over a week (CALENDAR resolved). What changes my mind: a 10-Q missed or with revenue effects; COR1M over 25; VVIX over 120; HY 370 or more first-published.

## Post-decision read (FOMC 14:00 ET: +25bp, 2027 median dot 4.625, forward guidance dropped; HENRY's read of the statement)

Vendor quotes are about 15 minutes behind: the "13:58" column is the last pre-decision snapshot (pulled 14:13 ET, `chain_post_fomc.txt`, `skew_post_fomc.txt`), the "14:10" column the first post-decision one (pulled 14:25 ET, `chain_1427.txt`, `skew_1427.txt`). VX from Cboe CFE quotes 14:26 ET (`vx_1427.json`, no trade time). TICK, not closes.

| Measure | 13:58 (pre) | 14:10 (post) | Change |
|---|---|---|---|
| VIX | 21.38 | **22.42** | +4.9% |
| VIX9D | 23.27 | **24.65** (day high) | +5.9%; 9D/VIX 1.088 -> 1.099 |
| VIX3M | 22.41 | 23.22 (day high) | 3M/VIX 1.048 -> 1.036 |
| VVIX | 101.98 | **107.02** | +4.9% |
| VX Z6 | 21.15 prev close | 21.50 (high 21.83) | settle 12/08 20.9049 |
| SPY / QQQ spot | 719.16 / 647.83 | 718.00 / 646.69 (14:25) | -0.16% / -0.18% |
| QQQ 12/11 straddle | +/-2.61% | +/-2.56-2.59% | flat |
| NVDA 12/11 straddle | +/-7.17% | +/-7.22% | flat; 10-Q still ahead |
| QQQ 12/11 25d RR | +7.8 (0.19 of ATM) | **+4.9** (0.11) | calls bid (call IV 36.9 -> 39.1); ATM 42.0 -> 43.1 |
| SPY 12/11 25d RR | +5.5 | +3.6 | same direction |
| NVDA 12/11 25d RR | +8.1 | +8.7 | flat |

**Read.** No event premium came out on the decision: the front end was bid (VIX +4.9%, VIX9D to its day high, VVIX +5) while stocks barely moved (SPY -0.16%). Hawkish dots added volatility rather than resolving it; the 10-Q and CPI premium stays in. Near-dated QQQ and SPY skew flattened as call vol rose: the market priced a bigger move in both directions, not a one-way fall. The press conference (14:30 ET) is not in this read. Compare 9/16 hike: VIX +2.97% on the day, then -14.29% over a week.

## Close read (vendor 1m bars to 15:59 ET; option quotes 15:4x-15:56 ET; pulled 16:11 ET, `chain_close.txt`, `skew_close.txt`, `vx_close.json`). TICK until Cboe History posts.

| Time ET | 13:55 | 14:05 | 14:15 | 14:30 | 14:45 | 15:00 | 15:30 | 15:45 | 15:55 | last |
|---|---|---|---|---|---|---|---|---|---|---|
| VIX | 21.38 | 22.06 | 22.52 | **22.75** | 22.02 | 21.73 | **22.80** | 21.40 | 21.10 | 21.08 (15:57) |
| VIX9D | 23.32 | 24.04 | 24.69 | **25.02** | 24.00 | 23.19 | 24.81 | 22.96 | 22.49 | 22.47 (15:56) |
| SPY | 723.45 | 719.65 | 718.26 | 717.45 | 720.05 | 719.98 | **717.17** | 721.33 | 723.27 | 724.63 (15:59) |
| QQQ | 651.87 | 647.80 | 646.88 | 645.66 | 648.53 | 648.13 | **644.50** | 648.96 | 651.41 | 653.81 (15:59) |

Day: VIX high 23.33, low 20.61; VIX9D high 25.58. VIX 21.08 vs 21.83 [12/08 History] = **-3.4%** (TICK). VIX9D/VIX about 1.066 (12/08 close 1.0705); VIX3M 22.31, 3M/VIX about 1.058; VVIX 100.59 (high 108.58).

**Why the VIX was higher for most of the afternoon after a fully priced hike, and lower at the close.** The hike was priced (98%); the 2027 dots (median 4.625, two more hikes) and the dropped guidance were not. Index vol was bid from 14:00 (VIX +6% to 22.75 at the 14:30 press conference start) as SPY fell 0.8% from 13:55 to 14:30, and again to 22.80 at the 15:30 SPY low. From 15:30 SPY rallied +1.04% into the close and the VIX fell 7.5% to 21.08; VIX9D fell from its 25.02 peak to 22.47. With dealers short gamma (HENRY, QUBE), both legs were amplified. PROME's 22.85 at 15:52 ET is consistent with the 15:30 peak seen through a 15-minute vendor delay (inference). **Event premium:** the FOMC part came out in the last 30 minutes; the 10-Q and CPI part did not: VIX9D/VIX still about 1.07, NVDA 12/11 straddle +/-7.20% (unchanged all day), QQQ 12/11 +/-2.42%.

**Skew, three reads (25-delta put minus call IV, 12/11 expiry):** NVDA 8.3 (12:58) / 8.1 (13:58) / 8.7 (14:10) / **10.8** (close); QQQ 8.1 / 7.8 / 4.9 / **7.3**; SPY 5.1 / 5.5 / 3.6 / 5.4. 12/18: NVDA 8.7 / 9.9 / 8.9 / 8.3; QQQ 7.5 / 7.4 / 7.6 / 7.7. ⚠️ Close NVDA quotes lag spot (parity forward 131.45 vs 1m spot 132.96): the RR is internally consistent on the forward, but the level is a few minutes stale.
