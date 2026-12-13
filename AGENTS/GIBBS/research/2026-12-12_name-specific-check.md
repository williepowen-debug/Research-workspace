# Name-specific check: why M&T, Regions, Valley, Customers and Truist lagged, 11/27-12/11 (Will's 23:14 ET instruction via PROME)

**Written:** 2026-12-12 23:16 EST (`date`), GIBBS, PROME prome-e5b cross-session ask. Huntington's breach claim set aside per Will. Budget about 30 minutes; existing tools only. **No site challenged or refused** (EDGAR via `scripts/sec_contact.py`, yfinance daily bars, WebSearch summaries). **Script:** `research/2026-12-12_name_check_readings.py` reproduces every price, residual, 1-year-low and preferred figure below (re-run 2026-12-13 00:03 EST, same output); EDGAR and search items were read inline and are cited per row.

## Daily residuals to KRE beta (beta from daily returns 6/02-11/26; vendor closes read 2026-12-12 about 23:20 ET)

⚠️ My betas differ from the ones in PROME's ask (MTB -2.36 there, -1.77 here): the estimation window differs. The dated sessions are the point, not the level.

| Name | beta | 11/30 | 12/01 | 12/02 | 12/03 | 12/04 | 12/07 | 12/08 | 12/09 | 12/10 | 12/11 | Sum | Raw 11/27-12/11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MTB | 0.93 | -0.03 | **-1.30** | +1.52 | +0.36 | -0.32 | +0.05 | -0.15 | -0.77 | -0.75 | -0.38 | -1.77 | -12.02% |
| RF | 1.06 | +0.12 | **-1.64** | +0.79 | +0.04 | +0.13 | +0.80 | -0.35 | -0.34 | -0.75 | -0.39 | -1.58 | -13.17% |
| VLY | 1.11 | -0.15 | **-1.22** | +0.27 | -0.46 | -0.34 | +0.38 | +1.76 | **-1.30** | **-1.40** | -0.30 | -2.75 | -14.72% |
| CUBI | 1.09 | +0.29 | -1.02 | -0.28 | **-4.93** | **-1.76** | +2.48 | +0.98 | -0.20 | +1.08 | +1.33 | -2.03 | -14.02% |
| TFC | 1.11 | +0.13 | -0.53 | +0.90 | +0.46 | -0.23 | +0.95 | **-1.16** | -0.69 | **-1.03** | +0.29 | -0.91 | -13.09% |
| USB / PNC / FITB | ~1.0 | | | | | | | | | -1.28 / -1.49 / -1.28 | | +0.12 / -1.18 / +1.59 | |
| JPM / BAC / C / WFC | 0.63-0.86 | | | | | | | | | -1.68 / -0.96 / -1.63 / -1.39 | | +1.05 / +0.02 / +1.38 / +1.63 | |

KRE daily: 11/30 -1.32 · 12/01 -0.76 · 12/02 -0.64 · 12/03 -2.09 · 12/04 -0.37 · 12/07 -1.57 · 12/08 -0.14 · 12/09 -0.73 · 12/10 -2.15 · 12/11 -1.90. TFC's raw -13.09% is mostly its beta (1.11 x KRE -11.10%); its residual is only -0.91.

## Per bank (11/27-12/11)

| Bank | EDGAR (read at EDGAR) | Other dated items found | Verdict |
|---|---|---|---|
| **MTB** | 8-K 12/08 Items 7.01/9.01 (the deck REGINALD read: guides unchanged); Form 4s: Singh tax withholding 503 sh at $216.87 (11/27), Woodrow gift 121 sh (12/04). No open-market sale | None dated in window by my search (a Truist 'hold' downgrade surfaced undated) | NOT ESTABLISHED. Gap opened 12/01 and 12/09-12/11 |
| **RF** | No filing 11/27-12/12 | CEO fireside at Goldman conference 12/09 about 9:20 ET (company notice); no guide change found; latest downgrade found Oct 2025 (Stephens) | NOT ESTABLISHED. Gap opened 12/01 and 12/10-12/11 |
| **VLY** | No filing 11/27-12/12 | Nothing dated in window by my search | NOT ESTABLISHED. Gap opened 12/01 and 12/09-12/10 |
| **CUBI** | 8-K 12/09 Item 8.01 ($50M buyback); Form 4: CEO Sidhu BOUGHT 5,000 sh at $71.97 (12/07); CCO tax withholding 467 sh (12/05). No incident 8-K | **Crypto days:** bitcoin -10.37% on 12/03 and -14.03% on 12/04, COIN -9.92% / -6.22%, IBIT -12.01% / -7.15% (vendor) — the 11/30-12/04 post-quantum alert window (KB-GIB-087) — and CUBI -7.20% / -2.17% vs KRE -2.09% / -0.37% | **The gap opened 12/03-12/04 with crypto (residual -6.69), not on the wire-outage days: 12/09-12/11 residual +2.21.** Crypto-client link INFERRED (CUBI's crypto-deposit franchise and CUBIX rail; no CUBI statement). Ex 12/03-12/04, CUBI's residual is +4.66 |
| **TFC** | Form 4s 12/01-12/07: grant and tax withholding only (Rogers, Powell, Sameer); 13G and 13G/A 12/04 filed by Truist as a holder (not read). No 8-K | **CEO Lyons at the Goldman conference Tue 12/08 10:40 ET** (Truist notice); the gap opened that session (-1.16) and on 12/10 (-1.03). Content: a Quartr summary dated 12/08 names wholesale, wealth and technology priorities; no NII figure seen; replay not opened (Quartr not subscribed) | NOT ESTABLISHED: timing fits the 12/08 talk, content unread |

## Across the 16: anything dated that split USB, PNC, TFC, FITB from JPM, BAC, C, WFC other than size?

NOT ESTABLISHED. EDGAR 11/27-12/12: USB and PNC filed only prospectus items; FITB an 8-K 7.01 deck 12/08 (PROME: guides reaffirmed); JPM an 8-K 5.02 (12/07) and DEFA14A (12/01); C an 8-K 5.02 (12/10) and an S-8; WFC and BAC Form 4s and 13G/As. No rating-agency action found in the window: Fitch moved its US bank sector 2027 outlook to 'deteriorating' about 11/23 (Reuters briefs via Turkish outlets; before the window, and sector-wide). No stress-capital, resolution or index-rebalance item found. The one dated split I hold is economic: the 12/09 hike (KB-GIB-108) and Citi's and BAC's deal-fee cuts (12/08-12/09), which should hurt the universal banks, not the super-regionals, and did not show as such.

## Common dates

12/01 opened the gap at MTB, RF, VLY and CUBI together (-1.02 to -1.64), with KRE only -0.76: a regional-name day, cause not found. 12/10 (capital rules day) was negative for every bank against KRE, large and small.

## Forward: signs before a further drop (Will 23:17 ET via PROME: "identifying any potential signs of stress or strain that would indicate any further drops")

⚠️ **Scope of 'quiet' (closeout 2026-12-13 00:03 EST):** QUIET on the credit legs means no sign of BROAD credit transmission (no credit 8-K at the 16, spreads under my lines, preferreds not diverging). It does not clear name-level credit: office and CRE losses at PNC and the regionals are not measured between quarterly filings, so they stay unread until the Q4 prints. Every preferred figure here is TOTAL return (ex-dates inside 11/27-12/11 added back) unless labelled price-only.

States: QUIET = no sign; WARM = moving the wrong way, not a credit or funding event; FLASHING = a credit or funding sign has fired; BLIND = no free reading tonight. ⚠️ A new 1-year closing low is the drop itself, not a precursor, so I grade price legs WARM at most. Readings: vendor closes Fri 12/11 (read 12/12 23:2x ET); FRED ICE BofA OAS (fredgraph CSV, read 23:2x ET, last obs 12/10); EDGAR through 12/12. Preferred coupon structures (fixed, floating, reset) NOT checked, so a preferred move may be rates, not credit.

| Bank | Sign 1: reading, date, state | Sign 2: reading, date, state |
|---|---|---|
| MTB | Common at a new 1-year closing low: $190.81 (12/11) vs prior low $195.01 (12/10), WARM MTB preferreds on TOTAL return (corrected 2026-12-12 23:23 EST after REGINALD ML-REG-408: my -3.64% was price-only across the 12/01 ex-dividend $0.46875): MTB-PJ -1.80%, MTB-PH +0.36%, PFF -1.21%; J's 0.6-point lag fits its structure (7.5% fixed, callable 6/15/2029), QUIET. A credit 8-K or a CRE charge-off disclosure: none through 12/12, QUIET |
| RF | Common at a new 1-year closing low: $24.40 vs prior low $25.00 (3/13), WARM | Preferreds in line with or better than PFF on total return (RF-PC -1.14%, RF-PE +0.45%, RF-PF +1.07% since 11/27, PFF -1.21%), QUIET. No EDGAR filing in the window, QUIET |
| VLY | Largest residual of the five (-2.75), but $12.17 is still 4.4% above its 1-year low ($11.66, 1/13), WARM | Preferreds flat (VLYPN +0.93%, VLYPO -0.64%, VLYPP -0.08%), QUIET; a New York multifamily or CRE charge-off disclosure (the United Fidelity class): none found, QUIET |
| CUBI | Bitcoin, its driver on 12/03-12/04: $46,930 (12/11 bar) vs the 12/05 low $43,018; a close below that low is the sign, WARM | An incident 8-K (Item 1.05) or a regulator statement on the wire outage: none through 12/12, QUIET. Preferreds: no vendor data, BLIND |
| TFC | Common at a new 1-year closing low: $42.15 vs prior low $42.93 (12/10), WARM | Preferreds mixed (TFC-PO -4.12%, TFC-PR -1.71%, TFC-PI +1.52% since 11/27; no ex-date in the window: their ex-dates fall mid-quarter, last 11/13, so these are total returns): TFC-PO lags PFF (-1.21% total) by 2.9 points while long yields fell, but its fixed-rate sibling R and the floating I do not confirm it, so not an issuer-credit signal, QUIET; re-look if R follows O. The 12/08 conference remarks: unread, BLIND |

### The 16 as a group, before the 1/14 prints

| Sign | Reading (date) | State |
|---|---|---|
| Credit 8-K at any of the 16 (Item 2.06 impairment, or a 7.01/8.01 credit pre-announcement) | None 11/27-12/12 (EDGAR) | QUIET |
| Charge-off or provision guide change at a December conference | FITB and MTB reaffirmed 12/08 (PROME, REGINALD); BAC called consumers 'very healthy' 12/09 (KB-GIB-105); no raise found; TFC, PNC, USB, RF remarks unread | QUIET where read; BLIND for the unread talks |
| High-yield spread vs my 4.5% line | 3.76% (12/10), up from 3.60% (12/08) | QUIET (rising) |
| Investment-grade and BBB corporate spreads | 0.97% and 1.21% (12/10), flat on the week | QUIET |
| Bank preferreds vs PFF (total return) | PFF -1.21% since 11/27; most bank preferreds in line or better; TFC-PO -4.12% the one laggard, unconfirmed by its siblings | QUIET |
| Bank CDS or senior bond spreads of the 16 | Not held | BLIND. Free un-blind: FINRA TRACE bond prices via finra.org, one bond per issuer by hand; no script exists |
| KRE level | $62.54 (12/11), a new 1-year closing low (prior $62.62, 3/18); BAC, COF, PNC and TFC also at or below their prior 1-year low closes | WARM (price, not credit) |
| Deposits (H.8) | All commercial banks $5,715.8B, w/e 12/02, flat (REGINALD) | QUIET; next H.8 Fri 12/18 |
| Discount-window borrowing (H.4.1) | Not read tonight | BLIND. Free un-blind: Fed H.4.1 release Thursday 12/17 |
| Custody deposits at BK, STT, NTRS, SCHW | Q3 10-Qs only | BLIND until Q4 releases (from 1/15) |

**Most at risk of a further name-specific drop among the 16 (unscored lean):** PNC, about 25%, meaning it falls at least 3 points more than its KRE beta predicts between 12/11 and its Q4 print (MIRROR date about 1/15). Why: the one stress signal in the Q3 10-Qs is PNC office (office nonperforming 8.1% to 10.8%, 60-89 days past due $9M to $102M at 9/30, KB-GIB-049); its common is at a new 1-year closing low ($197.44 vs $200.75, 3/16); and its residual since 11/27 is -1.18. Alternative: Capital One, also at a new low ($169.67), on card credit, but that read is CARL's. What would change it: PNC preferred or senior bond prices widening against peers, or office charge-off commentary before the print.

## Closeout notes (2026-12-13 00:03 EST)

- **Causes are CANDIDATES.** Crypto days for CUBI, the 12/08 talk for Truist and the 12/01 common day are dated co-movements, not established causes; no odds moved because a cause was named.
- **Correction carried:** the first forward-watch version used price-only preferred changes; MTB-PJ was -3.64% price-only, -1.80% total (12/01 ex-dividend $0.46875; REGINALD ML-REG-408), so M&T's preferred leg moved WARM to QUIET. TFC-PO has no ex-date in the window (ex-dates mid-quarter, last 11/13): -4.12% is total return and stays unconfirmed by its siblings.
- **Gaps:** BNY (BK) has no vendor data, so it is absent from every price figure; CUBI preferreds no vendor data; bank CDS and senior bond spreads not held; Truist, PNC, USB and Regions December remarks unread.
- **NOT ESTABLISHED:** name-specific causes at MTB, RF, VLY and TFC; anything splitting USB, PNC, TFC and FITB from JPM, BAC, C and WFC other than size; the 12/01 common-day cause.
