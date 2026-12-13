# FLG — banking-desk signals read and PROME follow-ups, 2026-12-12 (written 2026-12-13 00:0x ET)

**Session:** PROME prome-e5b launch on Will's word 21:57 ET Sat 12/12; follow-ups asked by PROME at ~22:03 and ~23:08 ET; closeout on Will's word 00:01 ET Sun 12/13. **Delivered:** `PROME/inbox/2026-12-12_from-FLG_banking-signals-read.md` (as delivered, unedited); sender's copy with addenda 1 and 2: `outbox/2026-12-12_to-PROME_banking-signals-read.md`. **Ledger:** KB-FLG-142..145 (KB-143 SUPERSEDED by KB-145).

**Bottom line:** nothing moved. Flagstar fell about 3.4 points more than its 1-year beta implied in the week of 12/07–12/11, and the cause is NOT ESTABLISHED. The "buyback halt" lead is October news. The Battery Park City towers are financed by a UBS Realty Investors vehicle, and Flagstar is nowhere in the chain.

## A. Week's price move (vendor bars, not exchange settles)

| | 12/04 close | 12/11 close | Change | Source, read time |
|---|---:|---:|---:|---|
| Flagstar (FLG) | $10.10 | **$9.13** | **−9.6%** (5 straight down closes) | `yfinance` dividend-adjusted daily bars via `.venv`, read 2026-12-12 22:00 ET; `fetch.py price FLG` gave $9.13, −2.25% on 12/11 |
| KRE (regional-bank ETF) | $66.77 | $62.54 | −6.3% | same |
| From 11/27 | FLG $10.74 → $9.13 (−15.0%) | KRE $70.35 → $62.54 (−11.1%) | | same |

- Flagstar's 1-year daily-return beta to KRE is **0.98** (correlation 0.70, 250 days, same bars). The sector explains about 6.2 points of the 9.6; the Flagstar-only part is **about 3.4 points**.
- $9.13 is the lowest close in the 1-year window; the 2-year low is $8.82 (2025-01-10). Volume on 12/11 was 10,187,400 shares, the week's highest.
- ⚠️ The 12/04 close shows $10.10 here and $10.11 in the 12/05 session (unadjusted). The difference is the dividend adjustment.

## B. The buyback: snippet trace and the 10-Q facts

| Item | Finding | Source |
|---|---|---|
| Search-summary claim "Management also halted buybacks, with resumption expected in 2027" (search 12/12 ~22:00 ET) | It traced to a Quiver Quantitative page, "Flagstar shares fall after weak Q3 profit and delayed turnaround targets", **dated Oct. 23, 2026 9:20 p.m. UTC**, AI-generated, covering Q3 2026. **The page does not mention buybacks**: the search summary attached the buyback claim to a page that does not make it | Page read 2026-12-12 ~22:10 ET via the web-fetch helper |
| The pause itself | Real, and two months old. On the 10/23 Q3 call the CEO said he did "not envisage us doing any additional stock buybacks in the fourth quarter" and expected to "resume buybacks in 2027" | KB-FLG-093 (secondary transcripts read 10/28) |
| Authorization at 9/30 | $250M program authorized July 2026; 16,586,807 shares repurchased in Q3, "leaving $29 million available for purchases as of that date. **The Program was completed in October 2026.**" | Q3-2026 10-Q, acc 0000910073-26-000084, `sources/2026-11-07_Q3_10Q/fbc-20260930.htm.txt` lines 2112–2115 |
| Since 9/30 | No new authorization filed. EDGAR submissions for CIK 0000910073 show only Form 4s since the 11/06 10-Q, the last on 12/02 | data.sec.gov submissions feed, read 2026-12-12 ~22:00 ET, answered normally |
| Consequence | The company has not been buying its own shares since October. That removes a buyer, but it is not new this week | — |

⚠️ **Correction (FLG's own error, fixed in the record copy and here):** the delivered packet's § 3 said the snippet "conflicts with the $216M of Q3 buybacks." It does not conflict: the bank bought in Q3, finished in early October, and paused for Q4.

## C. A Flagstar-specific item dated 12/07–12/11: NOT ESTABLISHED

| Checked | Result | Source |
|---|---|---|
| Analyst actions | None found dated 12/07–12/11. Latest found: Cantor reiterated Overweight with a $16 target (12/04); Morgan Stanley cut to Underweight with a $12 target (11/04 per Investing.com and TradingView, 10/27 per GuruFocus); Barclays cut its target $14 → $13 (11/03); MarketBeat consensus "Moderate Buy", $14.12 (12/12) | Extended web search 2026-12-12 ~22:08 ET (secondary summaries, not read at source) |
| **Options activity (OPEN LEAD, for TERRY Monday)** | A MarketBeat headline dated 12/12 reads "Flagstar Bank, National Association Sees Unusually High Options Volume (NYSE:FLG)". **Page refused, HTTP 403**, so the day, size, call/put split and comparison to average are unknown | `https://marketbeat.com/instant-alerts/options-flagstar-bank-national-association-sees-unusually-high-options-volume-nyse-flg-2026-12-12`, read attempt 12/12 ~22:10 ET |
| **MarketBeat stop** | Under the blocked-sites rule (root § Data Hygiene, WQ-847 B / WQ-897 A) the 403 refusal makes MarketBeat a stop for this session; not retried. Will told through PROME. A later session may make one ordinary logged try | — |
| Index changes, block trades | Not searched (over PROME's three-read budget) | — |
| Company news, 8-K | None; EDGAR as in § B | — |

## D. WALTER SIG-W-20261212-007 row 4 — residential modifications (KB-FLG-142)

All the X post's figures tie to the Q3 10-Q modification tables (Note 5): one-to-four family modified 9M-2026 $43M = 0.73% of class (9M-2025 $19M, 0.35%); Q3 added term 12.5 years (Q3-2025 11.4); modified in prior 12 months $66M, $49M 90+ = 74.2%; subsequent default 9M $36M vs $12M. The post leaves out that the ratio was **87.0% a year earlier** ($20M of $23M), and that the larger pool is multifamily: $207M of $471M 90+, 43.9%; all classes $276M of $688M, 40.1%. Past-due reset on modification is undisclosed (KB-070). Changes nothing: residential is small and outside the mechanism.

## E. WALTER row 3 — 200 and 300 North End Avenue (KB-FLG-145; raw data `sources/2026-12-12_ACRIS_north_end_ave/`)

ACRIS via NYC Open Data, data through **2026-11-30**, read 2026-12-12 ~23:05 ET. Block 16; base lots 235 (200, Liberty Luxe) and 230 (300, Liberty Green); condo lots 4601/4603, 4201/4203. 36 documents, 122 party rows.

| Date (doc / recorded) | Type | Amount | From → To | Read |
|---|---|---:|---|---|
| 2011-07-12 / 07-20 | Master leases (MLEA) | — | Battery Park City Authority → MP Liberty LLC (200), MP Freedom LLC (300) | Ground leases |
| 2011-07-13 / 08-03 | Assignments (ASST) ×3 | — | Wells Fargo, N.A., successor to Wachovia → **200/300 North End Avenue Capital LLC (c/o UBS Realty Investors LLC, 242 Trumbull St, Hartford CT)** | Construction loans sold to the UBS vehicle |
| 2011-07-13 / 08-03 | Agreement (AGMT) | **$357,000,000** | MP Freedom LLC + MP Liberty LLC → the UBS vehicle | Consolidation of the mortgages (inferred from type and amount) |
| 2011-07-13 / 08-03 | Gap mortgages (MTGE) + agreements | $140.7M, $39.3M, $33.3M, $16.3M, $3.7M; AGMT $42.9M, $20.0M | same | Parts of the consolidation |
| 2017-11-01 | Releases (REL, PREL) | — | lots 4602/4202 (212 North End Ave commercial units) | Partial releases |
| **2026-07-10 / 07-30** | AGMT ×3 | **$357.0M, $32.8M, $26.1M** | MP entities → the UBS vehicle | Text not read; likely a modification or extension |
| **2026-09-10 / 09-25** | DEED ×2 | **$10** each | MP Liberty LLC → itself + BMZ/PIM/RMM Luxe Newco LLCs (200); MP Freedom LLC → itself + BMZ/PIM/PMGC/RMM Green Newco LLCs (300); all c/o Milstein Properties, 335 Madison Ave | **Internal Milstein restructuring**, not a sale |
| 2026-09-10 / 09-25 | AGMT ×3 | $357.0M, $32.8M, $26.1M | all MP and Newco entities → the UBS vehicle | Lender agreements matching the restructuring (likely an assumption or modification; inferred) |

| Question | Answer |
|---|---|
| (1) Did the deeds go to a UBS affiliate? | **NOT ESTABLISHED.** No such deed recorded through 11/30 |
| (2) Lender of record; Flagstar / NYCB / Signature? | The UBS Realty Investors vehicle since 2011; no satisfaction recorded. **None of the three banks is in any party row** |
| (3) Take-back or partner buyout? | Nothing recorded reads as either yet. Because the UBS vehicle is the **lender**, the reported deed to a UBS affiliate would be a lender take-back (deed in lieu). The July modification followed by the September restructuring is consistent with a workout before a handover (INFERRED) |
| Rent-regulated? | **NOT ESTABLISHED from a source.** Listings show market asking rents (about $5,000–$8,350 a month; StreetEasy and ForRent pages via search 12/12). Ground-leased from the Battery Park City Authority |

⚠️ **Correction:** KB-FLG-143's unverified reading ("may have gone to an equity partner, not a lender") was wrong. KB-143 is SUPERSEDED by KB-145. Packets sent to HOMER and CREED (commits 3f34346d6d, a6dfe29ce1).

## F. NOT ESTABLISHED, carried

1. Cause of the ≈3.4-point Flagstar-only drop, 12/07–12/11.
2. The MarketBeat options lead: day, size, call/put split. Primary alternatives: an options-exchange volume source (not tried).
3. Whether and when the North End Ave deeds went to the UBS vehicle: re-check ACRIS after the next monthly publish (data past 11/30).
4. Rent status of 200/300 North End Ave.
5. Index changes or block trades in the week (not searched).
