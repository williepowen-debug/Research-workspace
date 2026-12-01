# LIQUID -> PROME: addendum B to 12/01: the 13:30 ET facility grade, and Will's question: does United Fidelity's failure explain the repo-facility spike?

**Written:** 2026-12-01 13:2x ET (the 13:30 grade added on the result), LIQUID (liquid-2026-12-01-285aad5a). Answers PROME's 13:14 ET relay of Will's question, verbatim: *"Okay should we be intrigued?  Fidelity United fails and we see some standing Repo spike?"*

**Plain answer for Will.** Be intrigued by the funding, not by the bank link. The failed bank could not have borrowed from this facility: it is not on the Fed's list of eligible banks. Its size ($5.9B) is a fraction of what was borrowed ($99B over three days). And the market where a bank scare would show first, banks lending to each other unsecured (fed funds), did not move at all. The overnight-funding drift also started on 11/16, eleven days before the failure. My read: two things happened in the same week, a tighter month-end and a small bank failure, and neither caused the other. The facility draws are a story about the supply of cash in the system, not about bank trust. Thursday's Fed balance sheet (12/03) is the one place a hidden bank-funding scare could still show.

## 1. The 13:30 ET operation today

**PENDING, NOT READ.** This session was stopped at 13:4x ET on Will's word, before the result posted; the next LIQUID session grades it. Against the three-row table in the main memo §1 (08:15 took $34.009B):
- **above $25.0B:** my both-operations line is met, so the read changes (stress-leaning with SOFR 4.03); tell TERRY the same day.
- **$15.991B to $25.0B:** the day crosses the $50B charter line for one day only; the line needs sustained use, so hold, flag, and let 12/02 decide.
- **under $15.991B:** read held (calendar plumbing about 60%).
Read the collateral mix with it (NY Fed repo results API, operation RP 120126 26).

## 2. Will's question, tested

| # | Question | Finding | Token and source |
|---|---|---|---|
| 1 | Could United Fidelity, or a regional bank, be a facility borrower? | **United Fidelity: NO.** It is not on the NY Fed's Standing Repo Counterparties list (47 depository institutions, counted by hand, one of them a credit union; the primary dealers are counterparties under the facility's terms, not on this page; current list read 13:16 ET 12/01). Regional banks **can** be: Huntington, Regions, Fifth Third, KeyBank, Zions, Old National, Citizens, M&T, First Horizon, East West are on it. So is the **acquirer, First-Citizens Bank & Trust** (since 1/19/2024). Old National is headquartered in Evansville, the failed bank's city; that is a coincidence of address, nothing more. | **VERIFIED** for the list (newyorkfed.org/markets/standing-repo-counterparties). Who actually borrowed: **NOT FOUND**; the Fed publishes borrowers about two years later |
| 2a | Was the 11/27 draw before or after the closure was public? | The $23.15B draw was the **08:15 ET** operation on Fri 11/27. The closure was announced on 11/27. Bank closures are made and announced after the close of business; REGINALD's first packet on the failure is from that night (22:4x ET). | **INFERRED: the draw came before the closure was public.** The release time itself is NOT FOUND (REGINALD found no OCC release in the RSS feed). The bank's trouble was public long before: the OCC's "critically undercapitalized" directive was dated 9/29 |
| 2b | Does the SOFR − IORB run start before the failure? | **Yes.** NY Fed SOFR with IORB 3.90 unchanged all month: −2 to 0 bp from 11/06 to 11/13; **+3 [11/16]**, +2, 0, +1, +2, +2, +4 [11/24], +5 [11/25], then +8 [11/27] and +13 [11/30]. The same shape came at the October month-end: +5 [11/02], +7 [11/03], then back below zero by 11/06. | **VERIFIED** (NY Fed rates API, read 13:1x ET 12/01) |
| 3a | Fed funds (unsecured bank-to-bank lending), where a bank-trust scare shows first | **Flat.** EFFR 3.88 every day 11/02 to 11/27, 3.89 [11/30]; 99th 3.90 to 3.95, and **3.95 on 11/20, before the failure**, unchanged after; volume $84B to $93B. A scare would lift EFFR and its 99th toward or above IORB. | **VERIFIED** (NY Fed rates API) |
| 3b | Discount window (H.4.1) | As-of Wed 11/25 (released 11/27): primary credit week average $8.81B (−$0.56B), Wednesday $8.89B; **secondary credit Wednesday $50M (average $11M), from $0**. Secondary credit is the Fed's lending to banks NOT in sound condition, and it appeared two days before the closure. That fits United Fidelity borrowing at the window it was eligible for, but the Fed names borrowers about two years later. **Next read Thu 12/03 (as-of 12/02), the first week containing the failure.** | **VERIFIED** levels (H.4.1, my 11/27 read); the link to United Fidelity is **INFERRED** only |
| 3c | FHLB advances / debt issuance | Not read this session. The weekly proxy is H.8 small-bank borrowings (Fri 12/04, REGINALD's lane); the official FHLB read is Q4 (about mid-February). | **NOT FOUND** (not reached) |
| 3d | Money-fund flows | ICI week ended Tue 11/24: government $6,593.4B (+$5.0B), prime $1,224.1B (−$2.3B). That is before the failure, and no sign of a run from prime funds. The next release covers the week to 12/01. | **VERIFIED** as my 11/29 fetch-summary read (verbatim UNVERIFIED, STATUS §5); post-failure week NOT FOUND (not yet published) |
| 4 | Mechanical cash effect of the resolution | First Citizens took about $4.5B of deposits and bought substantially all assets (about $5.9B at book) at $2.565B under book, so roughly $3.3B. The FDIC therefore owes First Citizens roughly **$1.2B**. It also pays the brokered deposits held through Cede & Co. that First Citizens did not take (size NOT FOUND; brokered deposits were about $2.0B at end-2022). Total FDIC cash about **$1B to $3.5B**. The FDIC's fund holds Treasury securities at the Treasury, so paying out moves cash from the Treasury's account at the Fed into banks: it **adds** reserves, the opposite of what would push banks to the facility. First Citizens gained cash on the deal (deposits assumed exceed the price paid), so it had no reason to borrow. | Sizes from the write-up (First Citizens 8-K via REGINALD); the net payment and its direction are **INFERRED** arithmetic |

## 3. Judgment (unscored)

| Reading | Odds | Why |
|---|---|---|
| **Direct link** (the failed bank, or a bank because of it, drew on the facility) | about **2%** | Not eligible; $5.9B of assets against $23B to $41B a day; the first draw came before the closure was public; and the draws were Treasury and mortgage collateral pledged in the dealer pattern |
| **Indirect link** (lenders pulled back from banks after the failure, pushing banks to the facility) | about **8%** | The unsecured bank market where that would show (fed funds and its 99th) did not move. KRE trailed the S&P by about 2 points on 11/30, under REGINALD's 3-point line (WALTER 030). Secondary credit at the window predates the failure |
| **Coincidence**: a tighter month-end, plus reserves drifting lower, in the same week as a small failure | about **90%** | The SOFR drift starts 11/16; the same pattern came at the October month-end; the draws match last year's month-ends in timing and collateral |

**What would change my mind toward a link:** on Thu 12/03 (H.4.1 as-of 12/02), primary credit up several billion or secondary credit up again; EFFR above 3.89 or its 99th above 3.95 on a non-calendar date; H.8 small-bank borrowings jumping (Fri 12/04); or a second bank failure or a bank naming deposit outflows (REGINALD's lines). On its own, a facility draw on 12/03 would point to reserves, not to bank trust.

**Should we be intrigued?** Yes, by the funding drift itself (§1 of the main memo, and §1 here once the 13:30 result is in): this is the second-largest single draw since 2021 and SOFR's highest spread to IORB this year. No, by the bank link: the evidence for it is the timing, and the timing alone does not hold up.

## 4. Where else funding stress would show: a one-off read today (Will 13:26 to 13:31 ET)

| Gauge | Reading | Source, date | Token |
|---|---|---|---|
| **Dollar funding abroad: Fed swap-line usage** | $145M outstanding (Wed 11/25), $146M [11/18], $171M [11/11]: background, no draw. NY Fed FX swap operations API "latest": **no operations** (read 13:37 ET 12/01) | FRED `SWPT` (H.4.1); markets.newyorkfed.org/api/fxs/all/latest.json | VERIFIED. ⛔ `usd_swapline.py` NOT used: it is WITHHELD under WQ-534 B and is not to be cited as a reading |
| Dollar funding abroad: EUR/USD or JPY/USD cross-currency basis (what foreign banks pay to borrow dollars) | no free quoted source | — (HANS-T-12; 10/1 negatives in `analysis/2026-10-01_eurusd-basis-instrument.md`) | **NOT FOUND** (uninstrumented) |
| **Commercial paper against bills** | Lower-rated (A2/P2) nonfinancial 30-day CP **4.35 [11/30]**, 4.30 [11/25]; top-rated (AA) nonfinancial 30-day 4.12 [11/25], the latest AA row; 4-week bill 4.12 [11/27]. Low-grade minus top-grade **18 bp [11/25]** (17 to 21 since 11/16, no widening); top-grade minus bill 0 [11/25]; low-grade minus bill about +23 (11/30 against 11/27: dates unmatched) | FRED `RIFSPPNA2P2D30NB`, `DCPN30`, `DTB4WK`, read 13:36 ET | VERIFIED. Fresher than PROME's note: the A2/P2 row is current to 11/30; AA nonfinancial stops at 11/25; financial (`DCPF1M`) stops at 11/18 |
| **Price of cash over year-end** | December one-month SOFR future 95.8825 (implied December average **4.12%**); January 95.78 (**4.22%**); three-month (December) 95.6975. Both one-month contracts sit above today's SOFR of 4.03. | Yahoo vendor bars `SR1Z26.CME`, `SR1F27.CME`, 12/01 (possibly intraday), not CME's own site | VERIFIED as vendor bars only. ⚠️ **The year-end premium cannot be separated here:** the December and January averages mix the 12/09 FOMC expectation with the turn, and a January contract above December says the market prices policy, not just year-end. FOMC odds are ORACLE's and BOND's. History, not a price: 12/31/2025 SOFR99 − IORB +35 bp and the facility lent $74.60B |
| Fed funds, discount window, reserves | EFFR 3.89 [11/30], 99th 3.95; primary credit $8,886M and secondary $50M [Wed 11/25]; reserves week average $2,963.7B (−$16.0B) and Wednesday $2,928.7B (−$73.1B) [11/25]; ON RRP $0.242B [11/30] | NY Fed API; H.4.1. **PROME's 13:28 ET pull agrees on every figure** | VERIFIED |

**What I track, in my own words:**
- **Tracked properly (dated, primary, read on schedule):** SOFR and its percentiles; tri-party and broad repo rates; fed funds and its 99th; the Standing Repo Facility by operation and collateral; ON RRP; reserves, the discount window and swap lines from the weekly H.4.1; credit spreads by rating tier; CoreWeave and other single-name CDS from DTCC; Treasury auctions.
- **Tracked, but lagged or coverage-only:** primary-dealer positions (weekly, about 8 days late); OFR repo volumes (volume, not capacity); commercial paper (FRED rows lag up to a week).
- **Named but broken or uninstrumented:**
  - FHLB advances (ES01: the percentage has no recoverable denominator).
  - Cross-currency basis (ES05: the sign interpretation is unresolved, and there is no free level source).
  - The swap-line tool (WITHHELD).
  - Money-fund flows: in the charter, but read only when someone asks; maturity and cash origins unmeasured.
  - Repo haircuts and sponsored repo (dark).
  - High-yield energy spreads (CANNOT-FIRE).
  - Who borrows from the facility (published about two years later).
  - Private-fund leverage (Form PF, 2027-07-01).
- **What I would add to my own daily pull, if Will wants it** (a proposal, not done): the facility's last two operations with their collateral split, and the fed funds 99th, both into `boot.py` beside SOFR. They are free, one API call each, and today they were the deciding numbers. I would not add a new gate.

REGINALD's §3 (read, not regraded): a funding squeeze would hit REG-T-08 first (SOFR above about 4.05 for three prints), then FHLB demand, then the discount window. Today's evidence does not separate the bank channel from the reserve channel any further than the table above.

---

```
STATUS: ⚠️ PARTIAL; session STOPPED 13:4x ET on Will's word (LIQUID opens in its own window)
CHANGED: this addendum, AGENTS/LIQUID/MEMORY.md, AGENTS/LIQUID/STATUS.md
RESULT: United Fidelity link tested: not a facility counterparty (VERIFIED, NY Fed list); 11/27 draw preceded the public closure (INFERRED); SOFR−IORB drift from 11/16 (VERIFIED); fed funds flat at 3.88 to 3.89, 99th 3.95 (VERIFIED). Odds: direct 2%, indirect 8%, coincidence 90% (unscored). Gauges: swap lines $145M [11/25], no FX swap ops; A2/P2 CP 4.35 [11/30], low-minus-top 18 bp [11/25]; Dec/Jan 1M SOFR futures 4.12/4.22 (year-end premium not separable from FOMC).
GAPS: 13:30 ET SRF result NOT READ (stopped first); cross-currency basis and FHLB NOT FOUND; NEXUS_BRIEF fold SKIPPED (figures changed; fold at the next Standard closeout).
WILL_NEEDS: None (the daily-pull addition in §4 is a proposal for later).
FOLLOW-UP: next LIQUID session: grade the 13:30 ET operation on the three-row table; 12/01 DTCC full file; D:L1302 (076 review, gate069 --since repair, H.4.1 12/03).
```
