# Monday 12/07 open: Nvidia's implied move and the Gulf weekend (DOCKET L1462 part b)

**Written:** 2026-12-07 10:21 ET (`date`), VIOLET, PROME due-row wake (context 36de6670). Every figure below is a vendor (yfinance) delayed quote or a Cboe CFE delayed futures quote, TICK basis, **not a Cboe close**. Raw reads: `chain_1020.txt` (pulled 10:20:20 ET; option last trades 10:00 to 10:05 ET), `chain_1002_quotes0947.txt` (pulled 10:02 ET but quotes were 09:46 to 09:47 ET, i.e. before the 10:00 settling time: context only), `vx_1002.json`, `vx_1020.json`.

## 1. Nvidia options, Monday vs Friday

Open interest is the vendor's `openInterest` field: OCC's figure after Friday 12/04 (prior-day vintage), not today's.

| Expiry | Fri 12/04 (spot 138.81, last trades 15:59 ET, 139 strike) | Mon 12/07 10:00-10:05 ET (spot 130.16, 130 strike, bid/ask mid) | Mon bid / ask (call; put) | OI call / put (12/04 vintage) |
|---|---|---|---|---|
| 12/07 (today) | 6.55 = ±4.72% | 2.94 = **±2.26%** | 1.50/1.53; 1.42/1.43 | 281 / 26,626 |
| **12/09** (10-Q deadline + FOMC) | 10.17 = **±7.33%** | 8.35 = **±6.42%** | 4.15/4.20; 4.15/4.20 | 162 / 6,598 |
| 12/11 | 11.90 = ±8.57% | 11.20 = **±8.60%** | 5.65/5.70; 5.50/5.55 | 1,807 / 10,016 |
| 12/18 | not read | 15.12 = ±11.62% | 7.60/7.70; 7.45/7.50 | 25,073 / 36,211 |

- **Spot:** 130.16 at 10:20 ET, **−6.23%** vs 138.81 [12/04 close]. Friday evening extended hours had printed 133.84; Sunday-night 23-hour trading about 137 (one Yahoo headline, not verified). ⚠️ The 09:30 vendor bar carried 53.7M shares: it likely folds in the overnight session (DOCKET L1419, not checked); open/high/low/volume are suspect.
- **Reading:** the 12/09 implied move **fell** from ±7.33% to ±6.42% (dollars 10.17 → 8.35) after the stock gapped −6%. The 12/11 move is flat (±8.57% → ±8.60%). So the market took part of the filing risk out through the price and kept the premium for the days after 12/09 (12/10 CPI; Jensen Huang's classified House Intelligence hearing Thu 12/10, per the committee's release as read by WALTER, SIG-W-20261207-005; VULCAN's). Implied vol on the 12/09 options 87 to 94%, 12/18 about 80%: the 12/09-12/11 humps remain.
- **Basis caveat:** Friday's figure is last trades at the 139 strike; Monday's is bid/ask mid at 130. Same method family, not identical; the 0.9-point fall is larger than the method gap (Friday's 12/09 bid/ask was not recorded).
- **Index vs single name:** QQQ 12/09 645 straddle ±2.41% (bid 15.47 / ask 15.63; OI 193 / 1,986), 12/11 ±3.21%; SPY 12/09 722 ±1.54% (11.08 / 11.14; OI 51 / 996), 12/11 ±2.08%. NVDA/QQQ 12/09 ratio 2.66×. COR1M **17.33** (10:21 ET, TICK) vs 15.00 [12/04 History]: correlation up 2.3 points, still low; the 25 line is far.

## 2. VIX complex (vendor, delayed to about 10:05 ET)

| Gauge | Mon 12/07 10:05 ET | Fri 12/04 Cboe History | My line |
|---|---:|---:|---|
| VIX | 22.84 (day 21.33 to 23.51) | 21.67 | RISING_VOL band 20-30: **unchanged** |
| VIX9D | 25.25 (open 25.63) | 22.55 | |
| **VIX9D / VIX** | **1.106** | 1.0406 | **over 1.05 intraday since the open; a close decides** |
| VIX3M / VIX | 1.017 | 1.0401 | flattening, not inverted |
| VVIX | 104.92 | 101.44 | under 120 |
| VIX1D | 13.57 | | today itself priced calm |
| VX Z6 (CFE delayed) | 21.45 (prev 20.71) | 20.6876 settle | 1.4 under spot: futures still price a fade by 12/16 |

Z6's day low of 19.60 in the delayed quote feed is from the overnight session and is not trusted (one print, no time).

## 3. The Gulf open

- WTI 82.84 (−0.37%), Brent 91.60 (−0.03%) at 10:20 ET (fetch.py, about 10 minutes behind). USO 138.03 (−0.40%).
- OVX has no intraday vendor series. Proxy: USO 01/08 (32 days) at-the-money IV 39.8 call / 37.0 put; 01/15 40.8 / 37.1. OVX was 41.45 [12/04]. ⚠️ USO at-the-money IV is not OVX's variance strip; direction only. Proxy OVX/VIX about 38.5 / 22.84 = **1.69, CALM** (WATCH 2.95).
- **So what:** the weekend reports (Marisks counts six tanker attacks off the UAE east coast in about 48 hours, with the first reported seafarer death on the Nave Andromeda 12/5, JMIC unconfirmed; a tanker hit at anchor off Khor Fakkan 12/6; CENTCOM disabled the blockade runner Fogas 12/6; a Houthi drone on Riyadh 12/6; Ghawar's eighth elevated night, BRENT's; WALTER SIG-W-20261206-001 and SIG-W-20261207-003) added **no** oil premium and no oil-vol at the open. **Correction to the launch brief:** the F-16's cause IS now on the record: CENTCOM 12/6 says the pilot ejected "due to incorrect targeting by another U.S. aircraft" (WALTER SIG-W-20261206-001, CBS read by WALTER's helper). Not an Iranian air-defence signal.

## 4. What changes in my reads (own written rules)

| Item | Rule | Today | Change? |
|---|---|---|---|
| Regime | thresholds.py bands on a SETTLE close | VIX 22.84 TICK | **No: RISING_VOL**, confirmed on 12/04 History; 12/07 decided by tonight's History |
| VIX9D/VIX vs 1.05 | "VIX9D/VIX over 1.05 on a close" (STATUS change-my-mind; KB-VIO-367 reads pre-event premium here) | 1.106 intraday | **Not yet a close.** If it closes over 1.05 it is the event premium for 12/09-12/10 (three events inside 9 days); a second leg also needs COR1M rising toward 25 |
| Curve shape | 3M/VIX inversion = peak marker | 1.017 | Steeper front hump, flatter 3M; no inversion |
| Convergence | re-scored on closes | — | Not re-scored on TICK; front curve 3 → 4 candidate if 9D/VIX closes over 1.05 |

## 5. Armed rows (not graded)

- **VIO-PRED-13** (any VIX close ≥ 25.00, 12/07-12/11, registered 25%; D:L1464): VIX intraday high 23.51; VIX9D at 25.25 says near-term vol is already priced around 25. Unscored current view about 30% (unchanged).
- **VIO-PRED-12** (12/10 close under 20.00, registered 40%; D:L1463): needs about −12% from 22.84 in three sessions with the 10-Q and CPI inside. Unscored current view about 30% (was about 35%).

## 6. Wed 12/09: what each outcome would show

The 10-Q deadline is 17:30 ET, after the 16:15 VIX close. If Nvidia files after 16:00, **the 12/09 VIX close carries the FOMC only and the 12/10 close (VIO-PRED-12's) carries the 10-Q reaction and the 08:30 CPI together.** Separate by EDGAR acceptance time.

| Outcome | NVDA options | VIX complex | Rows |
|---|---|---|---|
| 10-Q files clean, FOMC as priced | 12/11 straddle collapses toward the 12/18 term (IV 92 → about 60-70) | 9D/VIX back under 1.0; VIX 20-21 | PRED-12 alive, PRED-13 fades |
| 10-Q with revenue effects or restatement, or not filed by 17:30 | move beyond ±6.42%; 12/18 IV holds over 80 | 9D/VIX stays over 1.05; VIX toward 24-26 if COR1M rises; single-name only if COR1M stays under 20 | PRED-13 route; PRED-12 near dead |
| FOMC surprise (hawkish) | NVDA moves with QQQ | index-wide: COR1M up, SPY beyond ±1.54% | the index route to 25 |

## 7. Forward view (material, unscored)

Expect (about 60%): the front stays bid into 12/09 (9D/VIX over 1.05 into Tuesday's close), then volatility is sold as the events clear; VIX 20-22 by the 12/10 close. Alternative (about 30%): a 10-Q with revenue effects or a missed deadline, NVDA beyond ±6.4%, VIX 24-26 with COR1M toward 20-25. Horizon 12/07-12/11. What would change my mind: COR1M over 25; VVIX over 120; 3M/VIX under 1 (peak marker); NVDA 12/18 IV not falling after the filing.
