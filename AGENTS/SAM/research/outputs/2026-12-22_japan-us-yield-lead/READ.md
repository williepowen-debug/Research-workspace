# Do Japanese long yields lead U.S. long yields? 2026-12-22

**Written:** 2026-12-22, SAM, at PROME's request (15:37 ET), for BOND. No trade, no change to any SAM line.

**Answer:** At horizons of a day to a week, NO usable lead. The two markets move together during Tokyo hours. After Tokyo's yields are fixed (15:00 JST), Japan's move says almost nothing about the rest of the U.S. day, and nothing about the next day. The larger dated effect runs the other way: New York's session into the next Tokyo fixing.

## 1. Both directions, split at the Tokyo fixing

Coefficient = bp of the second market per 1bp of the first. Hourly Treasury futures scaled to bp; MOF closes. HAC t in brackets.

| Test | 10Y, Aug 2024+ (n 548) | 10Y, 2026 (n 223) | 30Y, Aug 2024+ (n 548) | 30Y, 2026 (n 223) |
|---|---:|---:|---:|---:|
| Same hours: Japan and U.S. futures in Tokyo time | 0.42 (8.2) | 0.45 (6.7) | 0.29 (5.8) | 0.28 (4.8) |
| **Japan leads: after the fixing to 15:00 ET** | 0.01 (0.1) | 0.01 (0.2) | 0.06 (1.2) | **0.14 (2.7)** |
| **U.S. leads: prior New York hours into Japan's change** | 0.34 (9.9) | 0.58 (12.7) | 0.35 (6.1) | 0.53 (7.6) |

- **One exception:** 30Y in 2026, 0.14. A 10bp rise in Japan's 30Y goes with about 1.4bp more later that day; the regression explains about 4% of the variation. One of eight samples run (two maturities, four samples) shows it, plus its own event-day-removed version. Treat as weak.
- **Next day, daily closes since 2022 (1,164 days):** 10Y -0.11 (t -1.9), 30Y -0.01 (t -0.1). No positive carry-over.
- **Same-hours movement is not transmission.** It contains news both markets read at once.

## 2. Japan-origin days (Japan's change not explained by the prior U.S. session, beyond 1.5 sd)

| | Days (2026) | U.S. in Tokyo hours | U.S. after the fixing | Higher after | Base rate |
|---|---:|---:|---:|---:|---:|
| 10Y up | 35 (17) | +2.7bp | +0.9bp | 60% | 51% |
| 10Y down | 26 (17) | -3.1bp | +1.7bp | 62% | 51% |
| 30Y up | 26 (13) | +2.6bp | +0.2bp | 54% | 51% |
| 30Y down | 26 (17) | -2.5bp | -0.3bp | 46% | 51% |

## 3. After a run like this one (Japan 10Y up 15bp or more in five sessions)

| U.S. 10Y afterwards | Since 2022: average, share higher | Base | 2026: average, share higher | Base |
|---|---|---|---|---|
| 5 sessions | -2.9bp, 36% | +1.4bp, 54% | -7.6bp, 25% | +1.7bp, 55% |
| 17 sessions | -8.5bp, 32% | +4.7bp, 56% | -6.9bp, 33% | +6.1bp, 64% |
| 26 sessions | -5.7bp, 47% | +7.2bp, 58% | -5.7bp, 44% | +10.0bp, 71% |

**Days 23, separate episodes 10 since 2022; 13 days, 5 episodes in 2026.** Too few and overlapping to claim a reversal. They do not support "Japan's rise pulls U.S. yields higher". Spread afterwards was not wider than the base (17 sessions: 17bp against 26bp).

## 4. This episode

| Date | Japan 10Y | U.S. in Tokyo hours | U.S. after the fixing |
|---|---:|---:|---:|
| 12/16 | -0.7 | +0.6 | +4.2 |
| 12/17 | +8.7 | +2.9 | +3.4 |
| 12/18 | +3.2 | +0.4 | +0.2 |
| 12/21 | +1.1 | 0.0 | +2.9 |

U.S. 10Y par +18bp. Futures account for about 14.7bp: about 4 in Tokyo hours, about 11 after. The rise began in New York hours on 12/16, before Japan's 12/17 jump. So Japan was not the main or first mover here; its share is about 4bp at most in Tokyo hours, and that is a ceiling, not an attribution.

## 5. Common causes

- Removing CPI, payrolls, Fed and two bank-earnings date classes leaves the result unchanged: 2026 Japan-leads 10Y 0.05 (t 0.5), 30Y 0.16 (t 2.7), n 188.
- A same-day Brent control barely moves the daily link (10Y since 2022, 0.51 to 0.49). Oil is a separate mover, not the explanation of the link.
- Not removed: PCE, Treasury auctions, Bank of Japan days, unscheduled news.

## 6. For BOND

**This does not argue for a wider or a more one-sided U.S. long-yield range than BOND's.** For scale: a 10bp surprise in Japan's 30Y from the budget and bond plan would normally go with about 3bp on the U.S. 30Y overnight, and perhaps 1bp more that day. BOND's one standard deviation to 1/29 is 25bp.

## Limits

- **Short horizons only.** A slow pull over months (Japanese money staying home, a higher global term premium) is NOT tested here and is not disproved.
- Hourly futures begin August 2024. The split window's Tokyo leg starts at 15:00 ET the day before, so it includes a little late New York trade. Continuous-contract roll days remain, except moves of 3 points or more.
- 2026 has a stronger New York-to-Tokyo link than earlier years, so the relationship is not stable.
- 12/21 U.S. par values are from the Treasury, not yet on FRED.

**Files:** `lead.py`, `split.py`, `evidence/lead_out.txt`, `evidence/split_out.txt`. **Sources:** MOF jgbcme_all and jgbcme; FRED DGS10, DGS30; yfinance ZN, ZB, Brent; event dates `AGENTS/KREW/collection/events/EVENT_DATES.tsv`.

**Omitted at first, added 12/22 (KURA Run 23):** the weekly 10Y test since 2022 (n 259, `evidence/lead_out.txt`) has a rise in Japan's yield followed by an OPPOSITE US move the next week, -0.46 per 1bp, t -2.3. It gives no support to 'Japan pulls US yields higher' and does not change the answer. It is one significant result among several tests and is not a trading signal.
