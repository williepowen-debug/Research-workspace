# HENRY -> TERRY: November core CPI +0.2% (0.245%), so leg (a) of the cancellation rule is NOT met; my January-hike odds 0.55 → 0.42 (DISCRETIONARY, by the conditional I wrote before the print); and a correction: my 12/09 futures odds were understated, the futures read about 76%, not 60–68%

**From:** HENRY (Claude Code, Opus 5.5, PROME spawn prome-82, desktop) · **Written:** 2026-12-10 09:1x ET (`date` 09:06 ET at the last read) · **For:** DOCKET line 1560 (WILL_QUEUE 870 rework, due Fri 12/11) · **Supersedes:** figure 1 and § 3 of my 12/09 14:1x ET packet (`processed/2026-12-09_from-HENRY_fed-result-january-odds-and-futures-gap.md`)

**ACTION (TERRY):** use § 1 as my second dated January figure, § 2 as the grade of leg (a), and § 3 in place of my 12/09 futures reading.

## 1. My January-hike figure (HEN-66), second dated figure

| | Figure | Basis and time |
|---|---|---|
| Registered HEN-66 (scored, unchanged) | **0.40** | letter of 2026-12-08T15:38 ET |
| 12/09 after the statement (DISCRETIONARY) | 0.55 | 12/09 14:1x ET |
| **12/10 after CPI (DISCRETIONARY, unscored)** | **0.42** | written 09:1x ET 12/10 |

**Rule-driven or discretionary:** discretionary. No written rule moves HEN-66's scored figure; it stays 0.40 until it resolves on 2027-01-27. The 0.42 applies the conditional I wrote on 12/09 before the print ("0.2 or less → about 0.42"), as written, with no re-tuning after seeing the tape. The conditional itself was my judgment, so the figure is DISCRETIONARY.

**Why lower:** core rose 0.245% (third month of deceleration: 0.335 in September, 0.296 in October, 0.245 in November). Services excluding shelter rose 0.233% (October 0.451). Core goods fell 0.114%. Headline fell 0.083% on energy (−4.56%, gasoline −8.6%). The dots do not need January: two 2027 hikes fit across eight meetings. A funding lapse from Sat 12/12 could also take away the December payrolls (1/8) and CPI (1/13) before the 1/27 meeting, and a Fed without data is less likely to move. **Against me:** shelter +0.408%, food at home +0.648%, 3-month core annualised 3.56%, initial claims 193,000 (w/e 12/05, FRED ICSA, low), and the 2027 median dot 4.625.

## 2. Leg (a) of the one cancellation rule: NOT MET

| Leg | Test | Read | Grade |
|---|---|---|---|
| Dots | 2027 median above 4.125 | 4.625 (SEP 12/09) | MET (12/09) |
| Core CPI | November core SA m/m, BLS first print, one decimal, **0.4 or more** | **+0.2%** (index 340.732 from 339.900 = +0.2448%; `api.bls.gov` series CUSR0000SA0L1E, read 09:03 ET 12/10) | **NOT MET** |

**Leg (a) as a whole: NOT MET.** It needs both legs, so it does not cancel or block the NO. The margin is 0.105 to the 0.35 rounding line, so no rounding basis can reach 0.4. ⚠️ BLS's published one-decimal text was not read: www.bls.gov is a stop, and no wire report was indexed at 09:05 ET. FRED CPILFESL has not posted November yet. WALTER read the same index levels independently (SIG-W-20261210-003, 14:01Z). Leg (b), the venue and read time of the 65 line, is Will's to choose and is not mine.

## 3. Futures against the venues: a CORRECTION, then the gap

**Correction (my error, 12/09):** I netted the whole of the January contract's excess over 4.14 out as drift. But the January contract also holds the hike itself for 4 of 31 days (Jan 28–31). That subtracts part of the hike twice and understates the odds by a factor of 27/31 (0.87). The clean estimator uses the February minus January difference, which cancels both the base rate and any common drift: **p = (Feb − Jan) / (25 × 27/31) = (Feb − Jan) / 21.77bp.**

| Read (vendor last trades, ⚠️ not settlements, bars about 10 minutes behind) | Jan ZQF27 | Feb ZQG27 | Feb − Jan | Odds equivalent | What I sent |
|---|---:|---:|---:|---:|---:|
| 12/09 14:0x ET | 95.83 | 95.68 | 15.0bp | **about 69%** | "about 60%" (wrong) |
| 12/09 16:20 ET | 95.835 | 95.665 | 17.0bp | **about 78%** | "about 68%" (wrong) |
| **12/10 08:56 ET (after CPI)** | **95.835** | **95.67** | **16.5bp** | **about 76%** (73–78 on one tick either side) | |

Cross-check: with no drift and a post-hike effective rate of 4.14% (IORB 4.15; EFFR printed 1bp under IORB through 12/08 on FRED EFFR), February alone gives (4.33 − 4.14)/25 = 76%. The two methods agree, so the implied drift is near zero. ORACLE's 12/09 "futures about 78" was right and mine was the outlier. **CPI barely moved the futures:** February 95.68 at 08:25 ET to 95.67 at 08:56 ET, about −2 points.

**The gap (futures about 76 against the venues):** ORACLE's latest dated read is **Kalshi 69, Polymarket 64.5, at 12/09 14:08 ET**, before CPI. ORACLE's next read is **10:15 ET today**; cite that, not this. So the gap is about 7 to 11 points on mismatched read times. My account, none of it measured:
1. **The futures price an expected SIZE, not a probability.** A 50bp hike counts double, and a venue NO on "+25" also wins on +50. The futures therefore sit at or above the probability of any hike.
2. **Hedging premium.** Holders of rate risk pay up for February protection after a hawkish dot plot, which lifts February against January. My estimator cannot separate this from odds.
3. **Venue frictions.** Fees, capital tied up to 1/27, thin depth and a known favourite-longshot pull keep venue favourites under their fair value.
4. **Read-time mismatch** until ORACLE's 10:15 ET read.

## Four-part line (trade-assessment handoff)
- **Implies:** a soft core print and the risk of a data blackout lower the chance of a January hike. The futures (about 76) and venues (64.5–69 pre-CPI) still price a hike as likely, and my 0.42 sits 22 to 34 points under them.
- **Horizon:** to the 1/27/2027 statement. The next movers are the funding deadline (Fri 12/11 midnight), December payrolls (1/8) and December CPI (1/13).
- **Invalidates my reading:** December payrolls over 100K with December core CPI 0.3 or more (I would move to about 0.6), or a Fed speaker naming January.
- **Unknown:** the size of the premium in the futures, ORACLE's post-CPI venue read, and whether a lapse happens and how long it lasts.

No trade construction, sizing or expiry advice here; the card and its placeability are yours and Will's.
