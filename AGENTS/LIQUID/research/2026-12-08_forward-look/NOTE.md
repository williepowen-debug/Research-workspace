# Forward look 2 of 4: the year-end cash squeeze meeting forced sellers. LIQUID, Tue 2026-12-08

**Asked by:** Will 15:22 ET 12/08 ("I have been seeing warnings about liquidity and over night repo"), launched by PROME (prome-92) on WILL_QUEUE row 867; DOCKET line 1529; common brief `PROME/reports/2026-12-08_forward-looks/BRIEF.md`. Research only: no gate, threshold, band or frozen prediction changed. One new prediction registered by my own rule (LIQ-12, §6).
**Written:** 2026-12-08 from 15:37 ET (`date`). Data reads 15:30 to 15:36 ET. Reproduce: `month_end.py` (output `month_end_out.txt`), reserve estimate (`reserves_est.txt`), dealer and leverage pulls (`leverage_out.txt`, `cftc_out.txt`, `ofr_out.txt`), auction settlements (`settlements.txt`); raw API files in this folder.
**Sources:** NY Fed Markets API (repo operation results with collateral split and the facility's offering rate; SOFR, TGCR, EFFR with percentiles; primary dealer statistics; Treasury operations), NY Fed Desk schedule page (read 15:35 ET), FRED (IORB, WRESBAL, WRBWFRBL, WTREGEN, RRPONTSYD, WSHOBL, WALCL; latest-revised), Treasury Daily Treasury Statement API (TGA closing balance), TreasuryDirect securities API (announced auctions), CFTC TFF raw files (`cftc_tff_rates.py`), OFR Short-term Funding Monitor API, yfinance (raw closes, `auto_adjust=False`; 12/08 figures are intraday 15:35 ET). Web search (secondary) for the Treasury cash assumption, FINRA margin debt and the press account of 11/27 to 11/30.

## 1. The month-end record, 12/31/2025 to 11/30/2026

Facility = the NY Fed Standing Repo Facility, total accepted across both daily operations. Gap = SOFR 99th percentile minus IORB, same date. Quiet base = median gap over business days 6 to 15 before the month-end. Fade = business days until the gap is back within 2 bp of the base AND the facility is under $1B.

| Month-end | Facility on the day, $B (Treasury / mortgage / agency) | Largest facility day in the window | SOFR − IORB | Gap (p99 − IORB) | Peak gap | Quiet base | Days to fade | Facility rate (offering rate, NY Fed API) |
|---|---|---|---|---|---|---|---|---|
| **12/31/2025 (QE, year-end)** | **74.60** (31.50 / 43.10 / 0) | 74.60, 12/31 | +22 | **+35** | +35 | +12 | 2 (1/02 still $22.8B) | 3.75 (IORB 3.65) |
| 1/30/2026 | 0 | 0.03 | +3 | +13 | +13 | +8 | 3 | 3.75 |
| 2/27 | 0 | 9.00 (3/02) | +3 | +13 | +17 (3/02) | +10 | 3 | 3.75 |
| 3/31 (QE) | 0 | 0.75 | +3 | +13 | +13 | +8 | 3 | 3.75 |
| 4/30 | 0 | 0.02 | +1 | +10 | +10 | +8 | 1 | 3.75 |
| 5/29 | 0.01 | 0.11 | −2 | +7 | +9 | +2 | 7 | 3.75 |
| 6/30 (QE) | 0 | 0 | +3 | +15 | +15 | +6 | 2 | 3.75 |
| 7/31 | 0 | 0.01 | +1 | +10 | +10 | +4 | 5 | 3.75 |
| 8/31 | 0 | 0.10 | +3 | +12 | +12 | +6 | 2 | 3.75 |
| 9/30 (QE) | 1.20 (1.20 / 0 / 0) | 1.20 | 0 | +9 | +9 | +5 | 1 | 4.00 (IORB 3.90 from 9/17) |
| 10/30 | 0 | 0.03 | +5 | +13 | +15 (11/03) | +6 | 5 | 4.00 |
| **11/30** | **41.67** (8.22 / **33.45** / 0) | 41.67, 11/30 (11/27 23.15; 12/01 34.01) | **+13** | **+20** | +20 | +8 | **4** (12/04 +8, $0.001B) | **4.00** |

Mid-month days worth knowing: **2/17/2026 facility $30.5B** (day after Presidents' Day, coupon settlement; gap +24), **4/15/2026 $10.5B** (tax day), **12/15/2025 $16.8B and 12/16/2025 $4.0B** (last year's December tax date).

**Is each one hotter than the last?** No, that is an artefact of two points. The 2026 month-end gaps run +13, +13/17, +13, +10, +7/9, +15, +10, +12, +9, +13/15, +20: flat for ten months, then November the hottest of 2026 by 5 bp. Year-end 2025 (+35, $74.6B) was hotter than November on every measure. What IS new in November is the facility take-up: $41.67B after ten month-ends at $0 to $9B. The quiet-day gap now (+8 to +9) is above early October (+5 to +6) but equal to January to April 2026 (+8 to +10), so it is a return to Q1 levels, not a new high.

**SOFR against the facility's own rate (primary: the offering rate on each NY Fed operation is 4.00).** 11/30: SOFR 4.03, 25th percentile 4.00, 75th 4.07, 99th 4.10: **more than half the volume traded at or above the Fed's 4.00.** 12/01: SOFR 4.02, 25th 4.00. 11/27: SOFR 3.98, 75th 4.03. 12/02: 3.99. So on 11/30 and 12/01 the facility was the cheaper source for any eligible borrower, which is why it was used. For scale, on 12/31/2025 SOFR was 12 bp above the facility rate (3.87 vs 3.75) and the 99th 25 bp above; on 11/30 the median was 3 bp above and the 99th 10 bp above. The press figure $74.6B for 12/31/2025 is VERIFIED at the NY Fed API.

**What the mortgage-backed share means.** On 11/30, $33.45B of $41.67B (80%) was lent against agency mortgage bonds; on 11/27 it was 2%, on 12/01 34%, on 12/02 4%, on 12/03 $1.0B of $1.01B. Facts: the facility lends at one rate (4.00) whatever the collateral, Treasuries, agency debt or agency mortgage bonds; its counterparties are primary dealers and eligible banks; who borrowed is published only with a roughly two-year lag (UNKNOWN today). Inference, not established: mortgage-bond repo normally costs more than Treasury repo, so when month-end lifts all repo rates above 4.00 the facility is the biggest saving for borrowers holding mortgage bonds; the holders who finance agency mortgage bonds in repo are dealers (their own inventory, $113.2B net long agency MBS [11/25]) and the clients they finance, chiefly mortgage REITs (dealer repo borrowing against agency MBS $893.8B [11/25]). Mortgage REIT shares are down hard: AGNC $7.66, −37% from its 1/27 high and −13% in a month; REM −35% and −9% (raw prices, dividends excluded, so the loss to a holder is smaller). So the 11/30 mortgage bulge reads as month-end financing of mortgage bonds by dealers on behalf of leveraged mortgage holders who are already under pressure. That is the one piece of the November print I would not call pure calendar.

## 2. The cash calendar, 12/09 to 1/05

Ex-facility reserves are estimated: prior Wednesday's reserves + TGA + reverse repo (H.4.1 levels) minus the day's TGA (Daily Treasury Statement) and reverse repo. Calibration: on 12/31/2025 the estimate (2,844) missed the actual ex-facility level (2,779 = 2,853 Wednesday level − 74.6 facility) by **$65B**, so treat every estimate as ±$70B. On that basis 11/30 ran about **$2,799B** before the facility (TGA $1,031.8B that day, the second-highest close of 2026 after $1,052.5B on 10/27), 11/27 about $2,865B, 12/01 about $2,888B, 12/04 about $3,003B (facility $0).

| Date | Event | Size where a primary gives it | Direction |
|---|---|---|---|
| Wed 12/09 14:00 ET | FOMC (HENRY's ground; hike priced 98, ORACLE 12/08). IORB and the facility rate reset together; my gauges are date-matched, so the reset is not a spread move | — | watch for balance-sheet or facility language (HENRY) |
| Thu 12/10 | Bill settlements 13-week $95B, 26-week $82B, 6-week $90B (gross; maturing amounts not in the feed); H.4.1 as-of 12/09; 30-year reopening auction ($22B, settles 12/15); CPI | $267B gross | roughly a rollover; net UNKNOWN |
| **about Fri 12/11** | **NY Fed Desk schedule for 12/12 to 1/13: do reserve-management purchases restart?** Current period 11/16 to 12/11: about $14.0B reinvestment purchases and **no reserve-management purchases**; none since the 8/14 period (RMPs were $40B a month into April, $25B, then $10B to 8/13, then zero) [NY Fed Desk page, read 15:35 ET] | — | a restart adds reserves; the Fed is NOT adding reserves now, press reports to the contrary are wrong as of this schedule |
| Sat 12/12 | Possible federal funding lapse (my conditional rows). Inference: in a lapse Treasury keeps borrowing and collecting while spending slows, so the TGA tends to rise, which drains reserves | — | tightening, if it happens |
| **Tue 12/15** | **Corporate tax date + coupon settlement**: 3-year $58B, 10-year $39B, 30-year $22B ($119B of coupons) and bills 4-week $100B, 8-week $95B, 17-week $75B ($270B gross) [TreasuryDirect]. TGA one-day rise on past tax dates: **+$120.5B 12/15/2025, +$131.2B 3/16, +$163.8B 6/15, +$120.3B 9/15** [DTS]. TIC 16:00 ET (conditional on funding) | TGA likely $950B to $1,030B (from $871.7B on 12/04, inference) ⇒ ex-facility reserves about $2.85T to $2.92T, the 11/27 to 12/01 zone | **the one tight date that counts for 079: it is not a calendar-excluded day** |
| Wed 12/16 | 12/15 SOFR publishes 08:00 ET; 079 review_by | — | the test |
| Thu 12/17 | Bill settlements (13/26/6-week; sizes not yet announced) | UNKNOWN | — |
| **Fri 12/18** | **Bank of Japan decision** (SAM: hike with no operation first about 70%, hold about 15%; Totan 96% [12/08], SAM STATUS 12/08). A hike plus a weak yen is the carry-unwind risk SAM owns; I would see it, if at all, in custody Treasuries and FIMA repo (next H.4.1 after) | — | SAM's call; cited, not graded |
| about 12/21 to 12/24 | 2-year/5-year/7-year auctions (not yet announced; in 2025 they settled 12/31 and the TGA rose $46.4B that day) | UNKNOWN | drain on 12/31 |
| **Thu 12/31** | **Year-end**: bank balance-sheet snapshot (several capital-surcharge indicators are measured at year-end; foreign banks window-dress); Treasury's assumed end-December cash $850B (November refunding, via a search snippet and Newsquawk; primary not read). LIQ-11 resolves | TGA $850B would be **$182B below 11/30**, which adds reserves; the 2025 year-end still took $74.6B with TGA at $872.9B | **tightest date for facility size**; excluded from 079 by its letter |
| Mon 1/04, Tue 1/05 | Fade days (both 079-excluded). 1/02/2026 still drew $22.8B | — | persistence test |

**Which single date is tightest?** For the size of Fed borrowing, **12/31**: year-end balance-sheet limits are the one force that last year produced $74.6B with reserves roughly where they are now. For the test that would change my read, **12/15**: a tax-and-settlement drain with no month-end excuse, which my gate counts.

**What it would take.** *$50B facility line:* on 12/31, a repeat of 2025's year-end with dealers' balance sheets fuller than last year (dealer net Treasury position $520.0B [11/25] vs $476.7B [12/31/2025]); I put a single day at or above $50B at about 25% (one year-end precedent above it, one below). "Sustained" (two or more days) about 10%. On 12/15, $50B would need ex-facility reserves near $2.78T, i.e. a TGA around $1,100B, above this year's record $1,052.5B: about 5%. *Arming 079* (SOFR99 − IORB at or above +30 on two consecutive non-calendar days): the only eligible tight pair in the window is 12/15 and 12/16; the hottest 2026 day so far is +24 (2/17) and +20 (11/30), last year's 12/15 was +20. It needs a tail 6 to 10 bp worse than anything this year, two days running: about 5%.

## 3. Who is leveraged and financed overnight (public sources only)

| Who | Exposure, date | How it is financed or marked | Next print | What I cannot see |
|---|---|---|---|---|
| Leveraged funds, Treasury futures (basis trade proxy) | Net short 10-year −2,468,464 contracts [12/01] (about $247B face), from −1,868,126 [9/15]; 2-year −1,174,419 (about $235B face); 5-year −2,208,538 (about $221B); ultra 10 −351,939; bond −102,561 [CFTC TFF] | Short futures against long cash Treasuries financed overnight in repo (standard reading; positions are not labelled "basis") | as-of 12/08 Fri 12/11 (conditional on funding after 12/11) | the cash leg, the repo leg, haircuts |
| SOFR volume growth | $2,952B [9/15] → $3,204B [12/07]; $3,445B [11/30]. By segment [OFR, Preliminary]: **cleared bilateral (DVP) $2,780B [9/02] → $3,044B [12/07], peak $3,392B [11/30]**; tri-party excluding the Fed flat ($2,309B → $2,468B [12/04]); GCF $244B [12/07] | The growth is in cleared bilateral repo, the segment where dealers finance hedge-fund Treasury longs (sponsored and direct) — INFERRED, consistent with the futures shorts above | daily | names; sponsored repo totals (DTCC; not read this session) |
| Primary dealers | Net long Treasuries $520.0B [11/25] (+$67.2B w/w; $452.8B [11/18]); repo borrowing against Treasuries $3,169.3B; reverse repo lending against Treasuries $2,846.1B (+$100.4B w/w); net long agency MBS $113.2B; repo against MBS $893.8B [all 11/25, NY Fed PD] | Dealers absorb auction supply (10-year near 5%) and finance it overnight; their year-end balance sheet is the constraint | weekly Thu, about 8-day lag | intra-week, by dealer |
| Margin debt | FINRA debit balances $1,448.4B [Oct], −2.3% from September; record $1,502.1B [June] (secondary sources citing FINRA; FINRA page not read) | Broker loans against stocks; already shrinking in October | November figure about mid-December | concentration in chips |
| Chips and crypto | SOXX $131.20, Bitcoin $47,661, MSTR $64.88 (−67% from 5/11, −50% in a month), IBIT $26.98 (−51% from 1/14) [12/08 15:35 ET intraday]; Strategy's STRC $90.54 [12/07] vs ~$100 design | Margin loans, prime brokerage, Strategy's preferreds and converts, crypto lenders' books | Strategy 8-Ks as filed | convert prices (TRACE-gated), prime-broker margin, crypto-lender books, stablecoin flows |

Plainly: **visible** are the aggregates (futures positions, segment volumes, dealer totals, margin debt with a lag, a few traded prices); **not visible** are names, haircuts, who borrowed from the Fed, sponsored repo by client, and anything inside prime brokerage.

## 4. The route to what has not moved (forward look, inference throughout)

What has not moved: Treasuries as a market (10-year ~5%, the 12/08 reopening clean at 4.977%, BOND), agency mortgage bonds (MBB −1.2% in a month, −6.1% from its high), investment-grade and high-yield funds (LQD, HYG −1.3% in a month), the S&P outside chips, regional banks only partly (KRE −9.0% in a month, −15.7% from 8/14).

If overnight cash tightens on 12/15 or 12/31 while chip and crypto holders are losing money, the likely order:

1. **Repo itself** (same day): SOFR above the facility rate off a month-end, the facility drawn on a non-calendar day, SOFR's 1st-to-99th spread widening. First tell, because it is printed daily at 08:00 ET and the facility twice a day.
2. **Treasuries through the basis trade** (days): if dealers ration year-end balance sheet, repo costs for leveraged funds rise above what the futures pay; the trade is cut by selling cash Treasuries and buying back futures. Tell: Treasury yields rising on a day stocks fall (the March 2020 signature), DVP volume falling, the leveraged-fund shorts shrinking in the CFTC file (a week late).
3. **Mortgage bonds** (days to weeks): mortgage REITs already down 35% to 37% fund in repo; higher repo cost plus wider mortgage spreads forces sales. Tell: the mortgage share of facility borrowing, MBB falling faster than TLT, AGNC/NLY gapping lower.
4. **Broad equities** (weeks): margin calls from chip and crypto losses are met by selling what still has a gain; margin debt was already falling in October. Tell: S&P ex-chips falling on days chips are flat; the November FINRA print.
5. **Credit last**: high-yield funds sold for cash, BB through 220 with CCC flat (069 L1), HY through its 377 high. My 12/08 read (credit priced for the S&P fall, 60/40 concentration over lag) stands.

**The first tell, named:** a day off the calendar when SOFR prints above the facility rate and the facility is drawn $5B or more while Treasury yields rise on a down day for stocks. None of the three is present today: 12/04 to 12/08 facility $0.001B to $0.106B, SOFR 3.91 under the 4.00 rate.

## 5. Calendar squeeze or real shortage

| Observation | Calendar squeeze looks like | Real shortage looks like | Today (date, source) |
|---|---|---|---|
| Facility on an ordinary mid-month day | ~$0 | ≥ $5B with no settlement or tax excuse | $0.001B 12/04, $0.008B 12/07, $0.106B 12/08 [NY Fed] → calendar |
| Gap after the date passes | back to the quiet base in 1 to 4 days | stays ≥ +15 on ordinary days | +17 12/02, +12 12/03, +8 12/04, +9 12/07 → faded in 4 days |
| Fed funds rate | EFFR 1 to 2 bp under IORB, unmoved | EFFR at or above IORB (the September 2019 sign) | EFFR 3.89 vs IORB 3.90 [12/07]; 3.89 on 11/30 too → calendar (strongest single separator) |
| Reserves | weekly average comfortably above $2.8T | weekly average under $2.8T | $2,905.4B [week to 12/02]; daily ex-facility about $2.80T on 11/30 only (estimate ±$70B) → calendar, thin margin |
| The Fed's own response | no reserve-management purchases | RMPs restart (the Desk says reserves are less than ample) | none since 8/14; next schedule about 12/11 → the single most informative print this week |
| SOFR vs TGCR | small gap | SOFR far above tri-party (stress outside tri-party) | SOFR 3.91 vs TGCR 3.89 [12/07] → calendar |

## 6. Forward view and odds (few cases; say so)

- **Plain call:** a calendar squeeze, about **80%** through 1/15; a real reserve shortage beginning, about **20%**. Basis: every ordinary-day separator reads calendar; against it, the Fed is not buying, dealers hold more Treasuries than a year ago, and November's take-up broke a ten-month pattern. Horizon: to 1/15. What changes my mind: facility ≥ $5B on a non-calendar, non-tax day; EFFR ≥ IORB; a quiet-day gap ≥ +15; the 12/11 schedule restarting RMPs (that would confirm the Fed sees it, and also be the cure).
- **12/15–12/16 (registered fresh today as LIQ-12, 40%):** facility total ≥ $10B across 12/15 and 12/16. Base rate: 2 of 6 mid-month tax or settlement pairs since 12/2025 at ≥ $10B (12/2025 $20.8B; 4/2026 $10.5B; 1/16, 3/16, 6/15, 9/15 near zero), plus 2/17 $30.5B; the December one was the biggest. Raised above 33% because the ex-facility reserve estimate for 12/15 sits where 11/27 and 12/01 drew $23B and $34B; held below 50% because there is no month-end window-dressing on 12/15 and the hike resets both rates together. n is small (six pairs, one December).
- **12/31:** facility ≥ $25B **about 55%** fresh; ≥ $50B about 25%; above $74.6B (a new record) about 10%. Basis: two year-end cases (12/31/2025 $74.6B; 2024 year-end not checked this session), one 2026 month-end at $41.7B; the lower year-end TGA ($850B assumed vs $1,031.8B on 11/30) cuts against size.
- **Frozen rows, not re-marked:** LIQ-10 (079 does not arm through 12/28, registered 5%): fresh I would write **about 6%**. LIQ-11 (12/31 facility ≥ $25B, registered 30%): fresh I would write **about 55%**. LIQ-12 is a separate event (different date and line), allowed by `PROME/reports/2026-11-05_prediction-registration-brief.md` (own domain, dated primary print, registered before the result exists); it re-marks nothing.

## 7. Could not establish

- Who borrowed from the Fed on 11/27 to 12/01 (published with a ~2-year lag); whether the mortgage share was mortgage-REIT financing (INFERRED).
- Sponsored repo totals (DTCC; not attempted this session); haircuts; prime-broker margin; convert prices; crypto-lender books; stablecoin flows.
- Bills maturing on each December settlement date (the TreasuryDirect feed gives offering sizes, not maturing amounts), so net bill issuance and the exact TGA path are estimates; the fiscaldata auctions and upcoming-auctions datasets stop in October.
- Treasury's $850B end-December assumption read from search snippets, not the Treasury release.
- FINRA margin figures from secondary pages citing FINRA.
- 2024 year-end facility take-up (not pulled).
- Whether FOMC 12/09 changes the facility or purchase plans (HENRY's).
