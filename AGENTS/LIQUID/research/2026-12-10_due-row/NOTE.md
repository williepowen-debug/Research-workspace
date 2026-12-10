# LIQUID due-row read, Thursday 2026-12-10 (D:L1497; GATE-LIQ-069, GATE-LIQ-076)

**Session:** PROME prome-82 wake (Tier 1, C6), desktop, Claude Code / Opus 5.5, spawned from `PROME/`. Work 09:03 to about 09:20 ET 12/10 (`date`). No pull, no push (brief).

## 1. DTCC file read, once (CoreWeave, Oracle, NVIDIA)

**Source:** DTCC Public Price Dissemination, SEC-regime cumulative credits files 12/04, 12/05, 12/06, 12/07, 12/08, 12/09, fetched 09:05 ET 12/10, read as one set by `scripts/crwv_cds_grade.py` (cancels and corrections applied across all six files). Raw output: `crwv_cds_grade_1204-1209.txt`. 5-year = maturity 2031-12-20. Clean column is the card's basis; dirty beside it. Times converted from Z (EST = Z − 5). Every print PROVISIONAL (cancels have arrived up to three business days late; the 12/09 file shows one late correction for a 10/05 trade and one for a 12/08 trade).

### CoreWeave 5-year, latest by 16:00 ET per session (leg (b) of TERRY's card: 1,200 or more clean; kill under 1,000)

| Session | 5-year prints that day (clean) | Latest by 16:00 ET | vs 1,200 | vs 1,000 kill |
|---|---|---|---|---|
| 12/04 (Fri) | 1,194 to 1,251 | **1,211** clean / 1,259 dirty, 15:06 ET, 2,000,000 | above (stands; no cancel through the 12/09 file) | above |
| 12/07 (Mon) | 1,097 to 1,204 (the two 1,204 prints at 08:28 ET) | **1,128** clean / 1,175 dirty, 09:55 ET, NONSTD (last unflagged: 1,123 / 1,169, 09:51 ET) | **under, by 72** | above |
| 12/08 (Tue) | 1,117; 1,128 after the close (16:33 ET) | **1,117** clean / 1,164 dirty, 10:19 ET, NONSTD (no unflagged 5-year before 16:00 ET) | under, by 83 | above |
| 12/09 (Wed) | 1,112 (the only 5-year print) | **1,112** clean / 1,159 dirty, 09:10 ET, 5,000,000+ CAPPED | **under, by 88** | above, by 112 |
| 12/10 (Thu) | in the 12/10 file, posting about 20:15 ET tonight | **PENDING** | — | — |

**CoreWeave prints after 16:41 ET 12/09 (the Nvidia 10-Q filing time), read separately:** none in the 12/09 file (its last CoreWeave print is 15:55 ET, a 2-year). Anything traded later lands in tonight's 12/10 file. The Nscale/Nvidia-backstop headline (Bloomberg, 12/09 evening) is also after every print read here.

**Shape:** the 5-year went from 1,211 [12/04] to 1,112 [12/09], about 100 bp tighter in three sessions, while CoreWeave's stock went from $45.23 [12/07 close] to $46.94 [12/09 close] (+4.61% on 12/09; vendor raw closes). Credit and stock agree: no stress building in the CoreWeave name through 12/09. Leg 2 of GATE-LIQ-069 (re-widen > 100 bp) already counts once (fired 9/26) and is unaffected.

### Oracle 5-year (Will's 12/08 question; KB-LIQ-158)

Probe `scripts/dtcc_cds_probe.py ORACLE` on the 12/07 to 12/09 files (44 live trades, 4 cancelled, 0 batch; raw `dtcc_probe_oracle_1207-1209.txt`). Flat-hazard approximation, good to tens of bp, not ISDA.

| Session | 5-year prints (approx par spread) | Latest by 16:00 ET |
|---|---|---|
| 12/07 | 411 to 419 | 417 (16:17 ET is after the close; 419 at 14:31 ET) |
| 12/08 | 395 to 411 | 400 (13:02 ET) |
| 12/09 | 406, 398 | **398** (15:45 ET) |

**Against the Bloomberg screenshot of 404.9 bp [12/08] (WALTER 20261209-012 item 8): consistent.** DTCC's 12/08 prints run 395 to 411, centred about 404. **Against my last recorded read of 305 to 314 [11/06]: about +90 bp in five weeks.** Unidirectional upfront caveat does not bite here (upfronts 11 to 12 points on a 100 coupon).

**Oracle bonds and ratings (ORCL_FALLEN_ANGEL_MAP):** NOT re-verified. The map's baseline is S&P BBB− (stable), Moody's Baa2 (negative), Fitch BBB (stable) as of 7/18; no agency primary was read (S&P Global is on the stop list; Moody's and Fitch primaries need logins; NO_INSTRUMENT since 9/29), and no rating action reached me through intake. Oracle's own bond prices are terminal-gated (TRACE), not read. What IS re-verified: the 5-year CDS level above. A 5-year near 400 bp is a level where a BBB-floor name trades like a BB credit; the index-ejection event still needs two agencies at HY, and nothing says that has happened.

### NVIDIA 5-year (added 12/09 after its 10-Q)

Probe on the 12/01 to 12/09 files (68 live trades, 8 cancelled; raw `dtcc_probe_nvidia_1201-1209.txt`). ⚠️ Upfronts are 1.0 to 1.6 points on a 100 coupon: under about 1.5 points the upfront's sign is not disseminated, so I lean on the disseminated-spread prints, which agree with the buyer-pays reading.

| Dates | 5-year |
|---|---|
| 12/01 to 12/03 | 122 to 128 (approx) |
| 12/04 | 127 to 134; 137 disseminated at 16:00 ET |
| 12/07 | 134 to 138 |
| 12/08 | 131 to 134; 142 disseminated (16:58 ET) |
| 12/09 | 140, 141, 136, 137 disseminated; 134 to 135 approx |

**Read:** NVIDIA's 5-year widened about 10 to 15 bp from 12/01 to 12/09 (about 124 to about 137), most of it on 12/04, before the 10-Q was filed (16:41 ET 12/09). No print after the filing time in the 12/09 file. Small move on a high-grade name; it says the market was already charging a little more for NVIDIA's credit before the $118.0B guarantee table was public. Tonight's 12/10 file is the first after both the 10-Q and the Nscale headline.

## 2. Credit cells (GATE-LIQ-069 L1/L4, RED's decoupling test, REKILL)

`scripts/gate069_legs.py --since 2026-12-07` (from the repository root; FRED first-published), run 09:05 ET 12/10:

| Cell | L1 | L4 | Decoupling test | REKILL |
|---|---|---|---|---|
| 12/08 (graded 12/09, re-confirmed) | NOT FIRED (BB 214, 6 under 220; CCC 5-session +6, flat) | NOT FIRED (HY −3; worst APLD −1.97%) | NOT MET | 0 of 2 (HY 360) |
| **12/09 (the first hike-day cell)** | **UNGRADEABLE-PENDING-PUBLICATION** (not posted at 09:05 ET 12/10) | **UNGRADEABLE-PENDING-PUBLICATION**; equity half already fails (all four names up on 12/09: CoreWeave +4.61%) so L4 cannot fire on 12/09 whatever HY prints | PENDING | PENDING |

The 12/09 FRED ICE cells usually post by late morning T+1 (KB-LIQ-151). Not waited for (brief). The 12/10 session's cell posts about 12/11.

## 3. Funding

| Item | Reading | Source |
|---|---|---|
| SOFR 12/09 (last pre-hike day) | 3.91 (1st 3.85, 75th 3.96, 99th 3.99), $3,255B | NY Fed API, read 09:06 ET 12/10 |
| SOFR99 − IORB, same date | **+9 bp [12/09]** (IORB 3.90): GATE-LIQ-079 NOT ARMED (21 short of +30) | same |
| Standing repo facility | 12/09 $0.008B (08:15) + $0.001B (13:30); **12/10 08:15 $0.002B**, the first operation at the new 4.25 rate | NY Fed API |
| Overnight reverse repo 12/09 | $0.281B | same |
| Baa − 10Y (BAA10Y) | **1.56 [12/04]** (the owed cell; 20-observation change +4 bp vs 1.52 [11/04]); 1.56 [12/07], 1.55 [12/08] (20-obs −1 bp vs 11/06) | FRED latest-revised |

**12/04 Baa cell (owed since 12/07):** posted 1.56. KREW's pattern (weak KRE plus Baa +20 bp over 20 observations) is NOT present on any cell to 12/08. Regional banks (BKX −18.7% from its 8/14 close peak, WALTER 018) are falling without corporate credit or funding following.

**First test of the hike:** SOFR for 12/10 against IORB 4.15 posts Fri 12/11 08:00 ET.

## 4. GATE-LIQ-076

| Leg | State |
|---|---|
| W1 (CFTC SOFR-3M leveraged net), as-of 12/08 | PENDING, CFTC Fri 12/11 about 15:30 ET (before the funding lapse of 12/12) |
| W2 (NY Fed PD corporate >10y G10 / 5–10y G5L10), as-of 12/02 | **PENDING**: the NY Fed API at 09:05 ET 12/10 still ends at as-of 11/25 (G10 −7,701; G5L10 −262; NOT MET). Publication is due this afternoon. Also: delivery fails as-of 12/02 (ES-LIQ-04) from the same release |
| W3 (MOVE > 85 while VIX < 20) | NOT MET 12/04 to 12/09 (VIX ≥ 20 at each close); 12/10 VIX 21.92 pre-open (yfinance; not a close, not graded) |

**Window 12/01 to 12/14: NOT MET, 1 of 3 (W3 met 12/01 to 12/03).** A second leg by 12/14 owes ONE write-up, not a position trigger.

## 5. Forward view on credit after the soft CPI print (unscored)

**The print** (BLS data API `api.bls.gov`, re-read by me 09:08 ET 12/10: all items SA 337.196 from 337.476, core SA 340.732 from 339.900, matching PROME's and WALTER's levels; the percentages are arithmetic on those levels): headline −0.08% m/m on gasoline −8.6%; core +0.245% m/m (October +0.296%), 2.89% y/y; food at home +0.65%; claims 193,000 (w/e 12/05). Market at the print: ES about −0.6% 08:15 to 08:45 ET, 10-year held about 4.95% (WALTER, vendor 5-minute bars).

**What I expect (to 12/31):** HY OAS stays in a 345 to 380 range (about 60%), with a break above the 2026 high of 377 [11/25] about 20% and a move under 340 about 20%. Why: a softer core removes some of the risk of a second (January) hike, which helps at the margin, but since November high yield has been pricing the broad equity market, not rates (KB-LIQ-172); ES fell on the print. The rate path matters less to spreads than equity direction and the AI-financing names. Funding is quiet: SOFR99 − IORB +9, facility near zero.

**The meaningful alternative:** the AI-financing strand (Nscale's paused build while Nvidia's backstop stalls; Nvidia's own $118.0B guarantee table) moves from news to CDS. Tonight's DTCC file is the first read after both.

**What would change my mind:** HY first-published above 377; the CCC − B gap breaking out of its range; CoreWeave's 5-year back above 1,200 or NVIDIA's above about 150; a facility draw of $5B or more on a non-calendar day; SOFR on or above IORB 4.15 from 12/11; the Desk restarting reserve purchases (schedule about 12/11).

## 6. Funding-microstructure leg

Still **PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND**, as `PROME/STATUS.md` records. Nothing reachable changed this session: OFR repo volumes (since 11/17) and NY Fed PD fails (read 12/09) are already counted; haircuts, sponsored repo, dealer balance-sheet capacity and the EUR→USD basis remain unmeasured.
