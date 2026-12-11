# BOND due-row wake, Fri 2026-12-11 (DOCKET line 1598) — evidence record

Session: launched by PROME session prome-5b about 11:11 ET (desktop), Claude Code `claude-opus-5-5`. Reads began 11:12 ET (`date`). Markets OPEN: every 12/11 figure below is an intraday vendor quote, not a close.

## Files in this folder

| File | What |
|---|---|
| `boot_recompute_1112.txt` | boot step 6 run, 11:12 ET (rc=1: 19 FR2004-vintage drift lines, two stale 5Y5Y distances; repaired this session) |
| `fr2004_read.txt` | `monitors/fr2004_fetch.py`, NY Fed API, read 11:15 ET |
| `fred_reads.txt` | FRED WMTSECL1, WSEFINTL1, ICE HY/CCC/IG, VIXCLS, T10YIE, read 11:15 ET via `FORGE/tools/market-data/fetch.py` |
| `derived.txt` | 2026 HY/CCC/IG max scan, trailing run above 350, custody weekly-change base rate since 2023 (method stated in the file) |
| `daily_treasury_yield_curve_202612.csv`, `daily_treasury_real_yield_curve_202612.csv` | Treasury par and real curves, current-month endpoints, HTTP 200, read 11:13 ET |

## 1. H.4.1 as-of 12/09: foreign official custody (KB-BND-676)

| Series | 12/09 | 12/02 | w/w |
|---|---:|---:|---:|
| WMTSECL1 marketable Treasuries, foreign official custody ($M) | 2,522,420 | 2,528,067 | −5,647 |
| WSEFINTL1 total custody holdings ($M) | 2,790,663 | 2,796,129 | −5,466 |

Against the 2,528.067 billion dollar baseline: −5.647 billion dollars. Two weeks from 11/25 (2,543.541): −21.121 billion. Base rate (FRED as currently published, weekly changes since 2023-01, n=199): 82 weeks (41%) fell at least 5.647 billion; 48 of 198 two-week changes (24%) fell at least 21.121 billion. Ordinary. No country is named by this series; MOF's month-end total (about 12/30) is the confirmation for Japan, and SAM owns whether Tokyo acted.

## 2. FR2004 as-of 12/02 (KB-BND-675)

| Bucket ($B, fr2004_fetch 1dp) | 11/25 | 12/02 | w/w |
|---|---:|---:|---:|
| 7–11Y | 33.5 | 32.9 | −0.6 |
| 11–21Y | 73.4 | 70.7 | −2.8 |
| >21Y | 46.9 | 45.4 | −1.5 |
| Long end (three buckets, the tool's LONG-END column) | 153.8 | 148.9 | −4.9 |
| 11–21Y + >21Y (two buckets) | 120.3 | 116.1 | −4.2 (WALTER at 3dp: −4.300) |
| 3–6Y (WALTER's 3dp read) | 49.050 | 50.564 | +1.514 |

**Grade by BOND's own rule.** VX-BND-04 Threshold_Yellow, quoted: *"INSTRUMENTED [2026-08-20]: FR2004 long-end TOTAL (11-21Y + >21Y), NY Fed API series-break SBN2024, keyid PDPOSGSC-G7L11, via monitors/fr2004_fetch.py — two consecutive weekly BUILDS on long-end TOTAL."* As-of 11/25 was one build (+13.8). As-of 12/02 is a FALL on both readings of "long-end TOTAL" (three buckets −4.9; two buckets −4.2). **Upgrade leg NOT MET; score HELD 2.** The red leg (fresh long-end record AND a composition failure) is not met either: 148.9 is below the 175.739 series max [2/25] and December's three auctions were clean.

⚠️ The instrument cell is internally inconsistent: it says "11-21Y + >21Y" but names keyid PDPOSGSC-G7L11 (the 7–11Y bucket), and every grade since 8/20 has used the tool's three-bucket LONG-END column (KB-BND-642's $153.8B). WALTER flagged the same split (SIG-W-20261210-016 row 1). It does not matter today (both fall). Clarifying it is a wording change on a gate instrument; whether that is PROME's class C1 or Will's is PROME's call, so it goes to PROME as FOLLOW-UP, not edited here.

DEALER_CAPACITY's discriminator: falling inventory WITH firm indirect demand at auction (3Y, 10Y-R, 30Y-R all clean, indirect 70 to 73%) reads as BENIGN distribution, not forced de-risking.

BND-36 (at least 156.8 billion on as-of 12/9) now needs a one-week build of +7.9 billion; resolves on the as-of 12/9 release, about Thu 12/17.

## 3. Credit and the high-yield weekly count (KB-BND-677)

ICE via FRED (read 11:15 ET 12/11; 12/09 and 12/10 first read today): HY 360 [12/08] → 365 [12/09] → **376 [12/10]**; CCC 1359 → 1369 → 1381; IG 95 → 95 → 97. VIX (FRED) 20.73 [12/09] → **26.23 [12/10]**. HY 376 is 1bp under the 2026 high of 377 [11/25] (the 11/26 cell at 377 is the Thanksgiving carry); five consecutive ICE closes above 350 (12/04, 12/07, 12/08, 12/09, 12/10).

- VX-BND-02 stays **4** (WQ-761 A: HY above 350 at an ICE market-session close). **5 not met**: it needs a shown freeze, (i) a pulled-deal cluster (census GAP, no hit is never a zero) or (ii) weekly HY issuance under $3B for two consecutive weeks; the last read week (to 12/4) was $6.4B.
- VX-BND-07 stays **2**: HY 376 is ABOVE the 335–360 band, and VIX 26.23 is above 20. On 12/10 credit and equity moved together (S&P 500 −2.91% vendor close, HY +11bp); credit did not lead.
- **HY weekly count for the week to 12/11: PENDING.** CAM's weekly post (cambonds.com feed, read 11:14 ET, HTTP 200 after a 301 to www, no challenge) is not yet posted; last week's posted Fri 12/4 18:33 UTC. One web search (standard) returned no 12/11-week figure. Not a zero.

## 4. Curve, 12/09 → 12/10 official → 12/11 intraday (KB-BND-678)

| Treasury par (%) | 2Y | 5Y | 10Y | 20Y | 30Y | 2s10s | 5s30s | real 10Y |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 12/09 | 4.78 | 4.78 | 4.92 | 5.35 | 5.31 | 14 | 53 | 2.81 |
| 12/10 | 4.78 | 4.78 | 4.93 | 5.35 | 5.30 | 15 | 52 | 2.80 |

Vendor intraday 12/11 (Yahoo/Cboe indices, captured about 11:13 ET, NOT par and NOT a close): ^FVX 4.72, ^TNX 4.87–4.88, ^TYX 5.26; TLT 82.11 (12/10 close 81.55, 12/09 81.07); ^MOVE 89.57 (12/10 86.09; Yahoo only, UNCORROBORATED, investing.com STOPPED); VIX 23.9; S&P 500 7,089.7 (12/10 close 7,046.57, −2.91% from 7,258.07). 10Y breakeven 2.13 [12/10]. Fed funds strip (vendor bars, today's evolving bar 11:12 ET, not settlement): peak 4.655 Aug-2027, down 4 to 7bp on the day across mid-2027 to early 2028 and from 4.730 Sep-2027 on 12/09; January 2027 meeting about 76% of a 25bp hike (EFFR 4.14 [12/10]). Kalshi January hike 66% (ORACLE 10:15 ET routine row; odds are ORACLE's).

**Read:** on 12/10, the 3% equity fall did not move the official curve (10Y +1bp, 30Y −1bp). Today, with stocks partly recovering, the vendor bars show the curve rallying about 5 to 6bp at 5Y and 10Y and 4bp at 30Y, with the futures strip taking 4 to 7bp of 2027 hikes out. That is a modest bull move led by the policy path, not a term-premium move (ACM 10Y TP 0.5948 [12/09], −2.0bp; nothing here identifies term premium).

## 5. Funding deadline (DOCKET line 1507; HAWK owns the outcome) (KB-BND-680)

At 11:15 ET 12/11: no law, no lapse; outcome owed after midnight. Latest priced read on the record: Kalshi 12, Polymarket 13.5 (ORACLE, 12/10 10:05 ET; ORACLE's 12/11 routine logged no shutdown row); HAWK about 20% (12/10 10:25 ET). One news search (standard) found nothing dated 12/10 to 12/11 beyond the 12/07 Bloomberg Government headline; not a read of the outcome. BOND's own exposure is KB-BND-659: if a lapse starts 12/12, Treasury's daily curve after 12/11, the 12/17 announcement, the 20Y-R 12/22, the 5Y TIPS-R and 2Y FRN-R 12/23 and the 12/22 buyback are CONDITIONAL; H.4.1, FR2004, H.15 and ICE via FRED, PMMS, ECB and BOJ are not. Today's 12/11 Treasury curve row is before the lapse hour.

## 6. Mortgage-rate spread, VX-BND-17 (KB-BND-679)

PMMS 30Y 7.23 [12/10] − Treasury 10Y 4.92 [12/09, the last close before the survey date, matched basis WQ-699 A] = **231bp**, 1bp above the 230 yellow line ("Primary spread >230bp"). By the row's written threshold, the score moves **1 → 2** (same rule applied 11/5 at 234bp, 1 → 2, and 11/12 at 201bp, 2 → 1). Outside the composite. boot_recompute names a re-arm REVIEW owed (spread leg only; the GSE and Fed-MBS-sales legs are not watched) and coordination with HOMER and REGINALD per the VX row. BND-37 (PMMS 6.97 or lower by 12/31) is 26bp away with at most three prints left.

## 7. Docket

`docket_check` 11:12 ET: rc 0 printed, one MISSING line: 2026-12-23 FRN reopening `91282CRS2`. The 12/23 docket row already names the 2Y FRN reopening but not its CUSIP; CUSIP added. Verified only through 12/23; blind span 12/24 to 1/1 hand-checked 12/2 against the tentative schedule (2Y and 5Y 12/28, 7Y 12/29 rows exist).
