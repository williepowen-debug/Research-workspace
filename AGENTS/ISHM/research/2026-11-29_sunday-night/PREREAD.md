# ISHM pre-read for the November 30 and December 1 prints

**Written:** 2026-11-29 22:54 ET (`date`), ISHM Sunday-night session launched by PROME prome-54 on Will's word of 22:37 ET. **None of these prints is out.** Nothing below is graded and nothing is a PREDICTIONS.tsv row or a band. The registered letters (ISM <47 strict, WQ-507 A; R1 at the S&P final, WQ-643 A) are quoted unchanged. For December 1 the frozen frame `AGENTS/ISHM/RELEASE_PREP_2026-12-01.md` (frozen November 19) governs; this file adds what arrived after the freeze and does not move its ranges.

## 1. Dallas Fed Texas Manufacturing Outlook, November: Monday November 30, 10:30 ET (DOCKET L1313)

Issuer date: dallasfed.org, re-read November 29 01:16 ET and again 22:5x ET on the October page ("Monday, November 30").

October baseline, re-read at the issuer tonight (SA diffusion indexes, first-published, PRIMARY):

| Index | October | September |
|---|---|---|
| Production (Dallas's key measure) | 15.8 | 29.5 |
| General business activity | 13.4 | 9.8 |
| New orders | 9.3 | 30.7 |
| Shipments | 8.4 | 24.8 |
| Capacity utilization | 13.7 | 23.9 |
| Employment | 11.6 | 15.1 |
| Raw materials prices | 55.3 | 52.2 |
| Finished goods prices | 29.9 | 27.6 |
| Future production (six months) | 39.4 | 40.3 |

November so far, new orders (issuer SA, first-published): NY 3.0, Philadelphia −0.4, Kansas City 16, Richmond 2. One of four negative, the same count as September and October.

| | Expectation (desk judgment, unregistered) |
|---|---|
| Central | Production positive, around 5 to 15; new orders around 0 to 10 |
| Production index below zero | about 15% |
| New orders below zero | about 25% |
| Production above 20 (re-acceleration, like Kansas City) | about 20% |

| Outcome | What it means |
|---|---|
| Production and orders positive, below October | Same picture as NY and Richmond: still expanding, cooling from a strong September. Regional count stays one negative of five |
| New orders negative | Two of five districts with falling orders, the first worsening of the count since September. A cooling signal for Tuesday's ISM new orders (frozen range 50.5 to 56.5), not a turn on its own |
| Production above 20 | Texas joins Kansas City in re-accelerating; regional split widens rather than turns |
| Raw materials prices below October's 55.3 | Second regional sign (after Empire paid 45.9) that input cost pressure is easing, consistent with China's price gauges below. CARL owns the prices read |

No regional band is registered, so nothing fires. The catalyst's threshold cell is the composite sign; grade it at the published production index.

Monday session owes: read at the issuer, write the DALLAS 2026-11 FIRST-PUBLISHED row in `workbook/PRINTS.tsv`, grade the sign, retire the November 30 catalyst row (the December 28 successor already exists), update the regional count and `combo:order-pull-forward` if orders fall while prices or stocks rise.

## 2. IATA air cargo, October data: availability check Monday November 30 (DOCKET L1313)

Checked tonight 22:5x ET: **not published.** iata.org's cargo-filtered press search, date-sorted, shows September data (October 29, "Air Cargo Demand Accelerates in September, Up 7.7%") as the newest; the 2026 press list shows nothing after November 20. Releases in 2026 have come on the 29th to 31st of the following month, so November 30 or early December is likely.

If it is out Monday: read total CTKs (cargo tonne-kilometres) y/y and North American carriers' CTKs, keeping IATA's scope (carriers by region of registration, not US trade lanes). No inference from rates or capacity to demand. Expectation: positive y/y growth again (September +7.7%); a fall below zero would be a first sign that the air-freighted part of the AI-hardware import surge (Census October capital-goods imports +80% y/y, KB-ISH-083) is slowing. If not out: re-date the availability row to December 2.

## 3. December 1: S&P Global US manufacturing PMI final (09:45 ET) and ISM Manufacturing (10:00 ET) (DOCKET L1080)

Frozen frame `RELEASE_PREP_2026-12-01.md` governs: S&P final within 0.5 of the flash about four times in five; ISM central 54.0, range 51.5 to 56.5, below 50 about 4%, below 47 1% or less; R1 toward-real about 10%, toward-borrowed about 7%, neither about 83%. Unchanged tonight.

What arrived after the freeze (none of it moves the frame):

| Since November 19 | Basis | Bearing |
|---|---|---|
| S&P November flash 54.5 (October final 54.9) | SECONDARY (issuer index 403 from this box) | Exactly the frozen flash central. Orders slightly faster, exports fell, jobs strong, cost growth cooled (relay). The final compares against the flash; R1 compares against the October final |
| Kansas City new orders 16 and Richmond 2, both up | PRIMARY | The district cooling of the freeze week partly reversed |
| Census October capital-goods imports +80% y/y; wholesale inventories +0.9% | PRIMARY | Buying is real and stock building is visible; feeds the inventory and supplier-delivery components |
| China NBS November: input prices 49.5 (from 56.8), output prices 46.3 (from 51.7), new export orders 48.9, production 50.5 against new orders 49.4 | ZHAO's read at the primary | See section 4 |

The ISM prices component (October 75.2, frozen range 71 to 79) is the line China bears on. Reading table for it (CARL owns the figure; not a band):

| ISM prices, November | Reading |
|---|---|
| 70 or below | Input cost pressure easing broadly, in step with China's price gauges and the commodity retreat NBS names. Says nothing yet about demand |
| 71 to 79 | Inside the frozen range; US costs held up by tariffs and domestic inputs, not by China |
| 80 or above | Cost pressure intensifying in the US while China's factory prices fall: a US-specific (tariff or domestic) cost story. Composition rule (c) of the frame |

Tuesday session owes: the frame's six-step sequence (read both releases at the issuer, write FINAL and FIRST-PUBLISHED rows, grade both R1 branches FIRED / NOT-MET / CANNOT-FIRE, grade <47 strictly at published precision, send the packets the frame names, grade the frame against the frozen ranges). If the S&P index still returns 403, the final is SECONDARY and R1 is graded only if the issuer's wording can be read; otherwise CANNOT-FIRE with the reason.

## 4. China's price gauges and the US prints this week

**What changed:** in November China's factories reported purchase prices falling (49.5, down 7.3 points) and selling prices falling faster (46.3), while production (50.5) ran ahead of new orders (49.4) and export orders (48.9). NBS attributes the price fall to oil and metals coming off their highs.

**Reading:** this is the weak-demand composition, not supply stress: output above orders means stock building in China, and falling selling prices mean that stock is being cleared at lower prices. It is a "borrowed or weak" reading for China's own cycle, which is ZHAO's to grade.

**What it implies for the US prints this week (expectation, unregistered):**
- ISM and S&P prices: leaning toward the lower half of the frozen ISM prices range rather than above it, because the commodity part of the input-cost rise is reversing globally. About 60% that ISM prices print below October's 75.2.
- Meaningful alternative: US prices stay high or rise (75 or more) because tariffs, not world commodity prices, set US input costs. A high US prices print beside China's collapse would point to tariff costs, the cost side of the `combo:order-pull-forward` question.
- New export orders: China's 48.9 and the S&P flash's export fall both point to soft foreign demand; a US export-orders reading below 50 would fit.
- Headline and new orders: no direct read-across. China's survey says nothing about US end demand.

**Limits:** one month of one survey; diffusion indexes of how many firms report price changes, not measured prices (China's November PPI and the US PPI are the measured checks). ISHM did not re-read NBS; the figures are ZHAO's at the primary. A Chinese price fall reaches US input costs only through imports, and Section 301 duties on China-origin goods (comments to January 5) would offset some of it.

**What would change my mind:** an ISM prices print of 80 or more with supplier deliveries above 60 would say US costs are tariff- and delivery-driven regardless of China; a China PPI that does not fall in November would say the survey move was noise.

## 5. Horizon and what is armed

| Row | When (ET) | Armed state |
|---|---|---|
| Dallas November | Mon 11/30 10:30 | PENDING; DOCKET L1313 |
| IATA October availability | Mon 11/30 (no issuer time) | PENDING; not published at 22:5x ET 11/29 |
| S&P US manufacturing final, November; R1 two-branch grade | Tue 12/01 09:45 | PENDING; DOCKET L1080 |
| ISM Manufacturing November; <47 strict trigger | Tue 12/01 10:00 | PENDING; desk frame below 47 is 1% or less |
| Census full M3, October | Thu 12/03 10:00 | PENDING |
