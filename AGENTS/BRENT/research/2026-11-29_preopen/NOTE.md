# BRENT pre-open note — Sunday 29 November 2026, night (for Monday 30 November)

Session brent-preopen-2026-11-29, launched by PROME prome-54 (laptop) on Will's word 21:13 ET. Boot 21:13 EST; times from `date`. No trades, no spend, no external sends. Plain `curl` and the yfinance vendor library, no identity change. Raw captures: `raw/` (tag p1, 21:15:42 EST), `opec/`, `saudi/`.

## 1. OPEC+ releases of 11/29 (PROME DOCKET line 1312)

| Item | Finding | Basis |
|---|---|---|
| 42nd ministerial (ONOMM) statement | Re-read; body text identical to the 13:3x EST read; `last-modified: Sun, 29 Nov 2026 15:39:44 GMT` unchanged | `opec.org/pr-detail/628-29-november-2026.html`, curl 200, `opec/text_628.txt` [CONF primary] |
| Q1 2027 rollover in the text? | **No.** No production number, no table, no quarter named. Item 5: the countries "agreed to continue consultations and assess market developments, through existing mechanisms, with a decision on the required production levels for the subsequent period to be taken using the MSC assessment results at the 43rd ... Meeting on 6 June 2027, or earlier, if market conditions may permit." Current levels stand by default until then [INFERRED; the wires' "rollover through Q1" is their reading] | same |
| 2027 baseline / capacity audit | Item 4: the Maximum Sustainable Production Capacity (MSC) assessment is endorsed "as a reference for determining 2027 production baselines, while noting that some Participating Countries requested further deliberations with the independent consultants to be concluded by the end of March 2027." No baselines published | same |
| Next meetings | 43rd ONOMM **6 June 2027** (items 5 and 7, stated). JMMC: "to be held every two months" (item 2); **no JMMC date named** | same |
| 69th JMMC release | **SEARCH-NOT-FOUND at primary, 21:20 EST.** pr-detail ids 621–760 × `29-november-2026`, 621–700 × `30-november-2026`, 620–640 × `28-november`, `1-december`, `01-december`: only 623 (seven-country statement) and 628 (ministerial). Positive control: the 67th and 68th JMMC releases resolve at the same short-id form (`612-2-august-2026`, `617-4-october-2026`, both 200, titles "Meeting of the Joint Ministerial Monitoring Committee"), so this probe can find a JMMC release. One web search: none. Whether the 69th JMMC met on 11/29 is not confirmed at primary | probe log in this session; `opec/x_*.html` |

So what: nothing new since the afternoon read. The OPEC+ quota lever is parked until 6 June 2027 or an earlier call; no Phase 2 unwind lever is scheduled before then. No gate, letter or level keys on it.

## 2. Houthi claim of strikes on Saudi Arabia, 11/29 (WALTER SIG-W-20261129-015)

**Verdict: NOT FOUND — neither confirmed nor denied by Aramco or the Saudi Press Agency at 02:18Z 11/30 (21:18 ET 11/29).**

| Source checked once, directly | Result |
|---|---|
| Aramco newsroom `aramco.com/en/news-media/news` and `/news-media` (200, no challenge) | Newest item **25 November 2026** (Shaheen project, Korea). Nothing on Jeddah, Shedgum, Uthmaniyah, Al-Ahsa or any attack |
| SPA `spa.gov.sa/en` and `spa.gov.sa/` (200, no challenge) | Homepage feature list only (EN 8 items, AR 5; newest about 11/29 14:52Z): tourism, budget, the Defence Minister at the Mecca defence pact committee. Nothing on the claims. The full news feed is rendered by the browser and was NOT read: a limit of this check |
| SPA, site-restricted web search | Newest relevant SPA item: **27 November 04:00Z**, Bahrain's statement condemning the Jazan refinery and port attacks and "attempts to strike sites in Ras Tanura Governorate, near Jeddah Islamic Port, in the city of Riyadh", which "Saudi air defenses thwarted" (`spa.gov.sa/en/N2737454`, read) [CONF that SPA carried it; it is Bahrain's statement, dated before the 11/29 claims] |

Record only: SPA's 11/27 framing of Ras Tanura is "attempts ... thwarted". It does not settle the REPORTED loading halt (one CNN source, 11/26); a halt can be precautionary.

## 3. Prices by named contract (vendor yfinance; NOT settlements; Monday 11/30 session began 18:00 ET Sunday)

| Contract | Fri 11/27 daily bar [EST] | Sun 11/29 last print, ET [EST] | Note |
|---|---|---|---|
| Brent January **BZF27** | 95.44 | 94.95 (18:50, zero-volume row) | Last trade Mon 11/30 (vendor expireDate 2026-12-01 00:00Z); no positive-volume one-minute bar tonight |
| Brent February **BZG27** | 90.84 | **91.20** (21:04) | **Pinned contract from Mon 11/30** (REGISTRY ①); `BZ=F` already points here (expireDate 2026-12-31 00:00Z) |
| Brent March BZH27 | 88.05 | 88.18 (20:57) | |
| Brent April BZJ27 | 85.94 | 85.58 (20:32) | |
| WTI January CLF27 | 83.08 | 83.49 (21:04) | Last trade 12/21 (vendor) |
| WTI February CLG27 | 81.96 | 82.30 (21:04) | |
| ULSD January HOF27 | 3.68/gal | 3.7002 (21:03) | crack vs CLF27: **$71.92** (3.7002×42 − 83.49) |
| USO | 137.77 (11/27 13:00 close) | — | equity, closed |

⚠️ The vendor's 11/25 and 11/27 daily bars carry identical volumes on every contract (e.g. BZF27 19,622 both days): a vendor defect tell. The 11/27 levels match WALTER's secondhand settles, but are carried as estimates, not settlements. Overnight volume is thin (BZG27 659 contracts by 21:04). Dated Brent (FRED) 91.80 as of 11/24 is physical spot and does not roll.

## 4. What the roll does to the distance to my gates

The roll changes nothing in the world; it moves the graded level down by the January−February spread, about **$4.60** on Friday's bars (95.44 − 90.84). REGISTRY ④: a switch alone never fires or un-fires a line.

| Line (REGISTRY / TRACKER) | On January BZF27, Fri | On February BZG27, Fri → Sun 21:04 | Effect |
|---|---|---|---|
| MKT-BZ-F-BELOW-85 | 10.44 above (12.3%) | 5.84 → **6.20 above (6.8%)** | Cushion cut by $4.60 by the roll alone |
| MKT-BZ-F-BELOW-75 / -70 | 20.44 / 25.44 above | 16.20 / 21.20 above | Same $4.60 |
| MKT-BZ-F-ABOVE-100 | 4.56 below | 8.80 below | Fired 7/23, no revert: stays fired |
| MKT-BZ-F-ABOVE-120 / -140 | 24.56 / 44.56 below | 28.80 / 48.80 below | Farther |
| FALCON kill #4, $80 (series not yet set) | 15.44 above | 11.20 above | Depends on which series FALCON adopts (reply sent) |
| TRACKER line 11, M1−M3 on the pin (flag at < 0) | BZF27−BZH27 +7.39 | BZG27−BZJ27 +4.90 → **+5.05** (20:32 same minute) | A −$2.49 step that is ROLL-INDUCED, not compression |
| R-CURVE-VETO (BG-02 C6, refuse-only) | — | Matched 9/10 base BZG27−BZJ27 = **+5.76** (94.61 − 88.85, vendor daily, pulled tonight; 94.61 reproduces the REGISTRY's recorded 9/10 BZG27) | Current +5.05 is under it: the veto would refuse a throughput-only fire. Nothing is armed |
| TRACKER line 10, WTI−Brent month-matched (> +5) | Jan pair −12.36 (expiry-distorted) | Feb pair −8.88 → **−8.90** | Month-matched, so the Brent roll does not move it; the watch "Brent−WTI Feb over $10" is not met |
| Diesel (TERRY $95 condition) | — | Jan crack $71.92 | Far below |

## 5. Inbox drained (step 6 / 6b)

12 items, all logged in `board_log.tsv` and filed. WALTER 10: -004 (my own grade relayed, noted), -005 El Segundo (run-state NOT FOUND by one search; no Chevron statement on the 11/28 quake found; noted), -006 small items (Pakistan troops, Riyadh intercept, Novoshakhtinsk, Rystad runs: noted, owners FALCON/OSPREY), -011 and -014 California flood watches (info-only, AEOLUS), -012 Gulf sweep (mine claims logged on combo:gulf-access-cost), -015 Houthi claims (acted: check above, combo:yanbu-bypass), 20261130-001 Iran sweep (acted: Ras Tanura and Jazan restart still not found; BZF27 94.95 reproduced), -003 China PMI 49.4 (noted; ZHAO grades; input prices unverified), -006 UNCTAD (noted, freight record through August on combo:gulf-access-cost; the host's 37% and $1M-a-day are unverified). Top-level 2: PROME grade-check (acted: SPR row reworded), FALCON kill #4 series ask (acted: reply packet).

## 6. Forward view for Monday 30 November (unscored outlook; no registered row)

- **Base case (about 70%):** Brent February settles Monday between $88 and $94. The Sunday reopen priced the Houthi claims as unconfirmed (+$0.36 thin). Horizon: Monday's settle.
- **Upside alternative (about 15%):** above $94, needing an Aramco/SPA damage statement at Shedgum, Uthmaniyah or Jeddah, a Saudi Red Sea port notice, or a named hull mine hit confirmed by UKMTO or an owner. Tell: Brent−WTI February past $10 and M1−M3 past the +5.76 matched base.
- **Downside alternative (about 15%):** below $88, on traction for the Oman Houthi–Saudi truce initiative (a Houthi official's claim, 11/29) or the surplus framing (EIA +1.47 mb/d Q4 build, IEA +1.7, forecasts).
- **COT #16 (after 15:30 ET):** expect JOINT NOT-SPENT a tenth time (about 90%): reaching the deadband needs a fall of 19,472 in managed-money shorts, more than the largest weekly change (+15,419) in the 15-row ledger.
- **What would change my mind:** an operator statement of lost capacity on the west coast route. That is the one route left for Saudi exports while Hormuz is closed.
