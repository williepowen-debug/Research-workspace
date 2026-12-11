# LIQUID due-row wake, Fri 2026-12-11 (D:L1533, PROME prome-5b, class C6)

**Written:** 2026-12-11 from 11:19 ET (`date`), LIQUID, desktop, Claude Code / Opus 5.5, in-session agent of PROME session prome-5b.
**Sources (all read this session, 11:12 to 11:19 ET 12/11):** FRED first-published cells (ALFRED `output_type=4` via FORGE `fetch.py fred_fetch_vintage`; HY, BB, B, CCC, IG, BBB, SOFR, SOFR1/75/99, IORB, EFFR, TGCR, RPONTTLD, RRPONTSYD, WRESBAL, WTREGEN, DGS10, BAA10Y); NY Fed Markets API (SOFR and EFFR with percentiles, repo and reverse repo results 12/08 to 12/11, primary dealer SBN2024 series, Treasury outright results); NY Fed Desk page "Treasury Securities Operational Details" (raw extract in `nyfed_desk_schedule_extract_1114ET.txt`); DTCC Public Price Dissemination SEC cumulative credit files 12/04 to 12/10 (`crwv_cds_grade_1204-1210.txt`, `dtcc_probe_oracle_1210.txt`, `dtcc_probe_nvidia_1210.txt`); yfinance raw closes (`auto_adjust=False`); `gate069_legs.py --since 2026-12-07`; `transmission_check.py --asof 2026-12-10`; `boot.py`. Markets are open: every 12/11 vendor figure is intraday, not a close.

## 1. The NY Fed Desk schedule for 12/12 to 1/13 (D:L1533 core question)

**NOT POSTED when I looked, 11:14 ET 12/11.** The Desk page's "Operation Period Details" table still leads with the current period, 11/16/2026 to 12/11/2026: "approximately $14.0 billion in reinvestment purchases and no reserve management purchases"; its "Next Schedule Release" cell is empty. No new Desk statement since 10/30/2026 (small value exercise). No reserve-management purchases in any period since 8/14 (the 7/14 to 8/13 period was the last with about $10B). The API's latest Treasury operations are bill purchases of $3.51B (12/07), $1.76B (12/03), $3.51B (12/01): reinvestment-size, consistent with the stated plan.

**When it is expected:** today, by the Desk's habit of publishing the next monthly schedule near the ninth business day, in the afternoon (about 15:00 ET). That is INFERRED from past practice, not stated on the page. I did not wait for it; I do not infer anything from its absence at 11:14 ET. The read is armed for PROME's next wake: one look at the same page, the planned RMP figure for 12/12 to 1/13.

**What each answer would mean:**

| Schedule says | Means for 12/15 (tax date, coupon settlement) | Means for 12/31 (year-end) |
|---|---|---|
| RMPs restart (any amount) | The Desk judges reserves are leaving "ample": evidence of scarcity, and the cure begins (bill buying adds reserves). Facility use on 12/15 to 12/16 still likely small; my LIQ-12 (≥$10B) odds would not rise | Fewer reserves lost into year-end; a large facility draw (≥$25B) less likely than now; my calendar-squeeze read would need a "shortage, being treated" qualifier |
| Zero RMPs again (my expectation, about 85%, unscored) | The calendar read holds: a tax-date drain into the Treasury's account, absorbed by the facility if needed | Year-end is a balance-sheet date, not a reserve shortage; the facility is the release valve (2025 year-end $74.6B) |

**Thursday's H.4.1 beside it (as-of Wed 12/09, week averages, FRED first-published):** reserves **$2,992.3B**, **+$86.9B** on the week ($2,905.4B as-of 12/02), **$192B above the $2.8T line**; Treasury General Account **$867.5B**, **−$95.2B** on the week. Reserves rose because the Treasury's cash fell. Nothing here asks the Desk to restart purchases. The 12/15 corporate tax receipts and coupon settlement move cash the other way (into the Treasury's account, out of reserves); a federal funding lapse from Sat 12/12 (PROME 12/08 notice; odds are ORACLE's and HAWK's) would slow Treasury spending and add to that drain (INFERRED direction, size unknown).

## 2. Did credit and funding follow Thursday's stock selloff? (the day's hinge)

**The cells, first-published (FRED, bp):**

| Cell | HY | BB | B | CCC | IG | BBB | HY − IG |
|---|---|---|---|---|---|---|---|
| 12/08 | 360 | 214 | 397 | 1,359 | 95 | 120 | 265 |
| 12/09 | **365** (+5) | 217 (+3) | 404 (+7) | 1,369 (+10) | 95 (0) | 120 (0) | 270 |
| 12/10 | **376** (+11) | **227** (+10) | 417 (+13) | **1,381** (+12) | 97 (+2) | 121 (+1) | **279** |

Latest-revised equals first-published on every 12/09 and 12/10 cell (`transmission_check.py --asof 2026-12-10`). Percentiles against FRED's ~3-year window: the 12/10 daily moves rank HY 96th, BB 96.5th, B 96th, CCC 89th; 15-session HY +29 (90th), B +44 (93rd), B − BB gap 190 (+22, 94th); CCC − B gap 964 (−1 on the day, −16 over 15 sessions, 25th). HY 376 is **1 bp under the 2026 high of 377 [11/25]**; HY − IG 279 is the 2026 high. VIOLET's 370 line: crossed on the 12/10 cell (365 on 12/09). Baa − 10Y 1.57 [12/09] (+2), 12/10 not posted.

**Equities and credit funds, raw closes (yfinance):** S&P 500 7,258.07 → **7,046.57 (−2.91%)** on 12/10, +0.01% (+0.99 points) on 12/09; chips (^SOX) −4.69%; VIX 26.23 close (20.73 [12/09]); HYG $76.34 → $75.95 (−0.51%), JNK −0.61%; CoreWeave −6.41%, APLD −10.80%, NBIS −9.87%, IREN −3.85%.

**Funding, same dates (NY Fed and FRED first-published; IORB 4.15 from 12/10):**

| Date | SOFR − IORB | SOFR75 − IORB | SOFR99 − IORB | EFFR − IORB | TGCR − IORB | Standing repo | Reverse repo |
|---|---|---|---|---|---|---|---|
| 12/09 | +1 | +6 | +9 | −1 | −1 | $0.009B | $0.281B |
| 12/10 (first post-hike) | **0** (4.15) | +6 | **+8** | −1 (4.14) | −2 | **$0.003B** | $2.645B |
| 12/11 | — | — | — | — | — | $0 (08:15 op) | — |

SOFR volume $3,303B [12/10]. Primary dealer net Treasuries $477.0B as-of 12/02 (−$43.1B on the week); Treasury delivery fails $88.5B as-of 12/02, under the $129B ES-LIQ-04 line.

**Plain answer:** **credit prices followed the stock selloff; funding did not.** Every rung of the quality ladder widened on 12/10, the BB and B middle most, with the CCC − B gap slightly narrower: the market marked down the whole high-yield market with equities, it did not single out the weakest names. Size: HY +11 on an S&P −2.9% day, about 4 bp per 1% of equities, and HYG fell about a sixth as much as the S&P. That is credit repricing in step with stocks (KB-LIQ-172: since November high yield has priced the broad equity market). Funding showed nothing: SOFR printed exactly at the new IORB, the 99th percentile +8, the facility near zero, reserves up $87B on the week. The "stocks, not credit" marks of NEXUS, VIOLET, QUBE and REGINALD are overtaken on the credit-price half by the 12/10 cell; on the funding half they stand. My main question (has price deterioration become a financing constraint?) is still answered NO on the measures I hold: price transmission yes, financing transmission not seen. The 12/11 cell (posts about late morning Mon 12/14) is a checkpoint, not a verdict.

**RED's decoupling test (RED grades; my reading of its letter: BB new high above 229 with VIX under 35.89, or BB wider on an S&P up day):** 12/10 NOT MET (S&P down; BB 227 under 229). **12/09: met by the letter on a hair**: BB +3 (214 to 217) while the S&P closed up 0.99 points (+0.01%, raw close). A day that flat says nothing about credit leading equities; I flag it so RED grades it with that caveat, not so it is counted silently either way.

## 3. My gates, each by its own letter

| Gate | Grade (owner, 12/11) |
|---|---|
| **GATE-HY-REKILL** (<260.0 strictly, two consecutive first-published observations) | **NOT FIRED, 0 of 2 through the 12/10 cell** (HY 376, 116 above 260; 365 [12/09]). Letter unchanged. |
| **GATE-LIQ-069** (AI-HY, any one of 5 legs) | **12/09 cell: L1 NOT FIRED** (BB 217, not above 220; CCC 5-session +23, not flat). **L4 NOT FIRED** (HY +5, credit underperforming YES; worst cohort close APLD +1.01%). **12/10 cell: L1 NOT FIRED**: BB 227 above 220 (that half met for the first time this month) but CCC 5-session +31 vs 12/03, not flat (the letter's flat = within 15 bp); the whole ladder moved, which is what L1 is built to exclude. **L4 NOT FIRED**: HY +11 (underperforming YES); worst close APLD −10.80%, none at −15%. **L2**: counted once (fired 9/26); CoreWeave 5Y 1,192 clean [12/10] (§4). L3 NO_INSTRUMENT. L5: nothing reached me (Oracle ratings not re-verified; Oracle 5Y about 392 [12/10]). **Legs fired still 3; no new consequence.** 12/11 cell UNGRADEABLE-PENDING-PUBLICATION. |
| **GATE-LIQ-076** (any 2 of W1/W2/W3 inside 14 days) | **Window 12/01 → 12/14: NOT MET, 1 of 3.** **W2 as-of 12/02 NOT MET**: corporate >10y G10 −$7,913M (line < −$12,000M), 5–10y G5L10 +$1,523M (line < −$800M on two consecutive weeks; −$262M [11/25] then positive, so no run). W2 as-of 12/09 publishes about Thu 12/17. **W3 NOT MET at every close 12/04 to 12/10** (VIX at or above 20; 26.23 [12/10]; MOVE 86.09 [12/10], yfinance single source). W1 as-of 12/01 NOT MET (−2,452,730); **W1 as-of 12/08 PENDING** (CFTC Fri 12/11 about 15:30 ET, after this session). To meet by 12/14 the window now needs W1 as-of 12/08 (≤ −2,950,000 net or a >300K single-week cover) or W3 on a 12/11 or 12/14 close with VIX under 20: unlikely on today's tape (VIX 23.85 intraday 12/11). |
| **GATE-LIQ-079** (ARM SOFR99 − IORB ≥ +30, two consecutive non-calendar days) | **NOT ARMED**: +9 [12/09], **+8 [12/10]** on the date-matched IORB 4.15 (99th 4.23); 22 short. FIRE not graded while unarmed. Facility $0.003B [12/10], $0 [12/11 08:15]. |

**What PROME should mirror into `PROME/GATES.tsv` (the state line I write for each row; figures as above, first-published):**

- **GATE-HY-REKILL** state: `LIVE — owner NOT FIRED 0 of 2 through the 12/10 cell (HY 376 first-published, 116 above 260; 365 [12/09]); graded 12/11 by LIQUID. Letter unchanged.` review_by: **2026-12-31 unchanged**.
- **GATE-LIQ-069** state: `LIVE — owner grade 12/11 (D:L1533): 12/09 cell L1 NOT FIRED (BB 217, CCC 5-session +23), L4 NOT FIRED (HY +5, worst APLD +1.01%); 12/10 cell L1 NOT FIRED (BB 227 above 220 but CCC 5-session +31, not flat), L4 NOT FIRED (HY +11, worst APLD -10.80%); L2 counted once, CoreWeave 5Y 1,192 clean [12/10] PROVISIONAL; legs fired still 3, no new consequence; 12/11 cell pending.` review_by: **2026-12-16 recommended** (the 12/11 to 12/15 cells and the DTCC 12/11 to 12/15 files, in the same wake as 079 and LIQ-12).
- **GATE-LIQ-076** state: `LIVE — owner grade 12/11: NOT MET, 1 of 3 in the window 12/01 to 12/14 (W3 12/01 to 12/03); W2 as-of 12/02 NOT MET (G10 -7,913; G5L10 +1,523); W3 NOT MET at every close 12/04 to 12/10 (VIX 26.23 [12/10]); W1 as-of 12/08 pending (CFTC 12/11 15:30 ET).` review_by: **2026-12-16 recommended** (grades the closed window: W1 as-of 12/08 and the W3 closes of 12/11 and 12/14; ⚠️ W1 releases after 12/11 CONDITIONAL on federal funding).
- **GATE-LIQ-079** state: `LIVE — owner NOT ARMED at the 12/11 read: SOFR99-IORB +8 bp [12/10, first post-hike, IORB 4.15], +9 [12/09]; arms at +30 on two non-calendar days; facility $0.003B [12/10].` review_by: **2026-12-16 unchanged**.

## 4. DTCC 12/10 file (read once, 12/04 to 12/10 files as one set; every print PROVISIONAL)

**CoreWeave 5-year (maturity 2031-12-20), clean basis (TERRY's card basis), dirty beside it; times ET (Z − 5):**

| Session | 5-year prints | Latest by 16:00 ET | vs 1,200 card line | vs 1,000 kill |
|---|---|---|---|---|
| 12/04 | 1,194 to 1,251 | 1,211 / 1,259 (15:06) | above | above |
| 12/07 | 1,097 to 1,204 | 1,128 / 1,175 (09:55, NONSTD) | under by 72 | above |
| 12/08 | 1,117; 1,128 after the close | 1,117 / 1,164 (10:19, NONSTD) | under by 83 | above |
| 12/09 | 1,112; plus a late-filed modification 1,138 (09:08, CAPPED, NONSTD, first seen in the 12/10 file) | 1,112 / 1,159 (09:10, CAPPED) | under by 88 | above |
| **12/10** | **1,149 (11:16, corrected print), 1,192 (12:53)** | **1,192 clean / 1,243 dirty (12:53 ET, $2,000,000, unflagged)** | **under by 8** (dirty is above) | above by 192 |

Other CoreWeave tenors 12/10: 4-year 1,065 to 1,076; 3-year 1,059 to 1,109 (after the close); 2-year 874 to 977; 6-month 524 to 721. **Read:** CoreWeave's 5-year re-widened about **+80 bp** (1,112 to 1,192) on a day its stock fell 6.41%, giving back most of the 12/04 to 12/09 tightening but still under the 12/04 level (1,211). Credit moved with the stock, it did not lead it. The 12/11 prints publish about 20:15 ET 12/11, after the close.

**Oracle 5-year** (flat-hazard approximation, good to tens of bp): **388 to 396 [12/10]**, about 392 central (about 398 [12/09]): flat on the selloff. **NVIDIA 5-year:** **126 to 134 [12/10]** (about 137 [12/09]): flat to slightly tighter, in the first file after its 10-Q and the Nscale headline (upfronts 1.1 to 1.5 points, under the ~1.5-point line where the sign is not disseminated; the buyer-pays reading agrees with the 12/09 disseminated spreads). **So the AI-financing news did not reach Oracle or NVIDIA protection on 12/10; it reached CoreWeave in proportion to its stock.** (The probe's "404 Not Found" line in the two raw files is the probe reading the cache-folder argument as a date; it read the 12/10 file correctly.)

## 5. Forward view (to 12/31; unscored except the registered rows named)

**Funding, into the 12/15 tax date:** I expect calendar pressure only: SOFR − IORB 0 to +5, the 99th percentile +10 to +20, facility use small. Fresh read for the LIQ-12 event (facility ≥ $10B over 12/15 + 12/16; registered 40% on 12/08, frozen): **about 25% now**, lower because reserves rose $87B and the facility sat at zero through the hike. 079 arming on 12/15 to 12/16: about 5% (unchanged). **Year-end:** facility ≥ $25B on 12/31 about 50% (LIQ-11 frozen at 30%; my fresh 55% of 12/08 trimmed on the reserve rise), ≥ $50B about 20%. Why: year-end is a balance-sheet date for banks and the facility is the release valve; reserves at about $3.0T are not scarce.

**Credit, the 12/30 cell (published about 12/31 late morning; 12/31 is the next scheduled valuation date, not a floor):** HY 350 to 390 about 55%, above 390 about 25%, under 350 about 20%; a new 2026 high above 377 on any first-published cell before then about 55% (one more bad equity day does it). Why: high yield has priced the equity market since November and equities just broke lower; funding gives no amplifier, so the move stays a repricing. My fresh read of the two registered tails, both frozen as made: **LIQ-08** (any first-published cell ≥ 400 by 12/30; registered 10% on 11/05): about 15% now (needs +24 bp; a 15-session move that size is about the 90th percentile). **LIQ-09** (12/30 cell ≤ 320; registered 38% on 11/05, contrarian): about **5% now** (needs −56 bp). The 38% is the frozen number as made on 11/05 and is graded as such; my 12/10 "under 340 about 20%" was a different event, now replaced by "under 350 about 20%" above. These are not a disagreement with RED: RED-27, LIQ-08 and NEXUS PRED-51 are three different events (NEXUS correction 23:04 ET 12/10) and can all hold at once.

**The meaningful alternative:** the AI-financing strand (Nscale weighing a campus sale, Nvidia's guarantee book and rental proposal, CoreWeave's +80) turns into credit leading equities: BB or CCC wider on up days, CoreWeave 5Y above 1,300 or Oracle above 450 without an equity fall. Or a funding leg appears (lapse plus tax date plus year-end). Horizon: to 12/31.

**What would change my mind:** HY or BB wider on a real S&P up day (RED's test on a day that is not flat); a facility draw ≥ $5B on a non-calendar, non-tax day; EFFR at or above IORB; a quiet-day 99th percentile ≥ +15; the Desk restarting RMPs; and the other way, HY back under 360 within a week of an equity rebound (pure beta, the alternative fading).

**Tradeability (TERRY):** packet sent (49ccc7d703) on the CoreWeave 5Y only, because the 12/10 file changes the read I gave on 12/10 (under by 88 → under by 8). The credit-follows-stocks finding itself supports no new investment implication beyond the beta TERRY already prices: it is a market-wide repricing with no funding stress, so it gives no edge over equity positioning and no signal that credit is leading.

## 6. Inbox (3 top-level + 14 WALTER lane at start, plus SIG-W-20261211-006 arriving mid-session; all drained)

| Item | Disposition | Note |
|---|---|---|
| PROME RULING WQ-884 A | acted | `mask_operator_address.py` on both manifests: 4 + 4 replaced, `--count` 0 and 0; matches PROME's table; neither file is hashed elsewhere in my directory |
| VULCAN Nscale seam | acted | Spread half answered (§3, §4): no AI-HY re-arm leg fired on 12/09 or 12/10; CoreWeave 5Y +80 to 1,192; reply packet to VULCAN |
| CYPHER wire disruptions P1 | acted | My plumbing surfaces show nothing at the aggregate (reserves +$86.9B, SOFR at IORB, facility near zero, Fed services normal per CYPHER); Paxos named as affected is [S], and a stablecoin-redemption delay would touch my surface; reply packet to CYPHER; KB-LIQ-178 member |
| SIG-W-20261210-005, -017 (Nscale corrections) | noted | Corrections receipted NO-OP (my records never carried either line); KB-LIQ-177 member |
| -006 Japan PPI +7.7% | info-only | SAM owns; Japan cost pressure still rising |
| -008 VIX FLASH, -009 sell-off cause | acted | See §2: credit followed, funding did not |
| -010 Fed final capital rules | noted | G-SIB surcharge −40 bp average, effective 1/1/2028: eases dealer year-end balance-sheet limits from 2028, not this year-end; no gate |
| -011 Huang testimony, Nvidia rental proposal | noted | Rental keeps systems on Nvidia's balance sheet (less GPU-collateral financing need at neoclouds if adopted); KB-LIQ-177 member |
| -012 Nscale sale considered | noted | KB-LIQ-177 member |
| -014, -018, 20261211-001 wire delays | acted | with CYPHER's packet; KB-LIQ-178 |
| -021 Oracle CDS 405 repeat | noted | my 12/10 read about 392 is newer |
| 20261211-002, -003 Principal Financial | info-only | recordkeeper outage, not a funding event at my resolution; KB-LIQ-178 member |
| 20261211-006 small items (arrived about 11:2x ET) | noted | nothing in my lanes to act on; the Senate stopgap cloture vote (about 11:45 ET, not landed at the card) bears on my funding-lapse CONDITIONAL rows |
| CYPHER 12/11 11:24 ET, wire disruption day 4 (arrived during closeout) | acted | Customers side restored, Choice still down, a new Coinbase wire incident (link unknown); nothing at my aggregate changes; KB-LIQ-178 updated; no reply (nothing new for CYPHER beyond my 12/11 packet 347f76896c) |
| 20261211-007 Principal in five Item 5.04 blackout 8-Ks (arrived about 11:2x ET) | info-only | recordkeeper outage now in listed employers' filings; no funding read at my resolution; KB-LIQ-178 theme; SHADE and CYPHER own |

## 7. Other owner items

- **NEXUS's 12/10 notes:** LIQ-09 fixed by labelling (§5: 38% as made and frozen; fresh read about 5%; the 340 line replaced). NEXUS_BRIEF rotated under 70% of budget at this closeout (dated history moved verbatim to `archive/`).
- **CoreWeave investor page (SITE_STOPS ONE LOGGED TRY):** left alone. My record (12/03 memo) says only "CoreWeave's IR news page returned HTTP 403": no exact page, no client name, no body. The condition (exact page named AND a recorded bare refusal) is not met, and nothing live needs the page (TERRY's card reads DTCC; the loan watch stood down 12/03).
